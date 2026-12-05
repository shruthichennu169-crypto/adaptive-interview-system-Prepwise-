import json
from collections import Counter

path = "data/splits_stage4_corrected/train.jsonl"

symbols = ["•", "(", "“", "”", "-", "*", "&", "%", '"', "|"]

counts = Counter()
examples = {}

with open(path, encoding="utf-8") as f:
    for line in f:
        record = json.loads(line)

        for token, tag in zip(record["tokens"], record["ner_tags"]):
            if token in symbols:
                counts[(token, tag)] += 1
                examples.setdefault((token, tag), token)

print("TRAINING ANNOTATION LABELS FOR PUNCTUATION")
for key, count in counts.most_common():
    print(repr(key[0]), key[1], ":", count)
