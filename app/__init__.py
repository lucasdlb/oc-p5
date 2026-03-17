"""OC-P5 - Employee Attrition Prediction API.

A FastAPI-based microservice that predicts whether employees will leave
the company using a pre-trained machine learning model.

Modules:
    - main: FastAPI application and endpoints
    - predictor: ML prediction logic
    - model_loader: Pre-trained model loading
    - schema: Pydantic validation models
    - config: Application settings
    - config_logging: Logging configuration
"""

from app.config import settings
from app.config_logging import setup_logging

__all__ = ["settings", "setup_logging"]
