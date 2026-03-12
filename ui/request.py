import logging

import gradio as gr
import requests
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from ui.db import get_tables
from ui.src.config import settings
from ui.src.config_logging import setup_logging
from ui.src.db_connexion_utils import make_db_url

setup_logging()
logger = logging.getLogger(__name__)


headers = {
    "Authorization": f"Bearer {settings.hgf_api_token}",  # ton HF_TOKEN
    "Content-Type": "application/json",
}

engine = create_engine(make_db_url(), echo=False)
Tables = get_tables(engine)

logger.info("DB connected, tables loaded")


def orm_to_dict(obj):
    return {c.name: getattr(obj, c.name) for c in obj.__table__.columns}


# id_employee = 1

ExtraitSirh = Tables.extrait_sirh
ExtraitSondage = Tables.extrait_sondage
ExtraitEval = Tables.extrait_eval

Prediction = Tables.predictions


def predict_employee(id_employee: int):
    logger.info("Prediction requested", extra={"id_employee": id_employee})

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

        # TODO: Moove in model pipeline to make it robust to modelisation changes
        data_employee["niveau_hierarchique_poste"] = str(
            data_employee["niveau_hierarchique_poste"]
        )

    logger.info("Sending data to API", extra={"data": data_employee})

    response = requests.post(
        settings.api_url + "/predict",
        json=data_employee,
        headers=headers,
    )

    if response.status_code != 200:
        logger.error(
            "API call failed",
            extra={
                "id_employee": id_employee,
                "status_code": response.status_code,
            },
        )
        return "Erreur API", None

    response_data = {k: v for k, v in response.json().items() if k in allowed_cols}
    response_data["id_employee"] = id_employee

    logger.info(
        "Prediction received",
        extra={
            "response": response.status_code,
            "response_data": response_data,
        },
    )

    with Session(engine) as session:
        if existing:
            for k, v in response_data.items():
                setattr(existing, k, v)
            logger.debug("Prediction updated in DB", extra={"id_employee": id_employee})
        else:
            prediction = Prediction(**response_data)
            session.add(prediction)
            logger.debug(
                "Prediction inserted in DB", extra={"id_employee": id_employee}
            )

        session.commit()

    # 4. Résultat UI
    label = (
        "🔴 Risque de départ"
        if response_data["prediction"] == 1
        else "🟢 Reste dans l'entreprise"
    )
    proba = round(response_data["probability"], 4)
    api_warnings = response_data["warnings_msg"]

    return label, proba, api_warnings



# --- UI Gradio ---
with gr.Blocks(title="OC-P5 — Prédiction RH") as demo:
    gr.Markdown("## 🏢 Prédiction de départ employé")

    with gr.Row():
        employee_input = gr.Number(label="Employee ID", value=1, precision=0)
        predict_btn = gr.Button("Prédire")

    with gr.Row():
        label_out = gr.Text(label="Résultat")
        proba_out = gr.Number(label="Score du modèle")
        warnings_msg = gr.Text(label="Warnings")

    predict_btn.click(
        fn=predict_employee,
        inputs=employee_input,
        outputs=[label_out, proba_out, warnings_msg],
    )

if __name__ == "__main__":
    logger.info("Starting Gradio app")
    demo.launch()
