import json
import time
from pathlib import Path

from transformers import AutoTokenizer

from train import (
    BASE_DIR,
    DATA_DIR,
    EVALUATION_DIR,
    MODEL_NAME,
    MAX_LENGTH,
    load_jsonl,
    preprocess_tokens,
    split_oversized_o_tokens,
    validate_bio_tags,
    create_safe_chunks,
    align_labels,
)


# ============================================================
# PREPWISE - FULL DATASET PREFLIGHT
# ============================================================

TRAIN_FILE = DATA_DIR / "train.jsonl"
VALIDATION_FILE = DATA_DIR / "validation.jsonl"
TEST_FILE = DATA_DIR / "test.jsonl"

SPLITS = {
    "train": TRAIN_FILE,
    "validation": VALIDATION_FILE,
    "test": TEST_FILE,
}


# ============================================================
# PREFLIGHT ONE SPLIT
# ============================================================

def preflight_split(records, tokenizer, split_name):

    start_time = time.time()

    total_records = 0
    total_words = 0
    total_entities = 0
    total_chunks = 0
    total_subwords = 0
    total_aligned_labels = 0

    for record_index, record in enumerate(records):

        original_tokens = record["tokens"]
        original_tags = record["ner_tags"]

        # Check original data.
        validate_bio_tags(
            original_tokens,
            original_tags,
        )

        # Apply the same preprocessing used by train.py.
        tokens, tags = preprocess_tokens(
            original_tokens,
            original_tags,
        )

        tokens, tags = split_oversized_o_tokens(
            tokens,
            tags,
            tokenizer,
        )

        # Check processed data.
        validate_bio_tags(
            tokens,
            tags,
        )

        chunks = create_safe_chunks(
            tokens,
            tags,
            tokenizer,
        )

        reconstructed_tokens = []
        reconstructed_tags = []

        entity_count = sum(
            1 for tag in tags
            if tag == "B-SKILL"
        )

        for chunk_tokens, chunk_tags in chunks:

            tokenized = tokenizer(
                chunk_tokens,
                is_split_into_words=True,
                truncation=False,
                max_length=MAX_LENGTH,
                padding="max_length",
            )

            input_ids = tokenized["input_ids"]

            if len(input_ids) != MAX_LENGTH:

                raise ValueError(
                    f"{split_name}: record {record_index}: "
                    "Unexpected tokenized sequence length."
                )

            aligned = align_labels(
                tokenized,
                chunk_tags,
            )

            if len(aligned) != MAX_LENGTH:

                raise ValueError(
                    f"{split_name}: record {record_index}: "
                    "Aligned label length mismatch."
                )

            reconstructed_tokens.extend(
                chunk_tokens
            )

            reconstructed_tags.extend(
                chunk_tags
            )

            total_chunks += 1

            non_padding = sum(
                1 for token_id in input_ids
                if token_id != tokenizer.pad_token_id
            )

            total_subwords += non_padding

            total_aligned_labels += sum(
                1 for label in aligned
                if label != -100
            )

        # Full reconstruction checks.
        if reconstructed_tokens != tokens:

            raise ValueError(
                f"{split_name}: word coverage failure "
                f"in record {record_index}"
            )

        if reconstructed_tags != tags:

            raise ValueError(
                f"{split_name}: tag coverage failure "
                f"in record {record_index}"
            )

        if len(reconstructed_tokens) != len(tokens):

            raise ValueError(
                f"{split_name}: word count failure "
                f"in record {record_index}"
            )

        reconstructed_entity_count = sum(
            1 for tag in reconstructed_tags
            if tag == "B-SKILL"
        )

        if reconstructed_entity_count != entity_count:

            raise ValueError(
                f"{split_name}: entity coverage failure "
                f"in record {record_index}"
            )

        total_records += 1
        total_words += len(tokens)
        total_entities += entity_count

    elapsed = time.time() - start_time

    report = {

        "split": split_name,
        "records_checked": total_records,
        "words_processed": total_words,
        "entities_processed": total_entities,
        "chunks_generated": total_chunks,
        "subword_tokens": total_subwords,
        "aligned_labels": total_aligned_labels,
        "processing_time_seconds": round(
            elapsed, 2
        ),
        "records_per_second": round(
            total_records / elapsed, 2
        ) if elapsed else 0,
        "status": "PASS",
    }

    print("\n" + "=" * 65)
    print(f"FULL {split_name.upper()} PREFLIGHT")
    print("=" * 65)

    for key, value in report.items():

        print(f"{key}: {value}")

    return report


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 65)
    print("PREPWISE - FULL DATASET PREFLIGHT")
    print("=" * 65)

    print("Model:", MODEL_NAME)
    print("Maximum sequence length:", MAX_LENGTH)

    print("\nLoading tokenizer...")

    tokenizer = AutoTokenizer.from_pretrained(
        MODEL_NAME
    )

    print("Tokenizer loaded.")

    combined_report = {
        "model": MODEL_NAME,
        "max_length": MAX_LENGTH,
        "splits": {},
        "overall_status": "PASS",
    }

    for split_name, file_path in SPLITS.items():

        print("\nLoading", split_name, "dataset...")

        records = load_jsonl(file_path)

        print(
            "Records:",
            len(records),
        )

        report = preflight_split(
            records,
            tokenizer,
            split_name,
        )

        combined_report["splits"][split_name] = report

    # Save report.
    EVALUATION_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    report_path = (
        EVALUATION_DIR
        / "full_dataset_preflight.json"
    )

    with open(
        report_path,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            combined_report,
            file,
            indent=4,
            ensure_ascii=False,
        )

    print("\n" + "=" * 65)
    print("FULL DATASET PREFLIGHT PASSED")
    print("=" * 65)

    print("Train: PASS")
    print("Validation: PASS")
    print("Test: PASS")
    print("BIO validation: PASS")
    print("Chunking: PASS")
    print("Coverage: PASS")
    print("Label alignment: PASS")

    print(
        "\nReport saved:",
        report_path,
    )


if __name__ == "__main__":

    main()