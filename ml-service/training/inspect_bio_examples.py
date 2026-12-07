import csv
from collections import defaultdict

path = "evaluation/annotation_audit/bio_boundary_occurrence_report.csv"

targets = [
    "professional qualification:",
    "location:",
    "approval.",
    "consultants,",
    "levels.",
    "python,",
    "machine learning,",
    "process."
]

groups = defaultdict(list)

with open(path, encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        if row["entity"] in targets:
            groups[(row["entity"], row["bio_tags"])].append(row)

print("=" * 75)
print("SELECTED ORIGINAL BIO ANNOTATION EXAMPLES")
print("=" * 75)

for entity in targets:
    print(f"\n### {entity}")
    matching = [(key, rows) for key, rows in groups.items()
                if key[0] == entity]

    for (name, pattern), rows in matching:
        print(f"\nBIO pattern: {pattern} | Total occurrences: {len(rows)}")

        for row in rows[:2]:
            print(
                f"Resume {row['resume_idx']} | "
                f"Tokens: {row['matched_tokens']}"
            )
            print("Context:", row["context"])
