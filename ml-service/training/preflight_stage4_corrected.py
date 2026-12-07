import json
import sys
import time
from pathlib import Path
from transformers import AutoTokenizer

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "training"))

from train import (
    MODEL_NAME,
    MAX_LENGTH,
    load_jsonl,
    preprocess_tokens,
    split_oversized_o_tokens,
    validate_bio_tags,
    create_safe_chunks,
    align_labels,
)

DATA_DIR = ROOT / "data" / "splits_stage4_corrected"
REPORT_DIR = ROOT / "evaluation" / "annotation_audit"
REPORT_PATH = REPORT_DIR / "stage4_corrected_preflight.json"

SPLITS = {
    name: DATA_DIR / f"{name}.jsonl"
    for name in ("train", "validation", "test")
}


def check_split(name, path, tokenizer):
    print(f"\nLoading {name}...")
    records = load_jsonl(path)
    print("Records:", len(records))

    total_words = 0
    total_entities = 0
    total_chunks = 0

    start = time.time()

    for record_number, record in enumerate(records):
        tokens = record["tokens"]
        tags = record["ner_tags"]

        validate_bio_tags(tokens, tags)

        tokens, tags = preprocess_tokens(tokens, tags)
        tokens, tags = split_oversized_o_tokens(tokens, tags, tokenizer)

        validate_bio_tags(tokens, tags)

        chunks = create_safe_chunks(tokens, tags, tokenizer)

        reconstructed_tokens = []
        reconstructed_tags = []

        for chunk_tokens, chunk_tags in chunks:
            encoded = tokenizer(
                chunk_tokens,
                is_split_into_words=True,
                truncation=False,
                max_length=MAX_LENGTH,
                padding="max_length",
            )

            aligned = align_labels(encoded, chunk_tags)

            if len(encoded["input_ids"]) != MAX_LENGTH:
                raise ValueError(f"{name}: incorrect input length at record {record_number}")

            if len(aligned) != MAX_LENGTH:
                raise ValueError(f"{name}: incorrect aligned length at record {record_number}")

            reconstructed_tokens.extend(chunk_tokens)
            reconstructed_tags.extend(chunk_tags)
            total_chunks += 1

        if reconstructed_tokens != tokens or reconstructed_tags != tags:
            raise ValueError(f"{name}: reconstruction failed at record {record_number}")

        total_words += len(tokens)
        total_entities += sum(tag == "B-SKILL" for tag in tags)

    elapsed = round(time.time() - start, 2)

    result = {
        "records_checked": len(records),
        "words_processed": total_words,
        "entities_processed": total_entities,
        "chunks_generated": total_chunks,
        "processing_time_seconds": elapsed,
        "status": "PASS",
    }

    print(f"{name.upper()} RESULT:", result)
    return result


def main():
    print("=" * 65)
    print("PREPWISE STAGE 4 CORRECTED DATASET PREFLIGHT")
    print("=" * 65)
    print("Input directory:", DATA_DIR)
    print("Model:", MODEL_NAME)
    print("Maximum sequence length:", MAX_LENGTH)

    if not DATA_DIR.exists():
        raise FileNotFoundError(DATA_DIR)

    print("\nLoading tokenizer...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    print("Tokenizer loaded.")

    report = {
        "model": MODEL_NAME,
        "max_length": MAX_LENGTH,
        "input_directory": str(DATA_DIR),
        "splits": {},
        "overall_status": "PASS",
    }

    expected_counts = {"train": 3940, "validation": 525, "test": 517}

    for name, path in SPLITS.items():
        if not path.exists():
            raise FileNotFoundError(path)

        result = check_split(name, path, tokenizer)

        if result["records_checked"] != expected_counts[name]:
            raise ValueError(f"{name}: unexpected record count")

        report["splits"][name] = result

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    with REPORT_PATH.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=4, ensure_ascii=False)

    print("\n" + "=" * 65)
    print("STAGE 4 CORRECTED PREFLIGHT PASSED")
    print("=" * 65)
    print("Train: PASS")
    print("Validation: PASS")
    print("Test: PASS")
    print("BIO validation: PASS")
    print("Chunk reconstruction: PASS")
    print("Label alignment: PASS")
    print("Report:", REPORT_PATH)


if __name__ == "__main__":
    main()
