import json
import csv
from pathlib import Path

dataset = Path("data/PrepWise_Final_BIO_Dataset.jsonl")
output = Path("evaluation/annotation_audit/stage4_correction_candidates.csv")

targets = {
    "professional qualification:": ["professional", "qualification:"],
    "location:": ["location:"],
    "approval.": ["approval."],
    "levels.": ["levels."],
    "process.": ["process."]
}

rows = []

with dataset.open(encoding="utf-8") as f:
    for line in f:
        record = json.loads(line)
        tokens = record["tokens"]
        tags = record["ner_tags"]
        normalized = [str(t).casefold() for t in tokens]

        for name, sequence in targets.items():
            width = len(sequence)

            for i in range(len(tokens) - width + 1):
                if normalized[i:i + width] != sequence:
                    continue

                start = max(0, i - 15)
                end = min(len(tokens), i + width + 15)

                context = " ".join(
                    f"{tokens[j]}[{tags[j]}]"
                    for j in range(start, end)
                )

                for offset in range(width):
                    old_tag = tags[i + offset]

                    # Proposed labels are separate from original labels.
                    proposed = "O" if old_tag in ("B-SKILL", "I-SKILL") else old_tag

                    rows.append({
                        "candidate": name,
                        "resume_idx": record.get("resume_idx"),
                        "token_index": i + offset,
                        "token": tokens[i + offset],
                        "original_tag": old_tag,
                        "proposed_tag": proposed,
                        "context": context
                    })

output.parent.mkdir(parents=True, exist_ok=True)

with output.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "candidate", "resume_idx", "token_index", "token",
        "original_tag", "proposed_tag", "context"
    ])
    writer.writeheader()
    writer.writerows(rows)

print("Correction review file created:", output)
print("Total token occurrences:", len(rows))

for name in targets:
    selected = [r for r in rows if r["candidate"] == name]
    print(f"{name}: {len(selected)} token occurrences")
