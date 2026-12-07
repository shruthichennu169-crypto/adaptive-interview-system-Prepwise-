
import argparse
import re
from pathlib import Path

import numpy as np
import torch
from transformers import AutoModelForTokenClassification, AutoTokenizer

try:
    from .postprocess import postprocess_skills
    from .skill_categorizer import categorize_skills
except ImportError:
    from postprocess import postprocess_skills
    from skill_categorizer import categorize_skills


# =========================================================
# CONFIGURATION
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = (
    BASE_DIR
    / "models"
    / "skill_extraction_stage4"
    / "best_model"
)

MAX_LENGTH = 128
DEVICE = torch.device("cpu")


# =========================================================
# SKILL EXTRACTOR
# =========================================================

class SkillExtractor:

    def __init__(self):

        print("Loading PrepWise skill extraction model...")

        if not MODEL_DIR.exists():
            raise FileNotFoundError(
                f"Model directory not found: {MODEL_DIR}"
            )

        self.tokenizer = AutoTokenizer.from_pretrained(
            str(MODEL_DIR),
            local_files_only=True,
            use_fast=False,
        )

        self.model = AutoModelForTokenClassification.from_pretrained(
            str(MODEL_DIR),
            local_files_only=True,
        )

        self.model.to(DEVICE)
        self.model.eval()

        self.id2label = {
            int(key): value
            for key, value in self.model.config.id2label.items()
        }

        self.label2id = {
            value.upper(): key
            for key, value in self.id2label.items()
        }

        self.outside_id = self.label2id["O"]
        self.begin_id = self.label2id["B-SKILL"]
        self.inside_id = self.label2id["I-SKILL"]

        self.cls_id = self.tokenizer.cls_token_id
        self.sep_id = self.tokenizer.sep_token_id

        if self.cls_id is None or self.sep_id is None:
            raise ValueError(
                "Tokenizer is missing CLS or SEP token IDs."
            )

        self.max_content_tokens = MAX_LENGTH - 2

        print("Model loaded successfully.")
        print(f"Device: {DEVICE}")
        print(f"BIO labels: {self.id2label}")

    # =====================================================
    # TEXT PREPARATION
    # =====================================================

    def prepare_words(self, text):
        """Remove contact details and URLs before model inference."""

        text = re.sub(
            r"(?i)\b(?:linkedin|github|live\s*demo|portfolio)\s*:\s*(?=https?://|www\.)",
            " ",
            text,
        )

        # Remove URLs.
        text = re.sub(
            r"(?i)\b(?:https?://|www\.)\S+",
            " ",
            text,
        )

        # Remove email addresses.
        text = re.sub(
            r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
            " ",
            text,
        )

        # Remove 10-digit phone numbers.
        text = re.sub(
            r"(?<!\d)\d{10}(?!\d)",
            " ",
            text,
        )

        # Remove contact labels.
        text = re.sub(
            r"(?i)\b(?:email|e-mail|phone|mobile|contact)\s*:",
            " ",
            text,
        )

        # Remove leftover resume separators.
        text = re.sub(r"[|]+", " ", text)

        # Normalize whitespace.
        text = re.sub(r"\s+", " ", text).strip()

        return re.findall(r"\S+", text)

    # =====================================================
    # WORD TOKENIZATION
    # =====================================================

    def tokenize_words(self, words):

        word_pieces = []

        for word_index, word in enumerate(words):

            token_ids = self.tokenizer.encode(
                word,
                add_special_tokens=False,
            )

            if not token_ids:
                token_ids = [self.tokenizer.unk_token_id]

            word_pieces.append(
                (word_index, token_ids)
            )

        return word_pieces

    # =====================================================
    # SAFE CHUNK CREATION
    # =====================================================

    def create_inference_chunks(self, words):

        word_pieces = self.tokenize_words(words)

        chunks = []
        current_chunk = []
        current_length = 0

        limit = self.max_content_tokens

        for word_index, token_ids in word_pieces:

            # Handle an unusually long individual word.
            if len(token_ids) > limit:

                if current_chunk:
                    chunks.append(current_chunk)
                    current_chunk = []
                    current_length = 0

                for start in range(0, len(token_ids), limit):

                    piece_chunk = []

                    for piece_index, token_id in enumerate(
                        token_ids[start:start + limit]
                    ):

                        is_first = (
                            start == 0 and piece_index == 0
                        )

                        piece_chunk.append(
                            (token_id, word_index, is_first)
                        )

                    chunks.append(piece_chunk)

                continue

            # Start a new chunk before splitting a normal word.
            if current_length + len(token_ids) > limit:

                if current_chunk:
                    chunks.append(current_chunk)

                current_chunk = []
                current_length = 0

            # Keep all subwords of a normal word together.
            for piece_index, token_id in enumerate(token_ids):

                current_chunk.append(
                    (
                        token_id,
                        word_index,
                        piece_index == 0,
                    )
                )

            current_length += len(token_ids)

        if current_chunk:
            chunks.append(current_chunk)

        return chunks

    # =====================================================
    # PREDICT FIRST-SUBWORD LOGITS
    # =====================================================

    def predict_fragment_logits(self, chunk):

        token_ids = [
            item[0] for item in chunk
        ]

        input_ids = (
            [self.cls_id]
            + token_ids
            + [self.sep_id]
        )

        mapped_items = (
            [None]
            + chunk
            + [None]
        )

        input_tensor = torch.tensor(
            [input_ids],
            dtype=torch.long,
            device=DEVICE,
        )

        attention_mask = torch.ones_like(
            input_tensor
        )

        with torch.no_grad():

            outputs = self.model(
                input_ids=input_tensor,
                attention_mask=attention_mask,
            )

        logits = outputs.logits[0].cpu().numpy()

        word_logits = {}

        for position, item in enumerate(mapped_items):

            if item is None:
                continue

            token_id, word_index, is_first = item

            # Use only the first subword for each word.
            if not is_first:
                continue

            word_logits[word_index] = logits[position]

        return word_logits

    # =====================================================
    # COMBINE CHUNK PREDICTIONS
    # =====================================================

    def predict_word_logits(self, words):

        chunks = self.create_inference_chunks(words)

        combined_logits = {}

        for chunk in chunks:

            chunk_logits = self.predict_fragment_logits(
                chunk
            )

            combined_logits.update(chunk_logits)

        # Preserve original word order.
        return [
            combined_logits.get(
                index,
                np.zeros(len(self.id2label))
            )
            for index in range(len(words))
        ]

    # =====================================================
    # SOFTMAX
    # =====================================================

    @staticmethod
    def softmax(logits):

        shifted = logits - np.max(
            logits,
            axis=-1,
            keepdims=True,
        )

        exp_values = np.exp(shifted)

        return exp_values / np.sum(
            exp_values,
            axis=-1,
            keepdims=True,
        )

    # =====================================================
    # VITERBI BIO DECODING
    # =====================================================

    def viterbi_decode(self, word_logits):

        if len(word_logits) == 0:
            return [], []

        logits = np.asarray(word_logits)

        probabilities = self.softmax(logits)

        log_probabilities = np.log(
            np.maximum(probabilities, 1e-12)
        )

        sequence_length = len(log_probabilities)
        number_of_labels = log_probabilities.shape[1]

        scores = np.full(
            (sequence_length, number_of_labels),
            -np.inf,
        )

        backpointers = np.zeros(
            (sequence_length, number_of_labels),
            dtype=int,
        )

        # I-SKILL cannot start a sequence.
        for label_id in range(number_of_labels):

            if label_id == self.inside_id:
                continue

            scores[0, label_id] = (
                log_probabilities[0, label_id]
            )

        # Dynamic programming.
        for position in range(1, sequence_length):

            for current_label in range(number_of_labels):

                best_score = -np.inf
                best_previous = self.outside_id

                for previous_label in range(number_of_labels):

                    # O cannot transition directly to I-SKILL.
                    if (
                        current_label == self.inside_id
                        and previous_label == self.outside_id
                    ):
                        continue

                    candidate = (
                        scores[position - 1, previous_label]
                        + log_probabilities[
                            position,
                            current_label,
                        ]
                    )

                    if candidate > best_score:

                        best_score = candidate
                        best_previous = previous_label

                scores[position, current_label] = best_score

                backpointers[
                    position,
                    current_label,
                ] = best_previous

        # Backtrack.
        last_label = int(
            np.argmax(scores[-1])
        )

        decoded = [last_label]

        for position in range(sequence_length - 1, 0, -1):

            previous_label = backpointers[
                position,
                decoded[-1],
            ]

            decoded.append(
                int(previous_label)
            )

        decoded.reverse()

        confidence = [
            float(probabilities[position, label_id])
            for position, label_id in enumerate(decoded)
        ]

        return decoded, confidence

    # =====================================================
    # ENTITY EXTRACTION
    # =====================================================

    def extract_entities(
        self,
        words,
        decoded,
        confidence,
    ):

        entities = []

        current_tokens = []
        current_confidences = []

        def save_current():

            if not current_tokens:
                return

            skill = " ".join(
                current_tokens
            ).strip(".,;:!?|")

            if skill:

                entities.append({
                    "skill": skill,
                    "confidence": round(
                        float(
                            np.mean(current_confidences)
                        ) * 100,
                        2,
                    ),
                })

            current_tokens.clear()
            current_confidences.clear()

        for index, word in enumerate(words):

            label = decoded[index]

            if label == self.begin_id:

                save_current()

                current_tokens.append(word)
                current_confidences.append(
                    confidence[index]
                )

            elif label == self.inside_id:

                if current_tokens:

                    current_tokens.append(word)
                    current_confidences.append(
                        confidence[index]
                    )

                else:

                    # Recover an isolated I-SKILL prediction.
                    current_tokens.append(word)
                    current_confidences.append(
                        confidence[index]
                    )

            else:

                save_current()

        save_current()

        return entities

    # =====================================================
    # MAIN PREDICTION
    # =====================================================

    def predict(self, text):

        if not isinstance(text, str):
            raise TypeError(
                "Input must be a string."
            )

        if not text.strip():

            return {
                "skill_count": 0,
                "skills": [],
                "categorized_skills": [],
            }

        words = self.prepare_words(text)

        if not words:

            return {
                "skill_count": 0,
                "skills": [],
                "categorized_skills": [],
            }

        word_logits = self.predict_word_logits(
            words
        )

        decoded, confidence = self.viterbi_decode(
            word_logits
        )

        entities = self.extract_entities(
            words,
            decoded,
            confidence,
        )

        # Remove duplicate predictions.
        unique_entities = []
        seen = set()

        for entity in entities:

            key = entity["skill"].casefold()

            if key in seen:
                continue

            seen.add(key)
            unique_entities.append(entity)

        # Apply existing postprocessing.
        processed_entities = postprocess_skills(
            unique_entities
        )

        # Stage 2: Categorize the extracted technical skills.
        categorized_entities = categorize_skills(
            processed_entities
        )

        return {
            # Original extraction results are preserved.
            "skill_count": len(processed_entities),
            "skills": processed_entities,

            # New categorized results.
            "categorized_skills": categorized_entities,
        }


# =========================================================
# COMMAND-LINE INTERFACE
# =========================================================

def main():

    parser = argparse.ArgumentParser(
        description="PrepWise Resume Skill Extraction"
    )

    parser.add_argument(
        "--text",
        type=str,
        required=True,
        help="Resume text to extract skills from",
    )

    args = parser.parse_args()

    extractor = SkillExtractor()

    result = extractor.predict(
        args.text
    )

    print("\n" + "=" * 60)
    print("PREPWISE - EXTRACTED SKILLS")
    print("=" * 60)

    print(
        f"Skill count: {result['skill_count']}"
    )

    for entity in result["skills"]:

        print(
            f"- {entity['skill']} "
            f"(confidence: {entity['confidence']:.2f}%)"
        )

    print("\n" + "=" * 60)
    print("PREPWISE - CATEGORIZED TECHNICAL SKILLS")
    print("=" * 60)

    for category in result["categorized_skills"]:

        print(f"\n{category['category']}")

        for subcategory in category["subcategories"]:

            print(f"  {subcategory['subcategory']}")

            for entity in subcategory["skills"]:

                print(
                    f"    - {entity['skill']} "
                    f"(confidence: {entity['confidence']:.2f}%)"
                )


if __name__ == "__main__":
    main()
