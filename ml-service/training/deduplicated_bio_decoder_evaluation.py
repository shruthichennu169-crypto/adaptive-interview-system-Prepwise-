import json
import sys
from pathlib import Path

import torch
from transformers import AutoTokenizer, AutoModelForTokenClassification

# Make the existing training utilities importable when this file is run
# from the ml-service project root.
TRAINING_DIR = Path(__file__).resolve().parent
PROJECT_DIR = TRAINING_DIR.parent
sys.path.insert(0, str(TRAINING_DIR))

import error_analysis as ea
import deduplicated_validation_evaluation as dve


EXPECTED_ORIGINAL_RECORDS = 525
EXPECTED_UNIQUE_RECORDS = 333
OUTPUT_DIR = PROJECT_DIR / "evaluation" / "deduplicated_bio_decoder"
OUTPUT_FILE = OUTPUT_DIR / "deduplicated_bio_decoder_report.json"
NEG_INF = -1.0e9
BATCH_SIZE = ea.BATCH_SIZE


def decode_viterbi(word_logits):
    """Decode a word-level sequence while enforcing valid BIO transitions."""
    if not word_logits:
        return []

    emissions = []
    for scores in word_logits:
        if scores is None:
            # Missing tokenizer word: force O.
            emissions.append([0.0, NEG_INF, NEG_INF])
        else:
            emissions.append([float(value) for value in scores])

    # Initial state: O or B-SKILL; I-SKILL cannot start an entity.
    dp = [0.0, 0.0, NEG_INF]
    backpointers = []

    # Previous label rows, current label columns.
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
            best_previous = max(range(3), key=lambda index: candidates[index])
            next_dp[current] = candidates[best_previous] + emission[current]
            back[current] = best_previous

        dp = next_dp
        backpointers.append(back)

    state = max(range(3), key=lambda index: dp[index])
    path = [state]

    for position in range(len(backpointers) - 1, 0, -1):
        state = backpointers[position][state]
        path.append(state)

    path.reverse()
    return [ea.ID2LABEL[index] for index in path]


