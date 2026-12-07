import json
from pathlib import Path

dataset = Path("data/PrepWise_Final_BIO_Dataset.jsonl")

targets = {
    "professional qualification:": ["professional", "qualification:"],
    "location:": ["location:"],
    "approval.": ["approval."],
    "levels.": ["levels."],
    "process.": ["process."]
}

print("=" * 85)
print("STAGE 4 - WIDER CONTEXT REVIEW")
print("=" * 85)

shown = {name: 0 for name in targets}
limit_per_candidate = 5

with dataset.open(encoding="utf-8") as f:
    for line in f:
        record = json.loads(line)
        tokens = record["tokens"]
        tags = record["ner_tags"]

        lower_tokens = [str(t).casefold() for t in tokens]

        for name, sequence in targets.items():
            if shown[name] >= limit_per_candidate:
                continue

            width = len(sequence)

            for i in range(len(tokens) - width + 1):
                if lower_tokens[i:i + width] != sequence:
                    continue

                window_start = max(0, i - 12)
                window_end = min(len(tokens), i + width + 12)

                print(f"\nCandidate: {name}")
                print(f"Resume: {record.get('resume_idx')}")
                print("Context:")
                for j in range(window_start, window_end):
                    marker = ">>" if i <= j < i + width else "  "
                    print(f"{marker} {tokens[j]} [{tags[j]}]", end=" | ")
                print()

                shown[name] += 1
                break

print("\nExamples displayed:")
for name, count in shown.items():
    print(f"{name}: {count}")
