import logging

import pandas as pd

logger = logging.getLogger(__name__)


def make_prediction(model, threshold, input_data: dict):
    logger.debug("Received input", extra={"input": input_data})

    df = pd.DataFrame([input_data])

    proba = model.decision_function(X=df)[0]
    prediction = int(proba >= threshold)

    logger.info(
        "Prediction made",
        extra={
            "probability": round(float(proba), 4),
            "prediction": prediction,
        },
    )

    return {"probability": float(proba), "prediction": prediction}