def calculate_entity_metrics(reference_sequences, prediction_sequences):
    tp = fp = fn = invalid = exact_records = 0

    if len(reference_sequences) != len(prediction_sequences):
        raise ValueError("Reference/prediction record count mismatch.")

    for references, predictions in zip(reference_sequences, prediction_sequences):
        if len(references) != len(predictions):
            raise ValueError("Reference/prediction word count mismatch.")

        reference_entities, _ = ea.extract_entities(references)
        predicted_entities, invalid_count = ea.extract_entities(predictions)

        reference_set = set(reference_entities)
        predicted_set = set(predicted_entities)

        tp += len(reference_set & predicted_set)
        fp += len(predicted_set - reference_set)
        fn += len(reference_set - predicted_set)
        invalid += invalid_count

        if reference_entities == predicted_entities:
            exact_records += 1

    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (
        2 * precision * recall / (precision + recall)
        if (precision + recall) else 0.0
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
    print("=" * 72)
    print("PREPWISE - DEDUPLICATED BIO-CONSTRAINED DECODING EVALUATION")
    print("=" * 72)
    print("Read-only evaluation: no training and no model-weight changes.")

    if not ea.MODEL_DIR.exists():
        raise FileNotFoundError(f"Saved model not found: {ea.MODEL_DIR}")
    if not ea.VALIDATION_FILE.exists():
        raise FileNotFoundError(f"Validation file not found: {ea.VALIDATION_FILE}")

    print("\nLoading validation records...")
    records = ea.load_jsonl(ea.VALIDATION_FILE)
    if len(records) != EXPECTED_ORIGINAL_RECORDS:
        raise ValueError(
            f"Expected {EXPECTED_ORIGINAL_RECORDS} validation records; "
            f"found {len(records)}."
        )

    # Reuse the exact token-sequence deduplication and annotation-conflict
    # checks from the existing deduplicated validation evaluation.
    unique_records, duplicate_report = dve.deduplicate_validation(records)
    if len(unique_records) != EXPECTED_UNIQUE_RECORDS:
        raise ValueError(
            f"Expected {EXPECTED_UNIQUE_RECORDS} unique resumes; "
            f"found {len(unique_records)}. Evaluation stopped."
        )

    print("\nLoading saved tokenizer and model...")
    tokenizer = AutoTokenizer.from_pretrained(
        str(ea.MODEL_DIR), local_files_only=True
    )
    if not tokenizer.is_fast:
        raise ValueError("A fast tokenizer is required.")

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

    print("\nPreparing the 333 unique validation resumes...")
    chunks, all_tokens, references, missing_count = (
        ea.prepare_validation_data(unique_records, tokenizer)
    )

    if len(all_tokens) != EXPECTED_UNIQUE_RECORDS:
        raise ValueError("Prepared record count does not match 333 unique resumes.")

    all_word_logits = [[] for _ in unique_records]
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
                seen_word_ids = set()

                for token_position, word_id in enumerate(item["word_ids"]):
                    if word_id is None or word_id in seen_word_ids:
                        continue
                    seen_word_ids.add(word_id)
                    per_word[word_id] = logits[token_position].tolist()

                all_word_logits[item["record_index"]].extend(per_word)

            completed = min(batch_start + len(batch), len(chunks))
            if completed % 400 == 0 or completed == len(chunks):
                print(f"Processed chunks: {completed}/{len(chunks)}")

    baseline_predictions = []
    constrained_predictions = []

    for record_index, (tokens, word_logits) in enumerate(zip(all_tokens, all_word_logits)):
        if len(tokens) != len(word_logits):
            raise ValueError(
                f"Word/logit alignment mismatch for unique resume {record_index}: "
                f"{len(tokens)} words vs {len(word_logits)} logits."
            )

        baseline = []
        for scores in word_logits:
            if scores is None:
                baseline.append("O")
            else:
                best_id = max(range(len(scores)), key=lambda index: scores[index])
                baseline.append(ea.ID2LABEL[best_id])

        baseline_predictions.append(baseline)
        constrained_predictions.append(decode_viterbi(word_logits))

    baseline_metrics = calculate_entity_metrics(references, baseline_predictions)
    constrained_metrics = calculate_entity_metrics(references, constrained_predictions)

    report = {
        "project": "PrepWise",
        "model": "DistilBERT",
        "split": "validation",
        "original_validation_records": len(records),
        "unique_validation_records": len(unique_records),
        "deduplication": duplicate_report,
        "chunks_processed": len(chunks),
        "words": sum(len(tokens) for tokens in all_tokens),
        "reference_skill_entities": sum(
            len(ea.extract_entities(tags)[0]) for tags in references
        ),
        "words_without_tokenizer_subwords": missing_count,
        "evaluation_method": (
            "Exact skill-entity span matching on reconstructed word-level "
            "sequences; first-subword logits; same deduplicated records "
            "for baseline argmax and BIO-constrained Viterbi."
        ),
        "baseline_argmax": baseline_metrics,
        "bio_constrained_viterbi": constrained_metrics,
        "f1_change": round(
            constrained_metrics["f1"] - baseline_metrics["f1"], 6
        ),
        "safety": {
            "original_validation_file_modified": False,
            "model_weights_modified": False,
            "training_performed": False,
            "test_split_accessed": False,
            "existing_reports_overwritten": False,
        },
    }

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as output:
        json.dump(report, output, indent=4, ensure_ascii=False)

    print("\n" + "=" * 72)
    print("DEDUPLICATED BASELINE ARGMAX (WORD-LEVEL ENTITY METRICS)")
    for key, value in baseline_metrics.items():
        print(f"{key}: {value}")

    print("\nDEDUPLICATED BIO-CONSTRAINED VITERBI")
    for key, value in constrained_metrics.items():
        print(f"{key}: {value}")

    print("\nF1 change:", report["f1_change"])
    print("\nReport saved to:")
    print(OUTPUT_FILE)
    print("\nModel weights: NOT MODIFIED")
    print("Training: NOT RUN")
    print("Test split: NOT ACCESSED")
    print("=" * 72)


if __name__ == "__main__":
    main()
