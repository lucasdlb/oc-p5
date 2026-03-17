---
title: OC-P5 ML API
sdk: docker
app_port: 8000
---

# OC-P5 – Employee Attrition Prediction System

A production-ready Machine Learning system for predicting employee attrition.  
This project combines:
* Trained ML model, 
* FastAPI backend (running on HF Space or locally), 
* PostgreSQL database, 
* Gradio user interface.

---

# 🚀 Overview

This application allows you to:

* Predict whether an employee is likely to leave the company
* Store and reuse employee data from CSV datasets
* Serve predictions via a REST API
* Interact through a simple UI

---

# 🧱 Project Structure

```
├── app/              # FastAPI backend
│   ├── main.py       # API entrypoint
│   ├── predictor.py  # Prediction logic
│   ├── model_loader.py
│   └── schema.py
│
├── ui/               # Gradio frontend
│   └── request.py
│
├── db/               # Database scripts
│   ├── create_prediction_table.py
│   ├── insert_dataset.py
│   └── src/          # DB utilities
│
├── data/             # Input CSV datasets
├── model/            # Trained model bundle
└── tests/            # Unit & integration tests
```

---

# ⚙️ Installation & Setup

## 1. Clone repository

```bash
git clone https://github.com/lucasdlb/oc-p5.git
cd oc-p5
```

---

## 2. Install dependencies

Using `uv` (recommended):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh # if uv not installed
uv sync
```

Or with pip:

```bash
pip install -r requirements.txt
```

---

## 3. Environment configuration

Create a `.env` file at project root:

```env
# db

DATA_DIR=<data_dir>
EVAL_FILENAME='extrait_eval.csv'
SIRH_FILENAME='extrait_sirh.csv'
SONDAGE_FILENAME='extrait_sondage.csv'

DB_HOST=localhost
DB_PORT=5432
DB_NAME=<your_db>
DB_USER=<postgres>
DB_PASSWORD=<your_password>

# When using hf api
API_URL=https://lucas-dlb-oc-p5-ml-api.hf.space
HGF_API_TOKEN=<your-hf-token>

# When running locally
API_URL=http://localhost:8000
MODEL_PATH=./model/model_bundle.joblib
```

## Access to Private Deployment

This project may be deployed as a private Hugging Face Space.

If access is required, please contact the maintainer to obtain a **read-only access token**: ***@gmail.com

---

# 🗄️ Database Setup

## Create predictions table

```bash
python -m db.create_prediction_table
```

## Insert dataset from CSV files

```bash
python -m db.insert_dataset
```

---

## 📁 CSV Requirements

Place your datasets inside:

```
data/
```

Expected files (example naming):

```
data/
├── sirh.csv
├── sondage.csv
├── evaluation.csv
```

⚠️ Ensure:

* Column names match model training features
* Encoding is UTF-8
* No missing required columns

---

# 🤖 Model Setup

The model must be located at (local setup):

```
./model/model_bundle.joblib or update in .env
```

---

## Model Bundle Structure

The `.joblib` file must contain:

```python
{
    "model": sklearn_pipeline,
    "threshold": float,
    "train_id_employee": list[int]
}
```

---

## 🧠 Model Description

The model is a **Scikit-learn Pipeline** composed of two steps:

```python
Pipeline(steps=[
    ("features", ...),  # preprocessing & feature engineering
    ("model", ...)      # classifier
])
```

### 🔹 Features step

Handles:

* Column filtering
* Encoding categorical variables
* Feature transformation

### 🔹 Model step

* Scaling numerical features
* Binary classifier: RidgeClassifier
* Outputs scores of attrition

---

## 🎯 Prediction Logic

* The model outputs an attrition risk scores `s`
* A threshold is applied:

```
prediction = 1 if s >= threshold else 0
```

## 📊 Model Performance v1.0.0

| Metric    | Value |
| --------- |-------|
| Accuracy  | 0.88  |
| Precision | 0.67  |
| Recall    | 0.53  |
| F1-score  | 0.59  |
| ROC-AUC   | 0.84  |

---


---

# 📡 API Usage

## Start API

**Start Api locally**

```bash
uvicorn main:app --reload --port 8000
```

Open Swagger/OpenAPI at http://127.0.0.1:8000/docs

---

## Endpoints

### 🔹 GET `/`

Health check

**Response**

```json
{
  "message": "API is running 🚀"
}
```

---

### 🔹 POST `/predict`

Predict employee attrition.

---

## Request Body

```json
{
  "satisfaction_employee_environnement": 4,
  "satisfaction_employee_nature_travail": 3,
  "satisfaction_employee_equipe": 4,
  "satisfaction_employee_equilibre_pro_perso": 2,
  "note_evaluation_precedente": 3,
  "note_evaluation_actuelle": 4,
  "niveau_hierarchique_poste": "3",
  "niveau_education": 4,
  "heure_supplementaires": 1,
  "a_quitte_l_entreprise": 0,
  "augementation_salaire_precedente": 15,
  "age": 35,
  "revenu_mensuel": 5000,
  "nombre_experiences_precedentes": 3,
  "annee_experience_totale": 10,
  "annees_dans_l_entreprise": 5,
  "annees_dans_le_poste_actuel": 3,
  "annes_depuis_la_derniere_promotion": 2,
  "annes_sous_responsable_actuel": 2,
  "nombre_participation_pee": 2,
  "nb_formations_suivies": 5,
  "distance_domicile_travail": 25,
  "genre": "M",
  "statut_marital": "Marié(e)",
  "departement": "Consulting",
  "poste": "Consultant",
  "domaine_etude": "Transformation Digitale",
  "frequence_deplacement": "Occasionnel"
}
```

---

## Response

```json
{
  "probability": 0.73,
  "prediction": 1,
  "warnings_msg": null
}
```

---

## ⚠️ Warnings

The API may return warnings if:

* Employee was part of training dataset

---

# 🖥️ UI (Gradio)

Start the interface:

```bash
python -m ui.request
```

If Api running locally, start api server and adapt API_URL var

Get to prediction interface:  http://127.0.0.1:7860

Run prediction on selected id

---

# 🧪 Testing

Run unit tests:

```bash
pytest test/unit -v 
```

Run integration tests (Ensure Api is up before):

Create a .env.test

```test env
# Testing Remote API
API_URL=https://lucas-dlb-oc-p5-ml-api.hf.space
HGF_API_TOKEN=<your-hf-token>

# Testing Local API
API_URL=http://localhost:8000
```

```bash
pytest tests/integration -v --no-cov
```

---


# 🔐 Environment Variables

| Variable      | Description       |
| ------------- | ----------------- |
| API_URL       | API base URL      |
| MODEL_PATH    | Path to model     |
| HGF_API_TOKEN | HuggingFace token |

---

# 🧩 Design Choices

* FastAPI for high-performance API
* Scikit-learn pipeline for reproducibility
* Separation of concerns (API / DB / UI)
* Pre-trained model bundle for deployment simplicity

---

# 🚀 Deployment Notes

* Ensure model file is available at runtime
* Set environment variables properly
* Database must be initialized before API usage

---

# 📄 License

MIT
