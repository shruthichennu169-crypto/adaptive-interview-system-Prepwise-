
import json
import time
from pathlib import Path

import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    AutoTokenizer,
    AutoModelForTokenClassification,
)
from seqeval.metrics import (
    precision_score,
    recall_score,
    f1_score,
    classification_report,
)

from train import (
    BASE_DIR,
    MAX_LENGTH,
    LABEL2ID,
    ID2LABEL,
    load_jsonl,
    preprocess_tokens,
    validate_bio_tags,
    split_oversized_o_tokens,
    create_safe_chunks,
    align_labels,
)


# ============================================================
# PREPWISE - DEDUPLICATED VALIDATION EVALUATION
# ============================================================

MODEL_DIR = (
    BASE_DIR
    / "models"
    / "skill_extraction"
    / "best_model"
)

VALIDATION_FILE = (
    BASE_DIR
    / "data"
    / "splits"
    / "validation.jsonl"
)

OUTPUT_DIR = (
    BASE_DIR
    / "evaluation"
    / "deduplicated_validation"
)

REPORT_FILE = (
    OUTPUT_DIR
    / "deduplicated_validation_report.json"
)

BATCH_SIZE = 4
SEED = 42

EXPECTED_VALIDATION_RECORDS = 525
EXPECTED_UNIQUE_RECORDS = 333


# ============================================================
# REPRODUCIBILITY
# ============================================================

torch.manual_seed(SEED)

if torch.cuda.is_available():
    torch.cuda.manual_seed_all(SEED)


# ============================================================
# EXACT DUPLICATE DETECTION
# ============================================================

def deduplicate_validation(records):

    print("\nChecking exact duplicate resumes...")

    unique_records = []
    seen = {}

    duplicate_groups = 0
    duplicate_records = 0

    for index, record in enumerate(records):

        tokens = record["tokens"]
        tags = record["ner_tags"]

        if len(tokens) != len(tags):
            raise ValueError(
                f"Token/tag mismatch in record {index}"
            )

        validate_bio_tags(tokens, tags)

        # Exact token sequence is the duplicate key.
        key = tuple(tokens)

        if key in seen:

            original_index = seen[key]
            original_tags = unique_records[original_index][
                "ner_tags"
            ]

            # Never silently accept annotation conflicts.
            if tags != original_tags:
                raise ValueError(
                    "Duplicate resume has conflicting BIO "
                    f"annotations: records {original_index} "
                    f"and {index}"
                )

            duplicate_records += 1

        else:

            seen[key] = len(unique_records)
            unique_records.append(record)

    duplicate_groups = len(records) - len(unique_records)

    print("\nDuplicate analysis:")
    print("Original records:", len(records))
    print("Unique resumes:", len(unique_records))
    print("Extra duplicate copies:", duplicate_records)

    return unique_records, {
        "original_records": len(records),
        "unique_records": len(unique_records),
        "duplicate_groups": duplicate_groups,
        "extra_duplicate_copies": duplicate_records,
        "duplicate_key": "exact token sequence",
        "duplicate_annotation_consistency": "PASS",
    }


# ============================================================
# VALIDATION DATASET
# ============================================================

