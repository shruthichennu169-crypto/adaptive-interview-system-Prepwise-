import json
import time
import re
from pathlib import Path

import torch
from transformers import AutoTokenizer


# ============================================================
# PREPWISE - SAFE CHUNKING & COVERAGE BENCHMARK
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "splits"
EVALUATION_DIR = BASE_DIR / "evaluation"

TRAIN_FILE = DATA_DIR / "train.jsonl"
VALIDATION_FILE = DATA_DIR / "validation.jsonl"

MODEL_NAME = "distilbert-base-uncased"

MAX_LENGTH = 128
BENCHMARK_TRAIN_RECORDS = 200
BENCHMARK_VALIDATION_RECORDS = 100

LABEL2ID = {
    "O": 0,
    "B-SKILL": 1,
    "I-SKILL": 2,
}

ID2LABEL = {
    0: "O",
    1: "B-SKILL",
    2: "I-SKILL",
}


# ============================================================
# LOAD JSONL
# ============================================================

def load_jsonl(file_path):

    records = []

    with open(file_path, "r", encoding="utf-8") as file:

        for line in file:

            if line.strip():
                records.append(json.loads(line))

    return records


# ============================================================
# NORMALIZE EXCESSIVE LEADING PUNCTUATION
# ============================================================

def clean_noisy_token(token):

    # Only remove extreme punctuation prefixes.
    # Normal punctuation in skills such as C++, #Python and .NET
    # is not changed.

    match = re.match(
        r"^([^\w]{32,})(.*)$",
        token,
        flags=re.UNICODE,
    )

    if match:

        remaining_text = match.group(2)

        if remaining_text and remaining_text.strip():

            return remaining_text

    return token


def preprocess_tokens(tokens, tags):

    processed_tokens = []
    processed_tags = []

    for token, tag in zip(tokens, tags):

        cleaned_token = clean_noisy_token(token)

        processed_tokens.append(cleaned_token)
        processed_tags.append(tag)

    return processed_tokens, processed_tags


# ============================================================
# VALIDATE BIO TAGS
# ============================================================

def validate_bio_tags(tokens, tags):

    if len(tokens) != len(tags):

        raise ValueError(
            "Token/tag length mismatch."
        )

    previous_tag = "O"

    for index, tag in enumerate(tags):

        if tag not in LABEL2ID:

            raise ValueError(
                f"Unknown BIO tag at index {index}: {tag}"
            )

        if tag == "I-SKILL" and previous_tag not in (
            "B-SKILL",
            "I-SKILL",
        ):

            raise ValueError(
                f"Invalid I-SKILL transition at index {index}"
            )

        previous_tag = tag


# ============================================================
# HANDLE EXTREMELY LONG O TOKENS
# ============================================================

def split_oversized_o_tokens(tokens, tags, tokenizer):

    processed_tokens = []
    processed_tags = []

    token_budget = MAX_LENGTH - 2

    for token, tag in zip(tokens, tags):

        if tag != "O":

            processed_tokens.append(token)
            processed_tags.append(tag)

            continue

        encoding = tokenizer(
            [token],
            is_split_into_words=True,
            add_special_tokens=False,
        )

        if len(encoding["input_ids"]) <= token_budget:

            processed_tokens.append(token)
            processed_tags.append(tag)

            continue

        # Split unusually long outside-label tokens into
        # small text fragments, preserving text order.

        fragments = [
            token[i:i + 32]
            for i in range(0, len(token), 32)
        ]

        for fragment in fragments:

            if fragment:

                processed_tokens.append(fragment)
                processed_tags.append("O")

    return processed_tokens, processed_tags


# ============================================================
# CREATE ATOMIC BIO BLOCKS
# ============================================================

def create_atomic_blocks(tokens, tags):

    blocks = []
    i = 0

    while i < len(tokens):

        if tags[i] == "B-SKILL":

            start = i
            i += 1

            while i < len(tokens) and tags[i] == "I-SKILL":

                i += 1

            blocks.append(
                (tokens[start:i], tags[start:i])
            )

        elif tags[i] == "O":

            blocks.append(
                ([tokens[i]], [tags[i]])
            )

            i += 1

        else:

            raise ValueError(
                f"Unexpected BIO tag at word index {i}: {tags[i]}"
            )

    return blocks


