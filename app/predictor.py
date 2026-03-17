"""Prediction logic for employee attrition."""

import logging
from typing import Any, Optional

import pandas as pd

logger = logging.getLogger(__name__)


def make_prediction(
    model: Any,
    threshold: float,
    input_data: dict[str, Any],
    train_id_employee: Optional[list[int]] = None,
) -> dict[str, Any]:
    """Make an attrition prediction for an employee.

    Args:
        model: Trained classifier with decision_function method
        threshold: Decision threshold for binary prediction
        input_data: Employee data dictionary
        train_id_employee: Set of employee IDs from training set

    Returns:
        Dictionary with probability, prediction, and optional warnings
    """
    logger.debug("Received input", extra={"input": input_data})

    df = pd.DataFrame([input_data])

    proba: float = model.decision_function(X=df)[0]
    prediction: int = int(proba >= threshold)

    id_employee = input_data.get("id_employee")
    in_training_set = (
        id_employee in train_id_employee if train_id_employee is not None else False
    )
    warnings_msg: Optional[str] = (
        "Employee was in training set" if in_training_set else None
    )

    if warnings_msg:
        logger.warning(
            f"Prediction made on Employee used on train set ID:{id_employee}",
        )

    logger.info(
        "Prediction made",
        extra={
            "probability": round(float(proba), 4),
            "prediction": prediction,
        },
    )

    return {
        "probability": float(proba),
        "prediction": prediction,
        "warnings_msg": warnings_msg,
    }
