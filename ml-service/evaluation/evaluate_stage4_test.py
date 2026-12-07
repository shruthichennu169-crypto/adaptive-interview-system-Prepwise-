
import sys
import json
from pathlib import Path

import torch
from transformers import (
    AutoTokenizer,
    AutoModelForTokenClassification,
    Trainer,
    TrainingArguments,
)

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR / "training"))

import training_model as training

MODEL_DIR = BASE_DIR / "models" / "skill_extraction_stage4" / "best_model"

TEST_FILE = (
    BASE_DIR
    / "data"
    / "splits_stage4_corrected"
    / "test.jsonl"
)

REPORT_DIR = BASE_DIR / "evaluation" / "stage4_corrected"
REPORT_FILE = REPORT_DIR / "test_metrics.json"

def main():

    print("=" * 70)
    print("PREPWISE - STAGE 4 FINAL TEST EVALUATION")
    print("=" * 70)

    if not MODEL_DIR.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_DIR}")

    if not TEST_FILE.exists():
        raise FileNotFoundError(f"Test dataset not found: {TEST_FILE}")

    if REPORT_FILE.exists():
        raise FileExistsError(
            f"Report already exists: {REPORT_FILE}. "
            "It will not be overwritten."
        )

    print("\nLoading corrected test dataset...")
    records = training.load_jsonl(TEST_FILE)
    print("Test records:", len(records))

    print("\nLoading saved Stage 4 tokenizer...")
    tokenizer = AutoTokenizer.from_pretrained(str(MODEL_DIR))

    print("\nPreparing test dataset...")
    test_dataset = training.prepare_split(
        records,
        tokenizer,
        "final_test"
    )

    print("\nLoading corrected Stage 4 model...")
    model = AutoModelForTokenClassification.from_pretrained(
        str(MODEL_DIR)
    )

    print("Model loaded successfully.")

    args = TrainingArguments(
        output_dir=str(REPORT_DIR / "test_evaluation_runtime"),
        per_device_eval_batch_size=4,
        dataloader_num_workers=0,
        dataloader_pin_memory=False,
        report_to="none",
        use_cpu=not torch.cuda.is_available(),
    )

    trainer = Trainer(
        model=model,
        args=args,
        eval_dataset=test_dataset,
        processing_class=tokenizer,
        compute_metrics=training.compute_metrics,
    )

    print("\nRunning final test evaluation...")
    metrics = trainer.evaluate(eval_dataset=test_dataset)

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    with open(REPORT_FILE, "x", encoding="utf-8") as file:
        json.dump(metrics, file, indent=4, ensure_ascii=False)

    print("\n" + "=" * 70)
    print("FINAL TEST RESULTS")
    print("=" * 70)

    for key, value in metrics.items():
        print(f"{key}: {value}")

    print("\nReport saved:", REPORT_FILE)
    print("\nFINAL TEST EVALUATION COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    main()