# ============================================================
# CREATE SAFE CHUNKS
# ============================================================

def create_safe_chunks(tokens, tags, tokenizer):

    if len(tokens) != len(tags):

        raise ValueError(
            "Original token/tag alignment error."
        )

    blocks = create_atomic_blocks(tokens, tags)

    chunks = []

    current_tokens = []
    current_tags = []
    current_subword_count = 0

    token_budget = MAX_LENGTH - 2

    for block_tokens, block_tags in blocks:

        block_encoding = tokenizer(
            block_tokens,
            is_split_into_words=True,
            add_special_tokens=False,
        )

        block_subword_count = len(
            block_encoding["input_ids"]
        )

        if block_subword_count > token_budget:

            raise ValueError(
                "Oversized skill entity detected. "
                f"Tokens: {block_tokens}. "
                f"Subwords: {block_subword_count}. "
                f"Maximum: {token_budget}."
            )

        if (
            current_tokens
            and current_subword_count + block_subword_count
            > token_budget
        ):

            chunks.append(
                (current_tokens, current_tags)
            )

            current_tokens = []
            current_tags = []
            current_subword_count = 0

        current_tokens.extend(block_tokens)
        current_tags.extend(block_tags)

        current_subword_count += block_subword_count

    if current_tokens:

        chunks.append(
            (current_tokens, current_tags)
        )

    return chunks


# ============================================================
# ALIGN BIO LABELS WITH SUBWORDS
# ============================================================

def align_labels(tokenized, original_tags):

    aligned_labels = []
    previous_word_id = None

    word_ids = tokenized.word_ids()

    for word_id in word_ids:

        if word_id is None:

            aligned_labels.append(-100)

        elif word_id != previous_word_id:

            if word_id >= len(original_tags):

                raise ValueError(
                    "Word ID exceeds original tag length."
                )

            aligned_labels.append(
                LABEL2ID[original_tags[word_id]]
            )

        else:

            aligned_labels.append(-100)

        previous_word_id = word_id

    return aligned_labels


# ============================================================
# BENCHMARK SPLIT
# ============================================================

def benchmark_split(records, tokenizer, split_name):

    total_chunks = 0
    total_words = 0
    total_entities = 0
    total_aligned_labels = 0
    total_subwords = 0

    start_time = time.time()

    for record_index, record in enumerate(records):

        original_tokens = record["tokens"]
        original_tags = record["ner_tags"]

        validate_bio_tags(
            original_tokens,
            original_tags,
        )

        # Clean noisy prefixes consistently.
        tokens, tags = preprocess_tokens(
            original_tokens,
            original_tags,
        )

        # Split extremely long outside-label tokens.
        tokens, tags = split_oversized_o_tokens(
            tokens,
            tags,
            tokenizer,
        )

        validate_bio_tags(
            tokens,
            tags,
        )

        original_word_count = len(tokens)

        original_entity_count = sum(
            1 for tag in tags if tag == "B-SKILL"
        )

        chunks = create_safe_chunks(
            tokens,
            tags,
            tokenizer,
        )

        reconstructed_tokens = []
        reconstructed_tags = []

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
                    f"Unexpected sequence length "
                    f"in record {record_index}"
                )

            aligned = align_labels(
                tokenized,
                chunk_tags,
            )

            if len(aligned) != MAX_LENGTH:

                raise ValueError(
                    "Label length and padded sequence "
                    "length mismatch."
                )

            if len(aligned) != len(input_ids):

                raise ValueError(
                    "Token-label length mismatch."
                )

            for label in aligned:

                if label != -100 and label not in ID2LABEL:

                    raise ValueError(
                        "Invalid aligned label ID."
                    )

            reconstructed_tokens.extend(chunk_tokens)
            reconstructed_tags.extend(chunk_tags)

            total_chunks += 1

            non_padding_tokens = sum(
                1 for token_id in input_ids
                if token_id != tokenizer.pad_token_id
            )

            total_subwords += non_padding_tokens

            total_aligned_labels += sum(
                1 for label in aligned
                if label != -100
            )

        # Word coverage.
        if reconstructed_tokens != tokens:

            raise ValueError(
                f"Word coverage failed in record {record_index}"
            )

        # Tag coverage.
        if reconstructed_tags != tags:

            raise ValueError(
                f"Tag coverage failed in record {record_index}"
            )

        # Word count coverage.
        if len(reconstructed_tokens) != original_word_count:

            raise ValueError(
                f"Word count coverage failed "
                f"in record {record_index}"
            )

        # Entity coverage.
        reconstructed_entity_count = sum(
            1 for tag in reconstructed_tags
            if tag == "B-SKILL"
        )

        if reconstructed_entity_count != original_entity_count:

            raise ValueError(
                f"Entity coverage failed in record {record_index}"
            )

        total_words += original_word_count
        total_entities += original_entity_count

    elapsed_time = time.time() - start_time

    records_per_second = (
        len(records) / elapsed_time
        if elapsed_time > 0
        else 0
    )

    report = {

        "split": split_name,
        "records_tested": len(records),
        "chunks_generated": total_chunks,
        "words_processed": total_words,
        "entities_processed": total_entities,
        "aligned_labels": total_aligned_labels,
        "subword_tokens": total_subwords,
        "processing_time_seconds": round(
            elapsed_time, 2
        ),
        "records_per_second": round(
            records_per_second, 2
        ),
        "coverage_check": "PASS",
    }

    print("\n" + "=" * 65)
    print(f"{split_name.upper()} COVERAGE REPORT")
    print("=" * 65)

    for key, value in report.items():

        print(f"{key}: {value}")

    return report


