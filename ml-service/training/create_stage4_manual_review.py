import pandas as pd
from pathlib import Path

source = Path("evaluation/annotation_audit/stage4_correction_candidates.csv")
output = Path("evaluation/annotation_audit/stage4_manual_review.csv")

df = pd.read_csv(source)

# Keep only rows where the proposed tag differs from the original.
review = df[df["original_tag"] != df["proposed_tag"]].copy()

# No correction is approved automatically.
review["review_decision"] = "PENDING"
review["review_reason"] = ""

review.to_csv(output, index=False, encoding="utf-8-sig")

print("=" * 65)
print("STAGE 4 - MANUAL CORRECTION REVIEW")
print("=" * 65)
print("Review file:", output)
print("Rows requiring review:", len(review))
print("\nCandidates:")
print(review.groupby("candidate").size().to_string())
print("\nDecision counts:")
print(review["review_decision"].value_counts().to_string())
print("\nOriginal dataset modified: NO")
