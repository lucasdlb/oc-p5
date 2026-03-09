import os

import gradio as gr
import requests
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from ui.db import get_tables
from ui.src.db_connexion_utils import make_db_url

load_dotenv()

url = "https://lucas-dlb-oc-p5-ml-api.hf.space/predict"
headers = {
    "Authorization": f"Bearer {os.environ["HGF_API_TOKEN"]}",  # ton HF_TOKEN
    "Content-Type": "application/json",
}

engine = create_engine(make_db_url(), echo=True)
Tables = get_tables(engine)

def orm_to_dict(obj):
    return {c.name: getattr(obj, c.name) for c in obj.__table__.columns}

# id_employee = 1

ExtraitSirh = Tables.extrait_sirh
ExtraitSondage = Tables.extrait_sondage
ExtraitEval = Tables.extrait_eval

Prediction = Tables.predictions

def predict_employee(id_employee: int):
    with Session(engine) as session:

        employee_sirh = session.get(ExtraitSirh, id_employee)
        employee_sondage = session.get(ExtraitSondage, id_employee)
        employee_eval = session.get(ExtraitEval, id_employee)

        data_employee = {
            **orm_to_dict(employee_sirh),
            **orm_to_dict(employee_sondage),
            **orm_to_dict(employee_eval),
        }

        allowed_cols = Prediction.__table__.columns.keys()
        existing = session.get(Prediction, data_employee["id_employee"])

    response = requests.post(
        "https://lucas-dlb-oc-p5-ml-api.hf.space/predict",
        json=data_employee,
        headers=headers,
    )
    response_data = {k: v for k, v in response.json().items() if k in allowed_cols}
    response_data["id_employee"] = id_employee

    with Session(engine) as session:
        if existing:
            for k, v in response_data.items():
                setattr(existing, k, v)
        else:
            prediction = Prediction(**response_data)
            session.add(prediction)

        session.commit()

    # 4. Résultat UI
    label = (
        "🔴 Risque de départ"
        if response_data["prediction"] == 1
        else "🟢 Reste dans l'entreprise"
    )
    proba = round(response_data["probability"], 4)
    return label, proba

# --- UI Gradio ---
with gr.Blocks(title="OC-P5 — Prédiction RH") as demo:
    gr.Markdown("## 🏢 Prédiction de départ employé")

    with gr.Row():
        employee_input = gr.Number(label="Employee ID", value=1, precision=0)
        predict_btn = gr.Button("Prédire")

    with gr.Row():
        label_out = gr.Text(label="Résultat")
        proba_out = gr.Number(label="Score du modèle")

    predict_btn.click(
        fn=predict_employee, inputs=employee_input, outputs=[label_out, proba_out]
    )

if __name__ == "__main__":
    demo.launch()
