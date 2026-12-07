
import json
import time
from pathlib import Path

import torch
from transformers import (
    AutoTokenizer,
    AutoModelForTokenClassification,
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
)


# ============================================================
# PREPWISE - VALIDATION ERROR ANALYSIS
# ============================================================

MODEL_DIR = (
    BASE_DIR
    / "models"
    / "skill_extraction_stage4"
    / "best_model"
)

VALIDATION_FILE = (
    BASE_DIR
    / "data"
    / "splits_stage4_corrected"
    / "validation.jsonl"
)

EVALUATION_DIR = BASE_DIR / "evaluation" / "stage4_error_analysis"

REPORT_FILE = (
    EVALUATION_DIR
    / "error_analysis_report.json"
)

ERRORS_FILE = (
    EVALUATION_DIR
    / "skill_extraction_errors.jsonl"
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
# BIO ENTITY EXTRACTION
# ============================================================

def extract_entities(tags):

    entities = []
    invalid_transitions = 0

    start = None

    for index, tag in enumerate(tags):

        if tag == "B-SKILL":

            if start is not None:
                entities.append((start, index))

            start = index

        elif tag == "I-SKILL":

            if start is None:

                invalid_transitions += 1

                # Recover the malformed entity for diagnostics.
                start = index

        elif tag == "O":

            if start is not None:
                entities.append((start, index))
                start = None

        else:

            raise ValueError(
                f"Unknown BIO tag: {tag}"
            )

    if start is not None:
        entities.append((start, len(tags)))

    return entities, invalid_transitions


# ============================================================
# ENTITY TEXT
# ============================================================

def entity_text(tokens, span):

    start, end = span

    return " ".join(tokens[start:end])


def make_context(tokens, span, window=5):

    start, end = span

    left = max(0, start - window)
    right = min(len(tokens), end + window)

    return " ".join(tokens[left:right])


# ============================================================
# TOKENIZATION AND CHUNK PREPARATION
# ============================================================

def prepare_validation_data(
    records,
    tokenizer,
):

    pending_chunks = []

    all_tokens = []
    all_reference_tags = []

    total_words = 0
    total_entities = 0
    missing_subword_count = 0

    print("\nPreparing validation resumes...")

    for record_index, record in enumerate(records):

        original_tokens = record["tokens"]
        original_tags = record["ner_tags"]

        # Original annotation validation.
        validate_bio_tags(
            original_tokens,
            original_tags,
        )

        # Same preprocessing as training.
        tokens, tags = preprocess_tokens(
            original_tokens,
            original_tags,
        )

        tokens, tags = split_oversized_o_tokens(
            tokens,
            tags,
            tokenizer,
        )

        validate_bio_tags(
            tokens,
            tags,
        )

        all_tokens.append(tokens)
        all_reference_tags.append(tags)

        total_words += len(tokens)

        total_entities += sum(
            1 for tag in tags
            if tag == "B-SKILL"
        )

        # Same atomic BIO chunking as training.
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

            word_ids = encoded.word_ids()

            if word_ids is None:
                raise ValueError(
                    "Tokenizer did not return word IDs."
                )

            if not (
                len(input_ids)
                == len(attention_mask)
                == len(word_ids)
                == MAX_LENGTH
            ):

                raise ValueError(
                    f"Sequence length mismatch in "
                    f"resume {record_index}"
                )

            # Determine which original words have
            # at least one tokenizer subword.
            represented_word_ids = {
                word_id
                for word_id in word_ids
                if word_id is not None
            }

            expected_word_ids = set(
                range(len(chunk_tokens))
            )

            missing_word_ids = (
                expected_word_ids - represented_word_ids
            )

            if missing_word_ids:

                missing_subword_count += len(
                    missing_word_ids
                )

                # Record exact missing tokens for diagnostics.
                missing_details = [
                    {
                        "resume_index": record_index,
                        "chunk_index": len(pending_chunks),
                        "word_index": word_id,
                        "token": chunk_tokens[word_id],
                        "reference_tag": chunk_tags[word_id],
                    }
                    for word_id in sorted(missing_word_ids)
                ]

            else:
                missing_details = []

            pending_chunks.append({

                "record_index": record_index,

                "chunk_index": len(pending_chunks),

                "tokens": chunk_tokens,

                "tags": chunk_tags,

                "input_ids": input_ids,

                "attention_mask": attention_mask,

                "word_ids": word_ids,

                "missing_word_details": missing_details,

            })

            reconstructed_tokens.extend(chunk_tokens)
            reconstructed_tags.extend(chunk_tags)

        # Confirm complete chunk reconstruction.
        if reconstructed_tokens != tokens:

            raise ValueError(
                f"Token coverage failure in resume "
                f"{record_index}"
            )

        if reconstructed_tags != tags:

            raise ValueError(
                f"BIO coverage failure in resume "
                f"{record_index}"
            )

        if (record_index + 1) % 100 == 0:

            print(
                f"Prepared {record_index + 1}/"
                f"{len(records)} resumes"
            )

    print("\nValidation preparation completed.")

    print("Resumes:", len(records))

    print("Chunks:", len(pending_chunks))

    print("Words:", total_words)

    print("Reference skill entities:", total_entities)

    print(
        "Words without tokenizer subwords:",
        missing_subword_count,
    )

    return (
        pending_chunks,
        all_tokens,
        all_reference_tags,
        missing_subword_count,
    )


# ============================================================
# FIRST-SUBWORD PREDICTION ALIGNMENT
# ============================================================

def align_predictions_to_words(
    word_ids,
    prediction_ids,
    chunk_tokens,
):

    if len(word_ids) != len(prediction_ids):

        raise ValueError(
            "Word ID and prediction sequence lengths differ."
        )

    word_predictions = {}

    for word_id, prediction_id in zip(
        word_ids,
        prediction_ids,
    ):

        if word_id is None:
            continue

        if word_id < 0 or word_id >= len(chunk_tokens):

            raise ValueError(
                f"Invalid word ID: {word_id}"
            )

        if prediction_id not in ID2LABEL:

            raise ValueError(
                f"Unknown prediction label ID: {prediction_id}"
            )

        # Keep the FIRST subword prediction only.
        # This matches the training label alignment.
        if word_id not in word_predictions:

            word_predictions[word_id] = ID2LABEL[
                prediction_id
            ]

    chunk_predictions = []

    missing_word_ids = []

    for word_index in range(len(chunk_tokens)):

        if word_index in word_predictions:

            chunk_predictions.append(
                word_predictions[word_index]
            )

        else:

            # A word with no tokenizer subwords cannot
            # receive a model prediction.
            # Mark it O and record it separately.
            chunk_predictions.append("O")

            missing_word_ids.append(word_index)

    if len(chunk_predictions) != len(chunk_tokens):

        raise ValueError(
            "Prediction reconstruction failed."
        )

    return chunk_predictions, missing_word_ids


# ============================================================
# MODEL INFERENCE
# ============================================================

def predict_validation_records(
    pending_chunks,
    all_tokens,
    device,
    model,
):

    all_predictions = [
        [] for _ in all_tokens
    ]

    missing_subword_details = []

    print("\nRunning model predictions...")

    model.eval()

    start_time = time.time()

    total_chunks = len(pending_chunks)

    with torch.inference_mode():

        for batch_start in range(
            0,
            total_chunks,
            BATCH_SIZE,
        ):

            batch_chunks = pending_chunks[
                batch_start:batch_start + BATCH_SIZE
            ]

            input_ids = torch.tensor(
                [
                    chunk["input_ids"]
                    for chunk in batch_chunks
                ],
                dtype=torch.long,
                device=device,
            )

            attention_mask = torch.tensor(
                [
                    chunk["attention_mask"]
                    for chunk in batch_chunks
                ],
                dtype=torch.long,
                device=device,
            )

            outputs = model(
                input_ids=input_ids,
                attention_mask=attention_mask,
            )

            prediction_ids = torch.argmax(
                outputs.logits,
                dim=-1,
            ).cpu().tolist()

            for chunk, chunk_prediction_ids in zip(
                batch_chunks,
                prediction_ids,
            ):

                chunk_predictions, missing_word_ids = (
                    align_predictions_to_words(
                        chunk["word_ids"],
                        chunk_prediction_ids,
                        chunk["tokens"],
                    )
                )

                record_index = chunk["record_index"]

                if missing_word_ids:

                    for word_index in missing_word_ids:

                        missing_subword_details.append({
                            "resume_index": record_index,
                            "chunk_index": chunk["chunk_index"],
                            "word_index": word_index,
                            "token": chunk["tokens"][word_index],
                            "reference_tag": chunk["tags"][word_index],
                        })

                all_predictions[record_index].extend(
                    chunk_predictions
                )

            completed = min(
                batch_start + len(batch_chunks),
                total_chunks,
            )

            if (
                completed % 400 == 0
                or completed == total_chunks
            ):

                print(
                    f"Predicted chunks: "
                    f"{completed}/{total_chunks}"
                )

    elapsed = time.time() - start_time

    # Final word-level coverage verification.
    for record_index in range(len(all_tokens)):

        expected_count = len(
            all_tokens[record_index]
        )

        actual_count = len(
            all_predictions[record_index]
        )

        if expected_count != actual_count:

            raise ValueError(
                f"Final prediction coverage failed "
                f"for resume {record_index}. "
                f"Expected {expected_count}, "
                f"received {actual_count}."
            )

    print("\nModel inference completed.")

    print("Inference time:", round(elapsed, 2), "seconds")

    print(
        "Missing-subword tokens:",
        len(missing_subword_details),
    )

    return (
        all_predictions,
        missing_subword_details,
        elapsed,
    )


# ============================================================
# PARTIAL BOUNDARY MATCHING
# ============================================================

def find_partial_matches(
    missed_entities,
    false_entities,
):

    matches = []

    used_false = set()

    for missed in missed_entities:

        missed_start, missed_end = missed

        best_index = None
        best_overlap = 0

        for index, false in enumerate(false_entities):

            if index in used_false:
                continue

            false_start, false_end = false

            overlap = max(
                0,
                min(missed_end, false_end)
                - max(missed_start, false_start),
            )

            if overlap > best_overlap:

                best_overlap = overlap
                best_index = index

        if best_index is not None:

            false = false_entities[best_index]

            union = max(
                missed_end,
                false[1],
            ) - min(
                missed_start,
                false[0],
            )

            iou = (
                best_overlap / union
                if union > 0
                else 0
            )

            matches.append({

                "reference_span": missed,

                "predicted_span": false,

                "overlapping_tokens": best_overlap,

                "intersection_over_union": round(
                    iou,
                    4,
                ),

            })

            used_false.add(best_index)

    return matches


# ============================================================
# ENTITY ERROR ANALYSIS
# ============================================================

def analyze_predictions(
    tokens_by_record,
    reference_by_record,
    predictions_by_record,
):

    total_tp = 0
    total_fp = 0
    total_fn = 0

    invalid_reference_transitions = 0
    invalid_prediction_transitions = 0

    exact_match_records = 0

    missed_skills = []
    false_predictions = []
    partial_matches = []

    print("\nAnalyzing skill extraction errors...")

    for record_index in range(len(tokens_by_record)):

        tokens = tokens_by_record[record_index]

        reference_tags = reference_by_record[
            record_index
        ]

        predicted_tags = predictions_by_record[
            record_index
        ]

        if not (
            len(tokens)
            == len(reference_tags)
            == len(predicted_tags)
        ):

            raise ValueError(
                f"Token/tag/prediction mismatch "
                f"in resume {record_index}"
            )

        reference_entities, reference_invalid = (
            extract_entities(reference_tags)
        )

        predicted_entities, predicted_invalid = (
            extract_entities(predicted_tags)
        )

        invalid_reference_transitions += (
            reference_invalid
        )

        invalid_prediction_transitions += (
            predicted_invalid
        )

        reference_set = set(reference_entities)

        predicted_set = set(predicted_entities)

        true_positives = (
            reference_set & predicted_set
        )

        false_negatives = (
            reference_set - predicted_set
        )

        false_positives = (
            predicted_set - reference_set
        )

        total_tp += len(true_positives)
        total_fn += len(false_negatives)
        total_fp += len(false_positives)

        if reference_entities == predicted_entities:

            exact_match_records += 1

        missed_list = sorted(false_negatives)

        false_list = sorted(false_positives)

        record_partial_matches = find_partial_matches(
            missed_list,
            false_list,
        )

        for span in missed_list:

            missed_skills.append({

                "resume_index": record_index,

                "skill": entity_text(tokens, span),

                "token_span": list(span),

                "context": make_context(tokens, span),

            })

        for span in false_list:

            false_predictions.append({

                "resume_index": record_index,

                "predicted_skill": entity_text(
                    tokens,
                    span,
                ),

                "token_span": list(span),

                "context": make_context(tokens, span),

            })

        for match in record_partial_matches:

            reference_span = match["reference_span"]

            predicted_span = match["predicted_span"]

            partial_matches.append({

                "resume_index": record_index,

                "reference_skill": entity_text(
                    tokens,
                    reference_span,
                ),

                "predicted_skill": entity_text(
                    tokens,
                    predicted_span,
                ),

                "reference_span": list(reference_span),

                "predicted_span": list(predicted_span),

                "overlapping_tokens": (
                    match["overlapping_tokens"]
                ),

                "intersection_over_union": (
                    match["intersection_over_union"]
                ),

                "context": make_context(
                    tokens,
                    reference_span,
                ),

            })

        if (record_index + 1) % 100 == 0:

            print(
                f"Analyzed {record_index + 1}/"
                f"{len(tokens_by_record)} resumes"
            )

    precision = (
        total_tp / (total_tp + total_fp)
        if total_tp + total_fp
        else 0.0
    )

    recall = (
        total_tp / (total_tp + total_fn)
        if total_tp + total_fn
        else 0.0
    )

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall
        else 0.0
    )

    metrics = {

        "validation_resumes": len(tokens_by_record),

        "reference_entities": total_tp + total_fn,

        "predicted_entities": total_tp + total_fp,

        "true_positives": total_tp,

        "false_positives": total_fp,

        "false_negatives": total_fn,

        "precision": round(precision, 6),

        "recall": round(recall, 6),

        "f1": round(f1, 6),

        "exact_entity_match_resumes": (
            exact_match_records
        ),

        "missed_skill_count": len(missed_skills),

        "false_prediction_count": len(false_predictions),

        "partial_boundary_match_count": len(
            partial_matches
        ),

        "invalid_reference_bio_transitions": (
            invalid_reference_transitions
        ),

        "invalid_prediction_bio_transitions": (
            invalid_prediction_transitions
        ),

        "evaluation_method": "Exact entity span matching",

    }

    return (
        metrics,
        missed_skills,
        false_predictions,
        partial_matches,
    )


