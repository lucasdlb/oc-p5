from pathlib import Path

import joblib  # type: ignore

MODEL_PATH = Path("model/model_bundle.joblib")


def load_model_bundle():
    bundle = joblib.load(MODEL_PATH)
    return bundle["model"], bundle["threshold"]
