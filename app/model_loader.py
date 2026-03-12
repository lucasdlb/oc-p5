import joblib  # type: ignore

from app.config import settings


def load_model_bundle():
    bundle = joblib.load(settings.model_path)
    return bundle["model"], bundle["threshold"], bundle["train_id_employee"]
