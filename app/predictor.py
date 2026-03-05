import logging

import pandas as pd

logging.basicConfig(
    level=logging.INFO,
    filename="app.log",
    filemode="a",  # append mode
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)


def make_prediction(model, threshold, input_data: dict):
    logger.info(f"Input dict: {input_data}")

    df = pd.DataFrame([input_data])

    proba = model.decision_function(X=df)[0]
    prediction = int(proba >= threshold)

    return {"probability": float(proba), "prediction": prediction}
