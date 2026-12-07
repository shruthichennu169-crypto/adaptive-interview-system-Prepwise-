import json
import pandas as pd
from pathlib import Path
from collections import Counter

source = Path("data/PrepWise_Final_BIO_Dataset.jsonl")
review_file = Path("evaluation/annotation_audit/stage4_manual_review.csv")
output = Path("data/PrepWise_Final_BIO_Dataset_corrected_stage4.jsonl")
audit_file = Path("evaluation/annotation_audit/stage4_correction_audit.txt")

df = pd.read_csv(review_file, dtype=str).fillna("")

approved = df[df["review_decision"].str.strip().str.upper() == "APPROVED"].copy()

if approved.empty:
    raise SystemExit("ERROR: No approved corrections found.")

approved["resume_idx"] = approved["resume_idx"].astype(int)
approved["token_index"] = approved["token_index"].astype(int)

corrections = {}
for _, row in approved.iterrows():
    key = (row["resume_idx"], row["token_index"])

    if key in corrections:
        raise SystemExit(f"ERROR: Duplicate correction key: {key}")

    corrections[key] = (
        row["original_tag"],
        row["proposed_tag"],
        row["candidate"]
    )

changed = 0
counts = Counter()
seen = set()

with source.open("r", encoding="utf-8") as fin, \
     output.open("w", encoding="utf-8") as fout:

    for line in fin:
        record = json.loads(line)
        resume_idx = int(record["resume_idx"])
        tags = record["ner_tags"]

        for i, old_tag in enumerate(tags):
            key = (resume_idx, i)

            if key not in corrections:
                continue

            expected_old, proposed, candidate = corrections[key]

            if old_tag != expected_old:
                raise SystemExit(
                    f"ERROR: Original tag mismatch at resume {resume_idx}, "
                    f"token {i}: expected {expected_old}, found {old_tag}"
                )

            if old_tag != proposed:
                tags[i] = proposed
                changed += 1
                counts[candidate] += 1

            seen.add(key)

        fout.write(json.dumps(record, ensure_ascii=False) + "\n")

missing = set(corrections) - seen

if missing:
    output.unlink(missing_ok=True)
    raise SystemExit(
        f"ERROR: {len(missing)} approved corrections were not found. "
        "Output file removed."
    )

with audit_file.open("w", encoding="utf-8") as f:
    f.write("PREPWISE STAGE 4 CORRECTION AUDIT\n")
    f.write("=" * 55 + "\n")
    f.write(f"Approved worksheet rows: {len(approved)}\n")
    f.write(f"Corrections applied: {changed}\n")
    f.write(f"Original dataset: {source}\n")
    f.write(f"Corrected dataset: {output}\n")
    f.write("Original dataset overwritten: NO\n\n")
    f.write("CORRECTIONS BY CANDIDATE\n")
    for name, count in sorted(counts.items()):
        f.write(f"{name}: {count}\n")

print("Approved worksheet rows:", len(approved))
print("Corrections applied:", changed)
print("Corrections by candidate:")
for name, count in sorted(counts.items()):
    print(f"  {name}: {count}")
print("Corrected dataset:", output)
print("Audit report:", audit_file)
print("Original dataset modified: NO")