class ValidationChunkDataset(Dataset):

    def __init__(self, records, tokenizer):

        self.examples = []

        self.total_records = len(records)
        self.total_entities = 0
        self.total_words = 0

        print("\nPreparing deduplicated validation data...")

        for record_index, record in enumerate(records):

            original_tokens = record["tokens"]
            original_tags = record["ner_tags"]

            validate_bio_tags(
                original_tokens,
                original_tags,
            )

            tokens, tags = preprocess_tokens(
                original_tokens,
                original_tags,
            )

            tokens, tags = split_oversized_o_tokens(
                tokens,
                tags,
                tokenizer,
            )

            validate_bio_tags(tokens, tags)

            self.total_entities += sum(
                1 for tag in tags
                if tag == "B-SKILL"
            )

            self.total_words += len(tokens)

            chunks = create_safe_chunks(
                tokens,
                tags,
                tokenizer,
            )

            reconstructed_tokens = []
            reconstructed_tags = []

            for chunk_tokens, chunk_tags in chunks:

                encoded = tokenizer(
                    chunk_tokens,
                    is_split_into_words=True,
                    truncation=False,
                    max_length=MAX_LENGTH,
                    padding="max_length",
                    return_attention_mask=True,
                )

                input_ids = encoded["input_ids"]
                attention_mask = encoded["attention_mask"]

                aligned_labels = align_labels(
                    encoded,
                    chunk_tags,
                )

                if not (
                    len(input_ids)
                    == len(attention_mask)
                    == len(aligned_labels)
                    == MAX_LENGTH
                ):
                    raise ValueError(
                        f"Alignment failure in record "
                        f"{record_index}"
                    )

                reconstructed_tokens.extend(chunk_tokens)
                reconstructed_tags.extend(chunk_tags)

                self.examples.append({
                    "input_ids": input_ids,
                    "attention_mask": attention_mask,
                    "labels": aligned_labels,
                })

            if reconstructed_tokens != tokens:
                raise ValueError(
                    f"Token coverage failure in record "
                    f"{record_index}"
                )

            if reconstructed_tags != tags:
                raise ValueError(
                    f"BIO coverage failure in record "
                    f"{record_index}"
                )

            if (record_index + 1) % 100 == 0:
                print(
                    f"Prepared {record_index + 1}/"
                    f"{self.total_records} resumes"
                )

        print("\nDataset preparation completed.")
        print("Unique resumes:", self.total_records)
        print("Chunks:", len(self.examples))
        print("Words:", self.total_words)
        print("Reference skill entities:", self.total_entities)

    def __len__(self):
        return len(self.examples)

    def __getitem__(self, index):

        example = self.examples[index]

        return {
            "input_ids": torch.tensor(
                example["input_ids"],
                dtype=torch.long,
            ),
            "attention_mask": torch.tensor(
                example["attention_mask"],
                dtype=torch.long,
            ),
            "labels": torch.tensor(
                example["labels"],
                dtype=torch.long,
            ),
        }


# ============================================================
# MODEL EVALUATION
# ============================================================

def evaluate_model(model, dataset, device):

    loader = DataLoader(
        dataset,
        batch_size=BATCH_SIZE,
        shuffle=False,
        num_workers=0,
        pin_memory=False,
    )

    true_sequences = []
    predicted_sequences = []

    total_correct = 0
    total_tokens = 0

    print("\nStarting deduplicated evaluation...")
    print("Device:", device)
    print("Evaluation batches:", len(loader))

    start_time = time.time()

    model.eval()

    with torch.inference_mode():

        for batch_index, batch in enumerate(loader):

            input_ids = batch["input_ids"].to(device)
            attention_mask = batch["attention_mask"].to(device)
            labels = batch["labels"].to(device)

            outputs = model(
                input_ids=input_ids,
                attention_mask=attention_mask,
            )

            predictions = torch.argmax(
                outputs.logits,
                dim=-1,
            )

            predictions = predictions.cpu().tolist()
            labels = labels.cpu().tolist()

            for batch_predictions, batch_labels in zip(
                predictions,
                labels,
            ):

                true_tags = []
                predicted_tags = []

                for predicted_id, true_id in zip(
                    batch_predictions,
                    batch_labels,
                ):

                    if true_id == -100:
                        continue

                    if true_id not in ID2LABEL:
                        raise ValueError(
                            f"Unexpected true label ID: {true_id}"
                        )

                    if predicted_id not in ID2LABEL:
                        raise ValueError(
                            f"Unexpected predicted label ID: "
                            f"{predicted_id}"
                        )

                    true_tags.append(ID2LABEL[true_id])
                    predicted_tags.append(ID2LABEL[predicted_id])

                    total_tokens += 1

                    if true_id == predicted_id:
                        total_correct += 1

                true_sequences.append(true_tags)
                predicted_sequences.append(predicted_tags)

            if (batch_index + 1) % 100 == 0:
                print(
                    f"Evaluated batches: "
                    f"{batch_index + 1}/{len(loader)}"
                )

    elapsed = time.time() - start_time

    token_accuracy = (
        total_correct / total_tokens
        if total_tokens else 0.0
    )

    precision = precision_score(
        true_sequences,
        predicted_sequences,
        zero_division=0,
    )

    recall = recall_score(
        true_sequences,
        predicted_sequences,
        zero_division=0,
    )

    f1 = f1_score(
        true_sequences,
        predicted_sequences,
        zero_division=0,
    )

    detailed_report = classification_report(
        true_sequences,
        predicted_sequences,
        zero_division=0,
    )

    metrics = {
        "evaluation_type": "deduplicated_validation",
        "validation_resumes": dataset.total_records,
        "validation_chunks": len(dataset),
        "reference_skill_entities": dataset.total_entities,
        "evaluated_tokens": total_tokens,
        "correct_tokens": total_correct,
        "precision": float(precision),
        "recall": float(recall),
        "f1": float(f1),
        "token_accuracy": float(token_accuracy),
        "evaluation_time_seconds": round(elapsed, 2),
        "device": str(device),
        "classification_report": detailed_report,
    }

    return metrics


