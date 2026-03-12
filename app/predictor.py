import logging

import pandas as pd

logger = logging.getLogger(__name__)


def make_prediction(model, threshold, input_data: dict, train_id_employee=None):
    logger.debug("Received input", extra={"input": input_data})

    df = pd.DataFrame([input_data])

    proba = model.decision_function(X=df)[0]
    prediction = int(proba >= threshold)

    employee_id = input_data.get("id_employee")
    in_training_set = employee_id in train_id_employee if employee_id else False
    warnings_msg = "Employee was in training set" if in_training_set else None

    if warnings_msg:
        logger.warning(
            f"Prediction made on Employee used on train set ID:{employee_id}",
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
