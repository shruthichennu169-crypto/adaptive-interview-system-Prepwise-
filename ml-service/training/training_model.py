
import json
import time
from pathlib import Path

import torch
from datasets import Dataset
from transformers import (
    AutoTokenizer,
    AutoModelForTokenClassification,
    TrainingArguments,
    Trainer,
    EarlyStoppingCallback,
)
from transformers.trainer_utils import get_last_checkpoint

from train import (
    BASE_DIR,
    DATA_DIR,
    MODEL_NAME,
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
# PREPWISE - ACTUAL MODEL TRAINING
# ============================================================

TRAIN_FILE = DATA_DIR / "train.jsonl"
VALIDATION_FILE = DATA_DIR / "validation.jsonl"

MODEL_DIR = BASE_DIR / "models" / "skill_extraction"
CHECKPOINT_DIR = MODEL_DIR / "checkpoints"
FINAL_MODEL_DIR = MODEL_DIR / "best_model"

EVALUATION_DIR = BASE_DIR / "evaluation"

SEED = 42

EPOCHS = 3

TRAIN_BATCH_SIZE = 4
EVAL_BATCH_SIZE = 4

GRADIENT_ACCUMULATION_STEPS = 2

LEARNING_RATE = 2e-5
WEIGHT_DECAY = 0.01
WARMUP_STEPS = 500

EARLY_STOPPING_PATIENCE = 2
EARLY_STOPPING_THRESHOLD = 0.001


# ============================================================
# PREPARE DATA
# ============================================================

def prepare_split(records, tokenizer, split_name):

    prepared_rows = []
    total_chunks = 0

    start_time = time.time()

    print("\n" + "=" * 65)
    print(f"PREPARING {split_name.upper()} DATASET")
    print("=" * 65)

    for record_index, record in enumerate(records):

        tokens = record["tokens"]
        tags = record["ner_tags"]

        validate_bio_tags(tokens, tags)

        tokens, tags = preprocess_tokens(
            tokens,
            tags,
        )

        tokens, tags = split_oversized_o_tokens(
            tokens,
            tags,
            tokenizer,
        )

        validate_bio_tags(tokens, tags)

        chunks = create_safe_chunks(
            tokens,
            tags,
            tokenizer,
        )

        for chunk_tokens, chunk_tags in chunks:

            encoded = tokenizer(
                chunk_tokens,
                is_split_into_words=True,
                truncation=False,
                max_length=MAX_LENGTH,
                padding="max_length",
            )

            labels = align_labels(
                encoded,
                chunk_tags,
            )

            if len(encoded["input_ids"]) != MAX_LENGTH:

                raise ValueError(
                    "Unexpected input sequence length."
                )

            if len(encoded["attention_mask"]) != MAX_LENGTH:

                raise ValueError(
                    "Unexpected attention mask length."
                )

            if len(labels) != MAX_LENGTH:

                raise ValueError(
                    "Unexpected label sequence length."
                )

            prepared_rows.append({

                "input_ids": encoded["input_ids"],

                "attention_mask": encoded["attention_mask"],

                "labels": labels,

            })

            total_chunks += 1

        if (

            (record_index + 1) % 250 == 0

            or record_index + 1 == len(records)

        ):

            elapsed = time.time() - start_time

            print(

                f"{split_name}: "

                f"{record_index + 1}/{len(records)} records | "

                f"Chunks: {total_chunks} | "

                f"Time: {elapsed:.2f}s"

            )

    elapsed = time.time() - start_time

    print("\nDataset preparation completed.")

    print("Split:", split_name)
    print("Records:", len(records))
    print("Chunks:", total_chunks)
    print("Preparation time:", round(elapsed, 2), "seconds")

    return Dataset.from_list(prepared_rows)


# ============================================================
# ENTITY-LEVEL METRICS
# ============================================================

def compute_metrics(eval_prediction):

    from seqeval.metrics import (
        precision_score,
        recall_score,
        f1_score,
        accuracy_score,
    )

    predictions = eval_prediction.predictions

    if isinstance(predictions, tuple):

        predictions = predictions[0]

    predictions = predictions.argmax(
        axis=-1
    )

    labels = eval_prediction.label_ids

    true_sequences = []
    predicted_sequences = []

    for predicted_row, label_row in zip(
        predictions,
        labels,
    ):

        true_sequence = []
        predicted_sequence = []

        for predicted_id, label_id in zip(
            predicted_row,
            label_row,
        ):

            if label_id == -100:

                continue

            true_sequence.append(
                ID2LABEL[int(label_id)]
            )

            predicted_sequence.append(
                ID2LABEL[int(predicted_id)]
            )

        true_sequences.append(
            true_sequence
        )

        predicted_sequences.append(
            predicted_sequence
        )

    return {

        "precision": precision_score(
            true_sequences,
            predicted_sequences,
        ),

        "recall": recall_score(
            true_sequences,
            predicted_sequences,
        ),

        "f1": f1_score(
            true_sequences,
            predicted_sequences,
        ),

        "accuracy": accuracy_score(
            true_sequences,
            predicted_sequences,
        ),

    }


# ============================================================
# SAVE JSON REPORT
# ============================================================

def save_json(data, file_path):

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with open(
        file_path,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False,
        )

    print(
        "Report saved:",
        file_path,
    )


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("PREPWISE - DISTILBERT SKILL EXTRACTION TRAINING")
    print("=" * 70)

    print("Model:", MODEL_NAME)
    print("Maximum sequence length:", MAX_LENGTH)
    print("Epochs:", EPOCHS)
    print("Train batch size:", TRAIN_BATCH_SIZE)
    print("Evaluation batch size:", EVAL_BATCH_SIZE)
    print("Gradient accumulation:", GRADIENT_ACCUMULATION_STEPS)
    print("Learning rate:", LEARNING_RATE)
    print("Warmup steps:", WARMUP_STEPS)
    print("Weight decay:", WEIGHT_DECAY)
    print("CPU threads:", torch.get_num_threads())
    print("PyTorch version:", torch.__version__)

    torch.manual_seed(SEED)

    if torch.cuda.is_available():

        device = "CUDA"

    else:

        device = "CPU"

    print("\nTraining device:", device)

    # --------------------------------------------------------
    # LOAD DATA
    # --------------------------------------------------------

    print("\nLoading training dataset...")

    train_records = load_jsonl(
        TRAIN_FILE
    )

    print(
        "Train records:",
        len(train_records),
    )

    print("\nLoading validation dataset...")

    validation_records = load_jsonl(
        VALIDATION_FILE
    )

    print(
        "Validation records:",
        len(validation_records),
    )

    # --------------------------------------------------------
    # TOKENIZER
    # --------------------------------------------------------

    print("\nLoading tokenizer...")

    tokenizer = AutoTokenizer.from_pretrained(
        MODEL_NAME
    )

    print(
        "Tokenizer loaded successfully."
    )

    # --------------------------------------------------------
    # PREPARE TRAINING DATA
    # --------------------------------------------------------

    train_dataset = prepare_split(
        train_records,
        tokenizer,
        "train",
    )

    # --------------------------------------------------------
    # PREPARE VALIDATION DATA
    # --------------------------------------------------------

    validation_dataset = prepare_split(
        validation_records,
        tokenizer,
        "validation",
    )

    # --------------------------------------------------------
    # LOAD MODEL
    # --------------------------------------------------------

    print("\nLoading pretrained DistilBERT...")

    model = AutoModelForTokenClassification.from_pretrained(

        MODEL_NAME,

        num_labels=len(LABEL2ID),

        id2label=ID2LABEL,

        label2id=LABEL2ID,

    )

    print(
        "Model loaded successfully."
    )

    # --------------------------------------------------------
    # DIRECTORIES
    # --------------------------------------------------------

    CHECKPOINT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    EVALUATION_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    # --------------------------------------------------------
    # TRAINING CONFIGURATION
    # --------------------------------------------------------

    training_args = TrainingArguments(

        output_dir=str(CHECKPOINT_DIR),

        num_train_epochs=EPOCHS,

        per_device_train_batch_size=TRAIN_BATCH_SIZE,

        per_device_eval_batch_size=EVAL_BATCH_SIZE,

        gradient_accumulation_steps=GRADIENT_ACCUMULATION_STEPS,

        learning_rate=LEARNING_RATE,

        weight_decay=WEIGHT_DECAY,

        warmup_steps=WARMUP_STEPS,

        optim="adamw_torch",

        eval_strategy="epoch",

        save_strategy="epoch",

        logging_strategy="steps",

        logging_steps=100,

        save_total_limit=3,

        load_best_model_at_end=True,

        metric_for_best_model="f1",

        greater_is_better=True,

        seed=SEED,

        data_seed=SEED,

        dataloader_num_workers=0,

        dataloader_pin_memory=False,

        report_to="none",

        use_cpu=not torch.cuda.is_available(),

    )

    # --------------------------------------------------------
    # TRAINER
    # --------------------------------------------------------

    trainer = Trainer(

        model=model,

        args=training_args,

        train_dataset=train_dataset,

        eval_dataset=validation_dataset,

        processing_class=tokenizer,

        compute_metrics=compute_metrics,

        callbacks=[

            EarlyStoppingCallback(

                early_stopping_patience=EARLY_STOPPING_PATIENCE,

                early_stopping_threshold=EARLY_STOPPING_THRESHOLD,

            )

        ],

    )

    # --------------------------------------------------------
    # CHECKPOINT RECOVERY
    # --------------------------------------------------------

    last_checkpoint = get_last_checkpoint(
        str(CHECKPOINT_DIR)
    )

    if last_checkpoint:

        print("\nExisting checkpoint detected.")

        print(
            "Checkpoint:",
            last_checkpoint,
        )

        print(
            "Resume training enabled."
        )

    else:

        print("\nNo existing checkpoint found.")

        print(
            "Starting fresh training."
        )

    # --------------------------------------------------------
    # TRAIN
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("TRAINING STARTED")
    print("=" * 70)

    start_time = time.time()

    train_result = trainer.train(

        resume_from_checkpoint=last_checkpoint

    )

    training_time = time.time() - start_time

    print("\nTraining completed.")

    print(
        "Training time:",
        round(training_time, 2),
        "seconds",
    )

    # --------------------------------------------------------
    # SAVE BEST MODEL
    # --------------------------------------------------------

    print("\nSaving best model...")

    FINAL_MODEL_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    trainer.save_model(
        str(FINAL_MODEL_DIR)
    )

    tokenizer.save_pretrained(
        str(FINAL_MODEL_DIR)
    )

    # --------------------------------------------------------
    # FINAL VALIDATION
    # --------------------------------------------------------

    print("\nRunning final validation evaluation...")

    validation_metrics = trainer.evaluate(
        eval_dataset=validation_dataset
    )

    # --------------------------------------------------------
    # SAVE REPORTS
    # --------------------------------------------------------

    train_metrics = train_result.metrics

    train_metrics[
        "total_training_time_seconds"
    ] = round(
        training_time,
        2,
    )

    save_json(

        train_metrics,

        EVALUATION_DIR / "training_metrics.json",

    )

    save_json(

        validation_metrics,

        EVALUATION_DIR / "training_validation_metrics.json",

    )

    # --------------------------------------------------------
    # SUMMARY
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("PREPWISE TRAINING SUMMARY")
    print("=" * 70)

    for key, value in validation_metrics.items():

        print(
            f"{key}: {value}"
        )

    print("\nBest checkpoint:")

    print(
        trainer.state.best_model_checkpoint
    )

    print("\nBest validation metric:")

    print(
        trainer.state.best_metric
    )

    print("\nBest model saved at:")

    print(
        FINAL_MODEL_DIR
    )

    print("\nEvaluation reports saved at:")

    print(
        EVALUATION_DIR
    )

    print("\n" + "=" * 70)
    print("TRAINING COMPLETED SUCCESSFULLY")
    print("=" * 70)


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":

    main()
