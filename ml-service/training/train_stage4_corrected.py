import runpy
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "training"))

import training_model as training

training.TRAIN_FILE = BASE_DIR / "data" / "splits_stage4_corrected" / "train.jsonl"
training.VALIDATION_FILE = BASE_DIR / "data" / "splits_stage4_corrected" / "validation.jsonl"

training.MODEL_DIR = BASE_DIR / "models" / "skill_extraction_stage4"
training.CHECKPOINT_DIR = training.MODEL_DIR / "checkpoints"
training.FINAL_MODEL_DIR = training.MODEL_DIR / "best_model"
training.EVALUATION_DIR = BASE_DIR / "evaluation" / "stage4_corrected"

training.main()