# ============================================================
# SAVE REPORTS
# ============================================================

def save_results(
    metrics,
    missed_skills,
    false_predictions,
    partial_matches,
    missing_subword_details,
):

    EVALUATION_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    report = {

        "project": "PrepWise",

        "model": "DistilBERT",

        "split": "validation",

        "metrics": metrics,

        "analysis": {

            "missed_skills": missed_skills,

            "false_predictions": false_predictions,

            "partial_boundary_matches": partial_matches,

            "tokens_without_subwords": (
                missing_subword_details
            ),

        },

    }

    with open(
        REPORT_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False,
        )

    print("\nDetailed report saved:")
    print(REPORT_FILE)

    # Line-by-line error report.
    with open(
        ERRORS_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        categories = [

            ("missed_skill", missed_skills),

            ("false_prediction", false_predictions),

            ("partial_boundary_match", partial_matches),

            ("token_without_subword", missing_subword_details),

        ]

        for category, items in categories:

            for item in items:

                result = {

                    "error_type": category,

                    **item,

                }

                file.write(
                    json.dumps(
                        result,
                        ensure_ascii=False,
                    ) + "\n"
                )

    print("\nIndividual errors saved:")
    print(ERRORS_FILE)


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("PREPWISE - SKILL EXTRACTION ERROR ANALYSIS")
    print("=" * 70)

    if not MODEL_DIR.exists():

        raise FileNotFoundError(
            f"Trained model missing: {MODEL_DIR}"
        )

    if not VALIDATION_FILE.exists():

        raise FileNotFoundError(
            f"Validation dataset missing: {VALIDATION_FILE}"
        )

    print("\nLoading validation records...")

    records = load_jsonl(
        VALIDATION_FILE
    )

    if len(records) != 525:

        raise ValueError(
            f"Expected 525 validation resumes, "
            f"found {len(records)}."
        )

    print("Validation resumes:", len(records))

    print("\nLoading saved tokenizer...")

    tokenizer = AutoTokenizer.from_pretrained(
        str(MODEL_DIR),
        local_files_only=True,
    )

    if not tokenizer.is_fast:

        raise ValueError(
            "Fast tokenizer is required for word alignment."
        )

    print("Tokenizer loaded.")

    print("\nLoading trained model...")

    model = AutoModelForTokenClassification.from_pretrained(
        str(MODEL_DIR),
        local_files_only=True,
    )

    expected_labels = {
        index: label
        for index, label in ID2LABEL.items()
    }

    actual_labels = {
        int(index): label
        for index, label in model.config.id2label.items()
    }

    if actual_labels != expected_labels:

        raise ValueError(
            f"Model label mapping mismatch.\n"
            f"Expected: {expected_labels}\n"
            f"Actual: {actual_labels}"
        )

    if model.config.num_labels != len(LABEL2ID):

        raise ValueError(
            "Unexpected number of model labels."
        )

    device = torch.device(
        "cuda" if torch.cuda.is_available() else "cpu"
    )

    model.to(device)

    print("Model loaded successfully.")

    print("Device:", device)

    # --------------------------------------------------------
    # PREPARE VALIDATION DATA
    # --------------------------------------------------------

    (
        pending_chunks,
        all_tokens,
        all_reference_tags,
        missing_subword_count,
    ) = prepare_validation_data(
        records,
        tokenizer,
    )

    # --------------------------------------------------------
    # RUN INFERENCE
    # --------------------------------------------------------

    (
        all_predictions,
        missing_subword_details,
        inference_time,
    ) = predict_validation_records(
        pending_chunks,
        all_tokens,
        device,
        model,
    )

    # --------------------------------------------------------
    # ANALYZE ERRORS
    # --------------------------------------------------------

    (
        metrics,
        missed_skills,
        false_predictions,
        partial_matches,
    ) = analyze_predictions(
        all_tokens,
        all_reference_tags,
        all_predictions,
    )

    metrics["chunks_processed"] = len(
        pending_chunks
    )

    metrics["inference_time_seconds"] = round(
        inference_time,
        2,
    )

    metrics["words_without_subwords"] = (
        missing_subword_count
    )

    # --------------------------------------------------------
    # SAVE REPORTS
    # --------------------------------------------------------

    save_results(
        metrics,
        missed_skills,
        false_predictions,
        partial_matches,
        missing_subword_details,
    )

    # --------------------------------------------------------
    # PRINT SUMMARY
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("PREPWISE ERROR ANALYSIS SUMMARY")
    print("=" * 70)

    for key, value in metrics.items():

        print(f"{key}: {value}")

    print("\nExample missed skills:")

    for item in missed_skills[:15]:

        print(
            f"- Resume {item['resume_index']}: "
            f"{item['skill']}"
        )

    print("\nExample false predictions:")

    for item in false_predictions[:15]:

        print(
            f"- Resume {item['resume_index']}: "
            f"{item['predicted_skill']}"
        )

    print("\nExample partial boundary matches:")

    for item in partial_matches[:15]:

        print(
            f"- Expected: {item['reference_skill']} | "
            f"Predicted: {item['predicted_skill']}"
        )

    print("\n" + "=" * 70)
    print("ERROR ANALYSIS COMPLETED SUCCESSFULLY")
    print("=" * 70)


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":

    main()
