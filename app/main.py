from fastapi import FastAPI

from app.config_logging import setup_logging
from app.model_loader import load_model_bundle
from app.predictor import make_prediction
from app.schema import EmployeeRecord

setup_logging()

app = FastAPI(title="OC-P5 ML API")

model, threshold, train_id_employee = load_model_bundle()


@app.get("/")
def root():
    return {"message": "API is running 🚀"}


@app.post("/predict")
def predict(data: EmployeeRecord):
    result = make_prediction(
        model=model,
        threshold=threshold,
        input_data=data.model_dump(),
        train_id_employee=train_id_employee,
    )
    return result
