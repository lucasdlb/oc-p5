from fastapi import FastAPI

from app.config_logging import setup_logging
from app.model_loader import load_model_bundle
from app.predictor import make_prediction
from app.shemas import PredictionInput

setup_logging()

app = FastAPI(title="OC-P5 ML API")

model, threshold = load_model_bundle()


@app.get("/")
def root():
    return {"message": "API is running 🚀"}


@app.post("/predict")
def predict(data: PredictionInput):
    result = make_prediction(
        model=model, threshold=threshold, input_data=data.model_dump()
    )
    return result