# ============================================================
# SAVE REPORT
# ============================================================

def save_report(report, file_name):

    EVALUATION_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    file_path = EVALUATION_DIR / file_name

    with open(
        file_path,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False,
        )

    print(
        f"\nReport saved: {file_path}"
    )


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 65)
    print("PREPWISE - SAFE CHUNKING BENCHMARK")
    print("=" * 65)

    print("CPU:", torch.get_num_threads())
    print("Model:", MODEL_NAME)
    print("Maximum sequence length:", MAX_LENGTH)

    print("\nLoading split files...")

    train_records = load_jsonl(
        TRAIN_FILE
    )

    validation_records = load_jsonl(
        VALIDATION_FILE
    )

    print(
        "Train records:",
        len(train_records),
    )

    print(
        "Validation records:",
        len(validation_records),
    )

    train_subset = train_records[
        :BENCHMARK_TRAIN_RECORDS
    ]

    validation_subset = validation_records[
        :BENCHMARK_VALIDATION_RECORDS
    ]

    print("\nBenchmark subset:")

    print(
        "Train:",
        len(train_subset),
    )

    print(
        "Validation:",
        len(validation_subset),
    )

    print("\nLoading tokenizer...")

    tokenizer = AutoTokenizer.from_pretrained(
        MODEL_NAME,
    )

    print(
        "Tokenizer loaded successfully."
    )

    train_report = benchmark_split(
        train_subset,
        tokenizer,
        "train",
    )

    validation_report = benchmark_split(
        validation_subset,
        tokenizer,
        "validation",
    )

    combined_report = {

        "model": MODEL_NAME,
        "max_length": MAX_LENGTH,
        "benchmark_train_records": len(
            train_subset
        ),
        "benchmark_validation_records": len(
            validation_subset
        ),
        "train": train_report,
        "validation": validation_report,
        "overall_status": "PASS",
    }

    save_report(
        combined_report,
        "benchmark_report.json",
    )

    save_report(
        combined_report,
        "coverage_report.json",
    )

    print("\n" + "=" * 65)
    print("BENCHMARK COMPLETED SUCCESSFULLY")
    print("=" * 65)

    print("Train coverage: PASS")
    print("Validation coverage: PASS")
    print("Token/tag alignment: PASS")
    print("Chunk safety: PASS")
    print("Entity count coverage: PASS")


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":

    main()