import csv
from collections import defaultdict

path = "evaluation/annotation_audit/bio_boundary_occurrence_report.csv"

targets = [
    "professional qualification:",
    "location:",
    "approval.",
    "levels.",
    "process."
]

groups = defaultdict(list)

with open(path, encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        if row["entity"] in targets:
            groups[(row["entity"], row["bio_tags"])].append(row)

print("=" * 85)
print("STAGE 3 - SEMANTIC ANNOTATION VERIFICATION")
print("=" * 85)

for entity in targets:
    print(f"\n\n### ENTITY: {entity}")

    for (name, pattern), rows in sorted(groups.items()):
        if name != entity:
            continue

        print(f"\nBIO pattern: {pattern}")
        print(f"Total occurrences: {len(rows)}")

        # Select up to 3 examples spread across the dataset
        count = min(3, len(rows))
        indexes = [
            round(i * (len(rows) - 1) / max(count - 1, 1))
            for i in range(count)
        ]

        for index in indexes:
            row = rows[index]
            print(f"\nResume: {row['resume_idx']}")
            print(f"Tokens: {row['matched_tokens']}")
            print(f"BIO tags: {row['bio_tags']}")
            print(f"Context: {row['context']}")
