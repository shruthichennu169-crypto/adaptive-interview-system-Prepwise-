import json

path = "data/splits_stage4_corrected/train.jsonl"
found = 0

with open(path, encoding="utf-8") as f:
    for resume_index, line in enumerate(f):
        record = json.loads(line)

        tokens = record["tokens"]
        tags = record["ner_tags"]

        for i, (token, tag) in enumerate(zip(tokens, tags)):
            if token == "&" and tag == "I-SKILL":
                start = max(0, i - 5)
                end = min(len(tokens), i + 6)

                print("\nResume:", resume_index)
                print("Context:", " ".join(tokens[start:end]))
                print("Tags:", tags[start:end])

                found += 1

                if found >= 30:
                    break

        if found >= 30:
            break

print("\nExamples inspected:", found)