# ============================================================
# SAVE REPORT
# ============================================================

def save_report(metrics, duplicate_report):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    final_report = {
        "project": "PrepWise",
        "model": "DistilBERT",
        "model_directory": str(MODEL_DIR),
        "deduplication": duplicate_report,
        "metrics": metrics,
        "safety": {
            "original_validation_file_modified": False,
            "model_modified": False,
            "training_performed": False,
            "test_split_accessed": False,
        },
    }

    with open(
        REPORT_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            final_report,
            file,
            indent=4,
            ensure_ascii=False,
        )

    print("\nReport saved:")
    print(REPORT_FILE)


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("PREPWISE - DEDUPLICATED VALIDATION EVALUATION")
    print("=" * 70)

    if not MODEL_DIR.exists():
        raise FileNotFoundError(
            f"Saved model not found: {MODEL_DIR}"
        )

    if not VALIDATION_FILE.exists():
        raise FileNotFoundError(
            f"Validation file not found: {VALIDATION_FILE}"
        )

    print("\nLoading original validation records...")

    records = load_jsonl(VALIDATION_FILE)

    if len(records) != EXPECTED_VALIDATION_RECORDS:
        raise ValueError(
            f"Expected {EXPECTED_VALIDATION_RECORDS} records, "
            f"found {len(records)}. "
            "Check the validation file before evaluation."
        )

    print("Original validation records:", len(records))

    unique_records, duplicate_report = (
        deduplicate_validation(records)
    )

    if len(unique_records) != EXPECTED_UNIQUE_RECORDS:
        raise ValueError(
            f"Expected {EXPECTED_UNIQUE_RECORDS} unique resumes, "
            f"found {len(unique_records)}. "
            "Evaluation stopped for safety."
        )

    print("\nLoading saved tokenizer...")

    tokenizer = AutoTokenizer.from_pretrained(
        str(MODEL_DIR),
        local_files_only=True,
    )

    print("Tokenizer loaded.")

    print("\nLoading existing trained model...")

    model = AutoModelForTokenClassification.from_pretrained(
        str(MODEL_DIR),
        local_files_only=True,
    )

    expected_labels = {
        str(index): label
        for index, label in ID2LABEL.items()
    }

    actual_labels = {
        str(key): value
        for key, value in model.config.id2label.items()
    }

    if model.config.num_labels != len(LABEL2ID):
        raise ValueError(
            "Model label count does not match training labels."
        )

    if actual_labels != expected_labels:
        raise ValueError(
            "Model label mapping does not match training labels.\n"
            f"Expected: {expected_labels}\n"
            f"Actual: {actual_labels}"
        )

    device = torch.device(
        "cuda" if torch.cuda.is_available() else "cpu"
    )

    model.to(device)

    print("\nExisting model loaded successfully.")
    print("Device:", device)

    validation_dataset = ValidationChunkDataset(
        unique_records,
        tokenizer,
    )

    metrics = evaluate_model(
        model,
        validation_dataset,
        device,
    )

    save_report(
        metrics,
        duplicate_report,
    )

    print("\n" + "=" * 70)
    print("DEDUPLICATED VALIDATION RESULTS")
    print("=" * 70)

    print("Original resumes:", len(records))
    print("Unique resumes:", len(unique_records))
    print("Duplicate copies:", duplicate_report[
        "extra_duplicate_copies"
    ])

    print(f"Precision:      {metrics['precision']:.4f}")
    print(f"Recall:         {metrics['recall']:.4f}")
    print(f"F1 Score:       {metrics['f1']:.4f}")
    print(f"Token Accuracy: {metrics['token_accuracy']:.4f}")

    print(
        "Evaluation time:",
        metrics["evaluation_time_seconds"],
        "seconds",
    )

    print("\nDetailed classification report:")
    print(metrics["classification_report"])

    print("\nOriginal validation file: NOT MODIFIED")
    print("Saved model: NOT MODIFIED")
    print("Training: NOT RUN")
    print("Test split: NOT ACCESSED")

    print("\nReport location:")
    print(REPORT_FILE)

    print("=" * 70)
    print("DEDUPLICATED VALIDATION EVALUATION COMPLETED")
    print("=" * 70)


if __name__ == "__main__":
    main()
