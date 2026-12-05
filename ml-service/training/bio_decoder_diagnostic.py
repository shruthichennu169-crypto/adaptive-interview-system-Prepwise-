import json
import sys
from pathlib import Path

import torch
from transformers import AutoTokenizer, AutoModelForTokenClassification

# Allow imports from the existing training folder.
TRAINING_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TRAINING_DIR))

import error_analysis as ea  # Reuse existing preparation and BIO entity helpers.


BATCH_SIZE = ea.BATCH_SIZE
OUTPUT_FILE = ea.EVALUATION_DIR / "bio_decoder_diagnostic_report.json"
NEG_INF = -1.0e9


def decode_viterbi(word_logits):
    """
    BIO-constrained Viterbi decoding.
    Label IDs: O=0, B-SKILL=1, I-SKILL=2.
    A word with no tokenizer subwords is forced to O.
    """
    if not word_logits:
        return []

    emissions = []
    for scores in word_logits:
        if scores is None:
            emissions.append([0.0, NEG_INF, NEG_INF])
        else:
            emissions.append([float(v) for v in scores])

    # At sequence start, O or B-SKILL is legal; I-SKILL is not.
    dp = [0.0, 0.0, NEG_INF]
    backpointers = []

    # Rows = previous label; columns = current label.
    # O -> O/B; B -> O/B/I; I -> O/B/I.
    transitions = [
        [0.0, 0.0, NEG_INF],
        [0.0, 0.0, 0.0],
        [0.0, 0.0, 0.0],
    ]

    for emission in emissions:
        next_dp = [NEG_INF, NEG_INF, NEG_INF]
        back = [0, 0, 0]

        for current in range(3):
            candidates = [
                dp[previous] + transitions[previous][current]
                for previous in range(3)
            ]
            best_previous = max(range(3), key=lambda p: candidates[p])
            next_dp[current] = candidates[best_previous] + emission[current]
            back[current] = best_previous

        dp = next_dp
        backpointers.append(back)

    state = max(range(3), key=lambda s: dp[s])
    path = [state]

    for position in range(len(backpointers) - 1, 0, -1):
        state = backpointers[position][state]
        path.append(state)

    path.reverse()
    id_to_label = ea.ID2LABEL
    return [id_to_label[index] for index in path]


def calculate_metrics(reference_by_record, predictions_by_record):
    tp = fp = fn = invalid = exact_records = 0

    for references, predictions in zip(reference_by_record, predictions_by_record):
        ref_entities, ref_invalid = ea.extract_entities(references)
        pred_entities, pred_invalid = ea.extract_entities(predictions)

        ref_set = set(ref_entities)
        pred_set = set(pred_entities)

        tp += len(ref_set & pred_set)
        fp += len(pred_set - ref_set)
        fn += len(ref_set - pred_set)
        invalid += pred_invalid
        if ref_entities == pred_entities:
            exact_records += 1

    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0.0
    )

    return {
        "true_positives": tp,
        "false_positives": fp,
        "false_negatives": fn,
        "precision": round(precision, 6),
        "recall": round(recall, 6),
        "f1": round(f1, 6),
        "invalid_prediction_bio_transitions": invalid,
        "exact_entity_match_resumes": exact_records,
    }


