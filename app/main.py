"""FastAPI application for employee attrition prediction."""

from typing import Any

from fastapi import FastAPI

from app.config_logging import setup_logging
from app.model_loader import load_model_bundle
from app.predictor import make_prediction
from app.schema import EmployeeRecord

setup_logging()

app = FastAPI(title="OC-P5 ML API")

model, threshold, train_id_employee = load_model_bundle()


@app.get("/")
def root() -> dict[str, str]:
    """Health check endpoint."""
    return {"message": "API is running 🚀"}


@app.post("/predict")
def predict(data: EmployeeRecord) -> dict[str, Any]:
    """Predict employee attrition.

    Args:
        data: Employee record with all required features

    Returns:
        Dictionary with probability, prediction, and warnings
    """
    result = make_prediction(
        model=model,
        threshold=threshold,
        input_data=data.model_dump(),
        train_id_employee=train_id_employee,
    )
    return result
