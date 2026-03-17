"""Model loader utilities for loading the pre-trained ML bundle."""

from typing import Any, Tuple

import joblib  # type: ignore

from app.config import settings


def load_model_bundle() -> Tuple[Any, float, set[int]]:
    """Load the pre-trained model bundle from disk.

    The bundle contains:
        - model: The trained classifier
        - threshold: Decision threshold for binary prediction
        - train_id_employee: Set of employee IDs used in training

    Returns:
        Tuple of (model, threshold, train_id_employee)
    """
    bundle: dict[str, Any] = joblib.load(settings.model_path)
    return bundle["model"], bundle["threshold"], bundle["train_id_employee"]
