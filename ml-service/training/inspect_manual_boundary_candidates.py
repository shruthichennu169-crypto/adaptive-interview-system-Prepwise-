import json
import csv
from pathlib import Path
from collections import Counter

dataset = Path("data/PrepWise_Final_BIO_Dataset.jsonl")
worksheet = Path("evaluation/annotation_audit/manual_review_top100_stage2.csv")

output_dir = Path("evaluation/annotation_audit")
occurrence_file = output_dir / "bio_boundary_occurrence_report.csv"
summary_file = output_dir / "bio_boundary_occurrence_summary.csv"

# Load reviewed entities
with worksheet.open("r", encoding="utf-8-sig", newline="") as f:
    reviewed = list(csv.DictReader(f))

occurrences = []
summary = []

# Read original dataset without modifying it
with dataset.open("r", encoding="utf-8") as f:
    for line in f:
        record = json.loads(line)

        tokens = record["tokens"]
        tags = record["ner_tags"]

        if len(tokens) != len(tags):
            raise ValueError(
                f"Token/tag mismatch in resume {record.get('resume_idx')}"
            )

        folded_tokens = [token.casefold() for token in tokens]

        for item in reviewed:
            entity = item["entity"].strip()
            phrase = entity.split()
            phrase = [word.casefold() for word in phrase]

            found = 0
            tag_patterns = Counter()

            for start in range(len(tokens) - len(phrase) + 1):
                end = start + len(phrase)

                if folded_tokens[start:end] == phrase:
                    found += 1

                    matched_tags = tags[start:end]
                    pattern = " ".join(matched_tags)
                    tag_patterns[pattern] += 1

                    context_start = max(0, start - 5)
                    context_end = min(len(tokens), end + 5)

                    occurrences.append({
                        "entity": entity,
                        "boundary_decision": item["boundary_decision"],
                        "semantic_decision": item["semantic_decision"],
                        "resume_idx": record.get("resume_idx"),
                        "token_start": start,
                        "token_end_exclusive": end,
                        "matched_tokens": " ".join(tokens[start:end]),
                        "bio_tags": pattern,
                        "context": " ".join(tokens[context_start:context_end])
                    })

            summary.append({
                "entity": entity,
                "boundary_decision": item["boundary_decision"],
                "semantic_decision": item["semantic_decision"],
                "occurrence_count": found,
                "bio_tag_patterns": " | ".join(
                    f"{pattern} ({count})"
                    for pattern, count in tag_patterns.most_common()
                ),
                "status": "found" if found else "not_found"
            })

# Save occurrence-level report
with occurrence_file.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=occurrences[0].keys() if occurrences else [
        "entity", "boundary_decision", "semantic_decision",
        "resume_idx", "token_start", "token_end_exclusive",
        "matched_tokens", "bio_tags", "context"
    ])
    writer.writeheader()
    writer.writerows(occurrences)

# Save entity-level summary
with summary_file.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=summary[0].keys())
    writer.writeheader()
    writer.writerows(summary)

print("=" * 70)
print("PREPWISE - ORIGINAL BIO ANNOTATION INSPECTION")
print("=" * 70)
print("Reviewed entities:", len(reviewed))
print("Exact occurrences found:", len(occurrences))
print("Entities found:", sum(x["status"] == "found" for x in summary))
print("Entities not found:", sum(x["status"] == "not_found" for x in summary))
print()
print("Occurrence counts by worksheet decision:")

decision_counts = Counter()
for item in occurrences:
    decision_counts[item["boundary_decision"]] += 1

for decision, count in decision_counts.items():
    print(f"{decision}: {count}")

print()
print("REPORTS CREATED:")
print(occurrence_file)
print(summary_file)
print()
print("Original dataset was NOT modified.")
