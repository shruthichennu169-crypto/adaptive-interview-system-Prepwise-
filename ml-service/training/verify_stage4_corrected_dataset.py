import json
from pathlib import Path
from collections import Counter

original = Path("data/PrepWise_Final_BIO_Dataset.jsonl")
corrected = Path("data/PrepWise_Final_BIO_Dataset_corrected_stage4.jsonl")

total_records = 0
total_tokens = 0
changed_labels = 0
changes_by_type = Counter()
errors = []

with original.open(encoding="utf-8") as f1, corrected.open(encoding="utf-8") as f2:
    for line_number, (line1, line2) in enumerate(zip(f1, f2), start=1):
        a = json.loads(line1)
        b = json.loads(line2)

        total_records += 1

        if a.keys() != b.keys():
            errors.append(f"Record {line_number}: JSON fields differ")
            continue

        if a["tokens"] != b["tokens"]:
            errors.append(f"Record {line_number}: tokens changed")

        if len(a["tokens"]) != len(a["ner_tags"]):
            errors.append(f"Original record {line_number}: token/tag length mismatch")

        if len(b["tokens"]) != len(b["ner_tags"]):
            errors.append(f"Corrected record {line_number}: token/tag length mismatch")

        if len(a["ner_tags"]) != len(b["ner_tags"]):
            errors.append(f"Record {line_number}: tag count changed")
            continue

        total_tokens += len(a["tokens"])

        for i, (old, new) in enumerate(zip(a["ner_tags"], b["ner_tags"])):
            if old != new:
                changed_labels += 1
                changes_by_type[f"{old} -> {new}"] += 1

                if old not in ("B-SKILL", "I-SKILL") or new != "O":
                    errors.append(
                        f"Unexpected change at record {line_number}, token {i}: {old} -> {new}"
                    )

        for key in a:
            if key not in ("ner_tags",) and a[key] != b[key]:
                errors.append(f"Record {line_number}: unexpected change in {key}")

    remaining_original = f1.readline()
    remaining_corrected = f2.readline()

    if remaining_original or remaining_corrected:
        errors.append("Original and corrected files have different record counts")

print("=" * 65)
print("PREPWISE STAGE 4 DATASET VERIFICATION")
print("=" * 65)
print("Records checked:", total_records)
print("Tokens checked:", total_tokens)
print("Changed labels:", changed_labels)
print("Label changes:", dict(changes_by_type))
print("")

if changed_labels != 536:
    errors.append(f"Expected 536 changes, found {changed_labels}")

if errors:
    print("VERIFICATION FAILED")
    for error in errors[:30]:
        print("-", error)
    print("Total errors:", len(errors))
else:
    print("VERIFICATION PASSED")
    print("All 536 changes are valid.")
    print("Tokens and other dataset fields are unchanged.")
    print("Original dataset remains separate and untouched.")
