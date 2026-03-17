from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app  # adjust if needed

VALID_PAYLOAD = {
    "satisfaction_employee_environnement": 2,
    "note_evaluation_precedente": 3,
    "niveau_hierarchique_poste": "2",
    "satisfaction_employee_nature_travail": 4,
    "satisfaction_employee_equipe": 1,
    "satisfaction_employee_equilibre_pro_perso": 3,
    "note_evaluation_actuelle": 3,
    "heure_supplementaires": 1,
    "augementation_salaire_precedente": 15,
    "age": 34,
    "genre": "F",
    "revenu_mensuel": 5993,
    "statut_marital": "Marié(e)",
    "departement": "Commercial",
    "poste": "Manager",
    "nombre_experiences_precedentes": 4,
    "annee_experience_totale": 10,
    "annees_dans_l_entreprise": 6,
    "annees_dans_le_poste_actuel": 4,
    "a_quitte_l_entreprise": 0,
    "nombre_participation_pee": 1,
    "nb_formations_suivies": 3,
    "distance_domicile_travail": 8,
    "niveau_education": 3,
    "domaine_etude": "Marketing",
    "frequence_deplacement": "Occasionnel",
    "annees_depuis_la_derniere_promotion": 2,
    "annes_sous_responsable_actuel": 5,
}

def test_root():
    client = TestClient(app)
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "API is running 🚀"}


def test_predict():
    client = TestClient(app)

    fake_response = {
        "probability": 0.8,
        "prediction": 1,
        "warnings": [],
    }

    with patch("app.main.make_prediction", return_value=fake_response):
        response = client.post(
            "/predict",
            json=VALID_PAYLOAD,
        )

    assert response.status_code == 200
    assert response.json() == fake_response