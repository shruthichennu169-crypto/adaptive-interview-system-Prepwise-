from pathlib import Path
import json
import hashlib
import re
from collections import Counter

from sklearn.model_selection import GroupShuffleSplit


# ============================================================
# PREPWISE - DATASET PREPARATION
# ============================================================

SEED = 42

ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = ROOT / "data" / "PrepWise_Final_BIO_Dataset.jsonl"
OUTPUT_DIR = ROOT / "data" / "splits"

TRAIN_PATH = OUTPUT_DIR / "train.jsonl"
VALIDATION_PATH = OUTPUT_DIR / "validation.jsonl"
TEST_PATH = OUTPUT_DIR / "test.jsonl"
REPORT_PATH = OUTPUT_DIR / "dataset_report.json"

VALID_TAGS = {"O", "B-SKILL", "I-SKILL"}


def normalize_text(tokens):
    text = " ".join(str(token) for token in tokens)
    return re.sub(r"\s+", " ", text).strip().lower()


def text_hash(tokens):
    normalized = normalize_text(tokens)
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def validate_record(record, line_number):
    errors = []

    if not isinstance(record, dict):
        return ["Record is not a JSON object"]

    tokens = record.get("tokens")
    tags = record.get("ner_tags")

    if not isinstance(tokens, list) or not tokens:
        errors.append("Tokens missing or empty")
        return errors

    if not isinstance(tags, list) or not tags:
        errors.append("NER tags missing or empty")
        return errors

    if len(tokens) != len(tags):
        errors.append(f"Token/tag length mismatch: {len(tokens)} vs {len(tags)}")
        return errors

    for i, token in enumerate(tokens):
        if not isinstance(token, str) or not token.strip():
            errors.append(f"Invalid token at position {i}")
            break

    previous_tag = "O"

    for i, tag in enumerate(tags):
        if tag not in VALID_TAGS:
            errors.append(f"Unknown tag at position {i}: {tag}")
            break

        if tag == "I-SKILL" and previous_tag not in {"B-SKILL", "I-SKILL"}:
            errors.append(f"Invalid BIO transition at position {i}")
            break

        previous_tag = tag

    return errors


def load_dataset():
    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found:\n{DATASET_PATH}"
        )

    records = []
    invalid_records = []

    print("=" * 65)
    print("PREPWISE DATASET LOADING")
    print("=" * 65)

    with DATASET_PATH.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):

            if not line.strip():
                continue

            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                invalid_records.append({
                    "line": line_number,
                    "error": f"JSON error: {exc}"
                })
                continue

            errors = validate_record(record, line_number)

            if errors:
                invalid_records.append({
                    "line": line_number,
                    "resume_idx": record.get("resume_idx")
                    if isinstance(record, dict) else None,
                    "errors": errors
                })
                continue

            records.append(record)

    print(f"Valid records: {len(records)}")
    print(f"Invalid records: {len(invalid_records)}")

    if invalid_records:
        print("\nInvalid record examples:")
        for item in invalid_records[:10]:
            print(item)

    if not records:
        raise ValueError("No valid dataset records were found.")

    return records, invalid_records


def create_group_ids(records):
    groups = [text_hash(record["tokens"]) for record in records]

    unique_groups = len(set(groups))

    print(f"Unique normalized resume groups: {unique_groups}")
    print(f"Exact duplicate records grouped: {len(records) - unique_groups}")

    return groups


def split_dataset(records, groups):
    indices = list(range(len(records)))

    # Stage 1: 80% train and 20% temporary data
    splitter_1 = GroupShuffleSplit(
        n_splits=1,
        test_size=0.20,
        random_state=SEED
    )

    train_idx, temporary_idx = next(
        splitter_1.split(indices, groups=groups)
    )

    # Stage 2: divide temporary data into validation and test
    temporary_groups = [groups[i] for i in temporary_idx]

    splitter_2 = GroupShuffleSplit(
        n_splits=1,
        test_size=0.50,
        random_state=SEED
    )

    validation_local_idx, test_local_idx = next(
        splitter_2.split(temporary_idx, groups=temporary_groups)
    )

    validation_idx = temporary_idx[validation_local_idx]
    test_idx = temporary_idx[test_local_idx]

    train_records = [records[i] for i in train_idx]
    validation_records = [records[i] for i in validation_idx]
    test_records = [records[i] for i in test_idx]

    return train_records, validation_records, test_records


def save_jsonl(records, path):
    with path.open("w", encoding="utf-8") as file:
        for record in records:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")


def tag_distribution(records):
    counter = Counter()

    for record in records:
        counter.update(record["ner_tags"])

    return dict(counter)


def verify_group_leakage(train, validation, test):
    train_groups = {text_hash(r["tokens"]) for r in train}
    validation_groups = {text_hash(r["tokens"]) for r in validation}
    test_groups = {text_hash(r["tokens"]) for r in test}

    train_val = train_groups.intersection(validation_groups)
    train_test = train_groups.intersection(test_groups)
    val_test = validation_groups.intersection(test_groups)

    print("\nExact duplicate leakage check:")
    print("Train vs Validation:", len(train_val))
    print("Train vs Test:", len(train_test))
    print("Validation vs Test:", len(val_test))

    if train_val or train_test or val_test:
        raise RuntimeError("Exact duplicate leakage detected!")

    print("PASS: No normalized exact-text group leakage.")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    records, invalid_records = load_dataset()
    groups = create_group_ids(records)

    train, validation, test = split_dataset(records, groups)

    verify_group_leakage(train, validation, test)

    save_jsonl(train, TRAIN_PATH)
    save_jsonl(validation, VALIDATION_PATH)
    save_jsonl(test, TEST_PATH)

    report = {
        "seed": SEED,
        "original_dataset": str(DATASET_PATH),
        "valid_records": len(records),
        "invalid_records": len(invalid_records),
        "train_records": len(train),
        "validation_records": len(validation),
        "test_records": len(test),
        "train_tags": tag_distribution(train),
        "validation_tags": tag_distribution(validation),
        "test_tags": tag_distribution(test),
        "invalid_record_details": invalid_records
    }

    with REPORT_PATH.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=2, ensure_ascii=False)

    print("\n" + "=" * 65)
    print("PREPWISE DATASET SPLIT REPORT")
    print("=" * 65)

    total = len(train) + len(validation) + len(test)

    for name, subset in [
        ("Train", train),
        ("Validation", validation),
        ("Test", test)
    ]:
        percentage = (len(subset) / total) * 100
        print(f"{name:12s}: {len(subset):5d} ({percentage:.2f}%)")

    print("\nSaved files:")
    print(TRAIN_PATH)
    print(VALIDATION_PATH)
    print(TEST_PATH)
    print(REPORT_PATH)

    print("\nDataset preparation completed.")


if __name__ == "__main__":
    main()