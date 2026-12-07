import json
import time
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from training.train import (
    BASE_DIR,
    load_jsonl,
    preprocess_tokens,
    validate_bio_tags,
)
from inference.predict import SkillExtractor
from inference.postprocess import postprocess_skills


VALIDATION_FILE = (
    BASE_DIR
    / "data"
    / "splits_stage4_corrected"
    / "validation.jsonl"
)

OUTPUT_DIR = (
    BASE_DIR
    / "evaluation"
    / "application_pipeline_benchmark"
)

REPORT_FILE = OUTPUT_DIR / "validation_comparison.json"
TEXT_FILE = OUTPUT_DIR / "validation_comparison.txt"


def extract_spans(tags):
    spans = []
    start = None

    for index, tag in enumerate(tags):
        if tag == "B-SKILL":
            if start is not None:
                spans.append((start, index))
            start = index

        elif tag == "O":
            if start is not None:
                spans.append((start, index))
                start = None

    if start is not None:
        spans.append((start, len(tags)))

    return spans


def calculate_metrics(gold_by_record, predictions_by_record):
    tp = 0
    fp = 0
    fn = 0

    for gold, predicted in zip(
        gold_by_record,
        predictions_by_record,
    ):
        gold_set = set(gold)
        predicted_set = set(predicted)

        tp += len(gold_set & predicted_set)
        fp += len(predicted_set - gold_set)
        fn += len(gold_set - predicted_set)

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
    }


def main():
    print("=" * 70)
    print("PREPWISE - APPLICATION PIPELINE VALIDATION BENCHMARK")
    print("=" * 70)

    if not VALIDATION_FILE.exists():
        raise FileNotFoundError(
            f"Validation file missing: {VALIDATION_FILE}"
        )

    records = load_jsonl(VALIDATION_FILE)

    if len(records) != 525:
        raise ValueError(
            f"Expected 525 resumes, found {len(records)}."
        )

    print("Validation resumes:", len(records))
    print("\nLoading application skill extractor...")

    extractor = SkillExtractor()

    gold_by_record = []
    raw_by_record = []
    processed_by_record = []

    start_time = time.time()

    for record_index, record in enumerate(records):

        original_tokens = record["tokens"]
        original_tags = record["ner_tags"]

        validate_bio_tags(original_tokens, original_tags)

        tokens, tags = preprocess_tokens(
            original_tokens,
            original_tags,
        )

        validate_bio_tags(tokens, tags)

        # Match the application's whitespace-based word preparation.
        words = extractor.prepare_words(" ".join(tokens))

        if words != tokens:
            raise ValueError(
                f"Token alignment mismatch in resume {record_index}. "
                "Cannot safely compare application predictions."
            )

        # Gold reference entities.
        gold_spans = extract_spans(tags)
        gold_by_record.append(gold_spans)

        # Same inference methods used by predict.py.
        word_logits = extractor.predict_word_logits(words)

        decoded, confidence = extractor.viterbi_decode(
            word_logits
        )

        predicted_spans = extract_spans([
            extractor.id2label[label_id]
            for label_id in decoded
        ])

        # Reproduce application's entity extraction and cleanup.
        entities = []

        for start, end in predicted_spans:

            skill = " ".join(words[start:end]).strip(
                ".,;:!?|"
            )

            if not skill:
                continue

            entities.append({
                "skill": skill,
                "confidence": round(
                    sum(confidence[start:end])
                    / (end - start) * 100,
                    2,
                ),
                "start": start,
                "end": end,
            })

        # Same duplicate removal as predict.py.
        unique_entities = []
        seen = set()

        for entity in entities:
            key = entity["skill"].casefold()

            if key in seen:
                continue

            seen.add(key)
            unique_entities.append(entity)

        # Before post-processing.
        raw_by_record.append([
            (entity["start"], entity["end"])
            for entity in unique_entities
        ])

        # After actual application post-processing.
        processed_entities = postprocess_skills(
            unique_entities
        )

        processed_by_record.append([
            (entity["start"], entity["end"])
            for entity in processed_entities
        ])

        if (record_index + 1) % 25 == 0:
            print(
                f"Completed resumes: {record_index + 1}/"
                f"{len(records)}"
            )

    elapsed = round(time.time() - start_time, 2)

    raw_metrics = calculate_metrics(
        gold_by_record,
        raw_by_record,
    )

    processed_metrics = calculate_metrics(
        gold_by_record,
        processed_by_record,
    )

    report = {
        "project": "PrepWise",
        "benchmark": "Application pipeline postprocessing comparison",
        "model": "DistilBERT Stage 4",
        "split": "corrected validation",
        "validation_resumes": len(records),
        "decoder": "Application Viterbi BIO decoder",
        "tokenizer": "Application tokenizer (use_fast=False)",
        "max_length": 128,
        "inference_time_seconds": elapsed,
        "before_postprocessing": raw_metrics,
        "after_postprocessing": processed_metrics,
        "changes": {
            "precision_difference": round(
                processed_metrics["precision"]
                - raw_metrics["precision"],
                6,
            ),
            "recall_difference": round(
                processed_metrics["recall"]
                - raw_metrics["recall"],
                6,
            ),
            "f1_difference": round(
                processed_metrics["f1"]
                - raw_metrics["f1"],
                6,
            ),
        },
    }

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    lines = [
        "=" * 70,
        "PREPWISE - APPLICATION PIPELINE VALIDATION BENCHMARK",
        "=" * 70,
        f"Validation resumes: {len(records)}",
        f"Inference time: {elapsed} seconds",
        "",
        "BEFORE POST-PROCESSING",
        json.dumps(raw_metrics, indent=4),
        "",
        "AFTER POST-PROCESSING",
        json.dumps(processed_metrics, indent=4),
        "",
        "METRIC DIFFERENCES (AFTER - BEFORE)",
        json.dumps(report["changes"], indent=4),
        "",
        f"JSON report: {REPORT_FILE}",
    ]

    with open(TEXT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(lines))

    print("\n" + "\n".join(lines))

    print("\nBenchmark completed successfully.")


if __name__ == "__main__":
    main()