def main():
    print("=" * 68)
    print("PREPWISE - BIO-CONSTRAINED DECODING DIAGNOSTIC")
    print("=" * 68)
    print("This is a read-only diagnostic. It does not train or modify the model.")

    if not ea.MODEL_DIR.exists():
        raise FileNotFoundError(f"Model not found: {ea.MODEL_DIR}")
    if not ea.VALIDATION_FILE.exists():
        raise FileNotFoundError(f"Validation file not found: {ea.VALIDATION_FILE}")

    records = ea.load_jsonl(ea.VALIDATION_FILE)
    if len(records) != 525:
        raise ValueError(f"Expected 525 validation records, found {len(records)}")

    print("\nLoading tokenizer and model...")
    tokenizer = AutoTokenizer.from_pretrained(
        str(ea.MODEL_DIR), local_files_only=True
    )
    if not tokenizer.is_fast:
        raise ValueError("Fast tokenizer is required.")

    model = AutoModelForTokenClassification.from_pretrained(
        str(ea.MODEL_DIR), local_files_only=True
    )
    actual_labels = {
        int(index): label for index, label in model.config.id2label.items()
    }
    if actual_labels != ea.ID2LABEL:
        raise ValueError(
            f"Model label mapping mismatch: {actual_labels} != {ea.ID2LABEL}"
        )

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)
    model.eval()
    print("Model loaded on:", device)

    chunks, all_tokens, references, missing_count = (
        ea.prepare_validation_data(records, tokenizer)
    )

    # Store one logit vector per original word, preserving resume/chunk order.
    all_word_logits = [[] for _ in records]
    print("\nCollecting first-subword logits...")

    with torch.inference_mode():
        for batch_start in range(0, len(chunks), BATCH_SIZE):
            batch = chunks[batch_start:batch_start + BATCH_SIZE]

            input_ids = torch.tensor(
                [item["input_ids"] for item in batch],
                dtype=torch.long,
                device=device,
            )
            attention_mask = torch.tensor(
                [item["attention_mask"] for item in batch],
                dtype=torch.long,
                device=device,
            )

            logits_batch = model(
                input_ids=input_ids,
                attention_mask=attention_mask,
            ).logits.detach().cpu()

            for item, logits in zip(batch, logits_batch):
                per_word = [None] * len(item["tokens"])
                seen = set()

                for token_position, word_id in enumerate(item["word_ids"]):
                    if word_id is None or word_id in seen:
                        continue
                    seen.add(word_id)
                    per_word[word_id] = logits[token_position].tolist()

                all_word_logits[item["record_index"]].extend(per_word)

            completed = min(batch_start + len(batch), len(chunks))
            if completed % 400 == 0 or completed == len(chunks):
                print(f"Processed chunks: {completed}/{len(chunks)}")

    # Ensure that every original word has exactly one corresponding entry.
    for index, (tokens, word_logits) in enumerate(zip(all_tokens, all_word_logits)):
        if len(tokens) != len(word_logits):
            raise ValueError(
                f"Word/logit alignment mismatch for resume {index}: "
                f"{len(tokens)} words vs {len(word_logits)} logits"
            )

    baseline_predictions = []
    constrained_predictions = []

    for word_logits in all_word_logits:
        baseline = []
        for scores in word_logits:
            if scores is None:
                baseline.append("O")
            else:
                best_id = max(range(len(scores)), key=lambda i: scores[i])
                baseline.append(ea.ID2LABEL[best_id])

        baseline_predictions.append(baseline)
        constrained_predictions.append(decode_viterbi(word_logits))

    baseline_metrics = calculate_metrics(references, baseline_predictions)
    constrained_metrics = calculate_metrics(references, constrained_predictions)

    report = {
        "project": "PrepWise",
        "model": "DistilBERT",
        "split": "validation",
        "records": len(records),
        "chunks_processed": len(chunks),
        "words_without_subwords": missing_count,
        "method": (
            "Compare first-subword argmax against BIO-constrained Viterbi; "
            "missing-subword words are forced to O."
        ),
        "baseline_argmax": baseline_metrics,
        "bio_constrained_viterbi": constrained_metrics,
        "f1_change": round(
            constrained_metrics["f1"] - baseline_metrics["f1"], 6
        ),
        "safety": {
            "model_weights_modified": False,
            "training_performed": False,
            "test_split_accessed": False,
            "existing_error_analysis_report_overwritten": False,
        },
    }

    ea.EVALUATION_DIR.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print("\n" + "=" * 68)
    print("BASELINE ARGMAX")
    for key, value in baseline_metrics.items():
        print(f"{key}: {value}")

    print("\nBIO-CONSTRAINED VITERBI")
    for key, value in constrained_metrics.items():
        print(f"{key}: {value}")

    print("\nF1 change:", report["f1_change"])
    print("\nDiagnostic report saved to:")
    print(OUTPUT_FILE)
    print("\nNo model weights or existing reports were modified.")


if __name__ == "__main__":
    main()
