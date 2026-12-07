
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

# Reuse the EXACT preprocessing and chunking logic
# already used during training.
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
# PREPWISE - FINAL HELD-OUT TEST EVALUATION
# ============================================================

MODEL_DIR = (
    BASE_DIR
    / "models"
    / "skill_extraction"
    / "best_model"
)

TEST_FILE = (
    BASE_DIR
    / "data"
    / "splits"
    / "test.jsonl"
)

EVALUATION_DIR = BASE_DIR / "evaluation"

REPORT_FILE = (
    EVALUATION_DIR
    / "test_evaluation_report.json"
)

PREDICTIONS_FILE = (
    EVALUATION_DIR
    / "test_predictions.jsonl"
)

BATCH_SIZE = 4
SEED = 42


# ============================================================
# REPRODUCIBILITY
# ============================================================

torch.manual_seed(SEED)

if torch.cuda.is_available():
    torch.cuda.manual_seed_all(SEED)


# ============================================================
# PREPARE TEST DATASET
# ============================================================

class TestChunkDataset(Dataset):

    def __init__(self, records, tokenizer):

        self.examples = []

        self.total_records = len(records)
        self.total_entities = 0
        self.total_words = 0

        print("\nPreparing untouched test dataset...")

        for record_index, record in enumerate(records):

            original_tokens = record["tokens"]
            original_tags = record["ner_tags"]

            # Validate original BIO annotations.
            validate_bio_tags(
                original_tokens,
                original_tags,
            )

            # Apply exactly the same preprocessing.
            tokens, tags = preprocess_tokens(
                original_tokens,
                original_tags,
            )

            # Apply the same long O-token handling.
            tokens, tags = split_oversized_o_tokens(
                tokens,
                tags,
                tokenizer,
            )

            validate_bio_tags(
                tokens,
                tags,
            )

            # Count reference entities.
            self.total_entities += sum(
                1 for tag in tags
                if tag == "B-SKILL"
            )

            self.total_words += len(tokens)

            # Preserve skill entities while chunking.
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
                        f"Sequence alignment failure "
                        f"in test record {record_index}"
                    )

                reconstructed_tokens.extend(chunk_tokens)
                reconstructed_tags.extend(chunk_tags)

                self.examples.append({
                    "input_ids": input_ids,
                    "attention_mask": attention_mask,
                    "labels": aligned_labels,
                    "record_index": record_index,
                })

            # Confirm complete word and label coverage.
            if reconstructed_tokens != tokens:
                raise ValueError(
                    f"Token coverage failure "
                    f"in test record {record_index}"
                )

            if reconstructed_tags != tags:
                raise ValueError(
                    f"BIO coverage failure "
                    f"in test record {record_index}"
                )

            if (record_index + 1) % 100 == 0:
                print(
                    f"Prepared {record_index + 1}/"
                    f"{self.total_records} resumes"
                )

        print("\nTest preparation completed.")
        print("Resumes:", self.total_records)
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
# TEST EVALUATION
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

    print("\nStarting final model evaluation...")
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

            # Ignore padding, special tokens and continuation
            # subwords marked with -100.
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

                    true_tag = ID2LABEL[true_id]
                    predicted_tag = ID2LABEL[predicted_id]

                    true_tags.append(true_tag)
                    predicted_tags.append(predicted_tag)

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
        if total_tokens
        else 0.0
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
        "test_resumes": dataset.total_records,
        "test_chunks": len(dataset),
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

    return metrics, true_sequences, predicted_sequences


# ============================================================
# SAVE REPORT
# ============================================================

def save_report(metrics):

    EVALUATION_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    with open(
        REPORT_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            metrics,
            file,
            indent=4,
            ensure_ascii=False,
        )

    print("\nEvaluation report saved:")
    print(REPORT_FILE)


# ============================================================
# SAVE CHUNK PREDICTIONS
# ============================================================

def save_predictions(
    true_sequences,
    predicted_sequences,
):

    with open(
        PREDICTIONS_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        for index, (true_tags, predicted_tags) in enumerate(
            zip(true_sequences, predicted_sequences)
        ):

            result = {
                "chunk_index": index,
                "true_tags": true_tags,
                "predicted_tags": predicted_tags,
                "exact_match": true_tags == predicted_tags,
            }

            file.write(
                json.dumps(
                    result,
                    ensure_ascii=False,
                ) + "\n"
            )

    print("\nPrediction details saved:")
    print(PREDICTIONS_FILE)


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("PREPWISE - FINAL HELD-OUT TEST EVALUATION")
    print("=" * 70)

    if not MODEL_DIR.exists():
        raise FileNotFoundError(
            f"Trained model not found: {MODEL_DIR}"
        )

    if not TEST_FILE.exists():
        raise FileNotFoundError(
            f"Test dataset not found: {TEST_FILE}"
        )

    print("\nLoading test records...")

    records = load_jsonl(TEST_FILE)

    if len(records) != 517:
        raise ValueError(
            f"Expected 517 test resumes, found {len(records)}. "
            "Check the original split before continuing."
        )

    print("Test resumes:", len(records))

    print("\nLoading saved tokenizer...")

    tokenizer = AutoTokenizer.from_pretrained(
        str(MODEL_DIR),
        local_files_only=True,
    )

    print("Tokenizer loaded.")

    print("\nLoading trained model...")

    model = AutoModelForTokenClassification.from_pretrained(
        str(MODEL_DIR),
        local_files_only=True,
    )

    # Confirm model label mapping.
    model_labels = model.config.id2label

    print("Model labels:", model_labels)

    if model.config.num_labels != len(LABEL2ID):
        raise ValueError(
            "Model label count does not match training labels."
        )

    expected_labels = {
        str(index): label
        for index, label in ID2LABEL.items()
    }

    actual_labels = {
        str(key): value
        for key, value in model_labels.items()
    }

    if actual_labels != expected_labels:
        raise ValueError(
            "Model label mapping does not match training "
            "configuration.\n"
            f"Expected: {expected_labels}\n"
            f"Actual: {actual_labels}"
        )

    device = torch.device(
        "cuda" if torch.cuda.is_available() else "cpu"
    )

    model.to(device)

    print("Model loaded successfully.")
    print("Device:", device)

    # Prepare test data without modifying it.
    test_dataset = TestChunkDataset(
        records,
        tokenizer,
    )

    # Evaluate only once on the untouched test set.
    metrics, true_sequences, predicted_sequences = (
        evaluate_model(
            model,
            test_dataset,
            device,
        )
    )

    save_report(metrics)

    save_predictions(
        true_sequences,
        predicted_sequences,
    )

    print("\n" + "=" * 70)
    print("PREPWISE FINAL TEST RESULTS")
    print("=" * 70)

    print(
        f"Precision:     {metrics['precision']:.4f}"
    )

    print(
        f"Recall:        {metrics['recall']:.4f}"
    )

    print(
        f"F1 Score:      {metrics['f1']:.4f}"
    )

    print(
        f"Token Accuracy:{metrics['token_accuracy']:.4f}"
    )

    print(
        f"Evaluation time: "
        f"{metrics['evaluation_time_seconds']} seconds"
    )

    print("\nDetailed classification report:")
    print(metrics["classification_report"])

    print("=" * 70)
    print("TEST EVALUATION COMPLETED SUCCESSFULLY")
    print("=" * 70)


if __name__ == "__main__":
    main()
