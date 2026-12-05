import json
import hashlib
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]

ORIGINAL = ROOT / "data" / "PrepWise_Final_BIO_Dataset.jsonl"
CORRECTED = ROOT / "data" / "PrepWise_Final_BIO_Dataset_corrected_stage4.jsonl"
SPLIT_DIR = ROOT / "data" / "splits"
OUTPUT_DIR = ROOT / "data" / "splits_stage4_corrected"

SPLITS = ["train", "validation", "test"]


def load_jsonl(path):
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def make_id_map(records, source_name):
    result = {}

    for record in records:
        if "resume_idx" not in record:
            raise ValueError(f"{source_name}: resume_idx missing")

        idx = int(record["resume_idx"])

        if idx in result:
            raise ValueError(f"{source_name}: duplicate resume_idx {idx}")

        result[idx] = record

    return result


def text_hash(tokens):
    text = " ".join(str(t) for t in tokens).lower()
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


print("Loading original and corrected master datasets...")

original_records = load_jsonl(ORIGINAL)
corrected_records = load_jsonl(CORRECTED)

original_map = make_id_map(original_records, "Original dataset")
corrected_map = make_id_map(corrected_records, "Corrected dataset")

if set(original_map) != set(corrected_map):
    raise ValueError("Original and corrected resume IDs do not match")

print("Master records:", len(original_map))

prepared = {}
all_split_ids = set()
total_changes = 0
change_counts = Counter()

for split_name in SPLITS:
    split_path = SPLIT_DIR / f"{split_name}.jsonl"
    split_records = load_jsonl(split_path)

    output_records = []
    split_ids = set()

    for record in split_records:
        idx = int(record["resume_idx"])

        if idx in split_ids:
            raise ValueError(f"{split_name}: duplicate resume_idx {idx}")

        if idx in all_split_ids:
            raise ValueError(f"Resume {idx} appears in multiple splits")

        if idx not in original_map:
            raise ValueError(f"Resume {idx} not found in original dataset")

        if idx not in corrected_map:
            raise ValueError(f"Resume {idx} not found in corrected dataset")

        original_record = original_map[idx]
        corrected_record = corrected_map[idx]

        # Confirm the existing split record matches the original master.
        for key in original_record:
            if key == "ner_tags":
                continue
            if record.get(key) != original_record[key]:
                raise ValueError(
                    f"{split_name}: original record mismatch for resume {idx}, field {key}"
                )

        if record["ner_tags"] != original_record["ner_tags"]:
            raise ValueError(
                f"{split_name}: original labels mismatch for resume {idx}"
            )

        updated = dict(record)
        updated["ner_tags"] = corrected_record["ner_tags"]

        for old, new in zip(record["ner_tags"], updated["ner_tags"]):
            if old != new:
                if old not in ("B-SKILL", "I-SKILL") or new != "O":
                    raise ValueError(f"Unexpected label change in resume {idx}")

                total_changes += 1
                change_counts[f"{old} -> {new}"] += 1

        output_records.append(updated)
        split_ids.add(idx)
        all_split_ids.add(idx)

    prepared[split_name] = output_records
    print(f"{split_name}: {len(output_records)} resumes checked")

if len(all_split_ids) != len(original_map):
    raise ValueError(
        f"Split coverage mismatch: {len(all_split_ids)} split IDs vs "
        f"{len(original_map)} master IDs"
    )

# Confirm exact-text duplicate groups remain separated.
group_sets = {}

for split_name, records in prepared.items():
    group_sets[split_name] = {text_hash(r["tokens"]) for r in records}

for a, b in [("train", "validation"), ("train", "test"), ("validation", "test")]:
    overlap = group_sets[a] & group_sets[b]
    if overlap:
        raise ValueError(f"Duplicate text leakage between {a} and {b}")

if total_changes != 536:
    raise ValueError(f"Expected 536 changes across splits, found {total_changes}")

if OUTPUT_DIR.exists():
    raise FileExistsError(
        f"Output folder already exists; refusing to overwrite: {OUTPUT_DIR}"
    )

OUTPUT_DIR.mkdir(parents=True)

for split_name, records in prepared.items():
    output_path = OUTPUT_DIR / f"{split_name}.jsonl"

    with output_path.open("w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

report = {
    "source_split_directory": str(SPLIT_DIR),
    "corrected_master_dataset": str(CORRECTED),
    "output_directory": str(OUTPUT_DIR),
    "train_records": len(prepared["train"]),
    "validation_records": len(prepared["validation"]),
    "test_records": len(prepared["test"]),
    "total_records": len(all_split_ids),
    "corrections_applied": total_changes,
    "label_changes": dict(change_counts),
    "split_membership_preserved": True,
    "duplicate_group_leakage": False,
    "original_files_overwritten": False
}

with (OUTPUT_DIR / "stage4_split_report.json").open("w", encoding="utf-8") as f:
    json.dump(report, f, indent=2, ensure_ascii=False)

print("\nSTAGE 4 SPLIT PREPARATION SUCCESSFUL")
print("Total resumes:", len(all_split_ids))
print("Total label corrections:", total_changes)
print("Label changes:", dict(change_counts))
print("Train:", len(prepared["train"]))
print("Validation:", len(prepared["validation"]))
print("Test:", len(prepared["test"]))
print("Output:", OUTPUT_DIR)
print("Original splits overwritten: NO")
