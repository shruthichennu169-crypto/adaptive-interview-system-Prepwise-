import csv
from pathlib import Path
from collections import Counter, defaultdict

base = Path("evaluation/annotation_audit")

worksheet_file = base / "manual_review_top100_stage2.csv"
occurrence_file = base / "bio_boundary_occurrence_report.csv"
summary_file = base / "bio_boundary_occurrence_summary.csv"

with worksheet_file.open(encoding="utf-8-sig", newline="") as f:
    reviewed = list(csv.DictReader(f))

grouped = defaultdict(list)

with occurrence_file.open(encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        grouped[row["entity"]].append(row)

summary = []

for item in reviewed:
    entity = item["entity"].strip()
    matches = grouped.get(entity, [])

    patterns = Counter(row["bio_tags"] for row in matches)
    resume_count = len(set(row["resume_idx"] for row in matches))

    summary.append({
        "entity": entity,
        "boundary_decision": item["boundary_decision"],
        "semantic_decision": item["semantic_decision"],
        "occurrence_count": len(matches),
        "distinct_resume_count": resume_count,
        "bio_tag_patterns": " | ".join(
            f"{pattern} ({count})"
            for pattern, count in patterns.most_common()
        ),
        "status": "found" if matches else "not_found"
    })

with summary_file.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=summary[0].keys())
    writer.writeheader()
    writer.writerows(summary)

found = sum(row["status"] == "found" for row in summary)
not_found = sum(row["status"] == "not_found" for row in summary)

print("=" * 65)
print("CORRECTED BIO OCCURRENCE SUMMARY")
print("=" * 65)
print("Reviewed candidates:", len(summary))
print("Distinct candidates found:", found)
print("Distinct candidates not found:", not_found)
print("Total exact occurrences:", sum(len(v) for v in grouped.values()))
print()
print("Updated report:", summary_file)
print("Original dataset unchanged.")
