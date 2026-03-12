"""
Integration tests — call the real deployed API on HuggingFace.
Run AFTER deployment only: pytest tests/integration/ -v
"""

import time

import pytest
import requests

from tests.config import settings

BASE_URL = settings.api_url
HEADERS = {
    "Authorization": f"Bearer {settings.hgf_api_token}",
    "Content-Type": "application/json",
}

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


@pytest.fixture(scope="session", autouse=True)
def wake_up_space():
    requests.get(f"{BASE_URL}/", headers=HEADERS)
    time.sleep(5)


class TestRootDeployed:

    def test_status_200(self):
        assert requests.get(f"{BASE_URL}/", headers=HEADERS).status_code == 200

    def test_message_present(self):
        assert "message" in requests.get(f"{BASE_URL}/", headers=HEADERS).json()


class TestPredictDeployed:
    """Only tests API contract — schema validation is covered in test_schema.py."""

    def test_valid_payload_returns_200(self):
        assert (
            requests.post(
                f"{BASE_URL}/predict", json=VALID_PAYLOAD, headers=HEADERS
            ).status_code
            == 200
        )

    def test_returns_prediction_and_probability(self):
        body = requests.post(
            f"{BASE_URL}/predict", json=VALID_PAYLOAD, headers=HEADERS
        ).json()
        assert set(body.keys()) == {"prediction", "probability"}

    def test_prediction_is_binary(self):
        assert requests.post(
            f"{BASE_URL}/predict", json=VALID_PAYLOAD, headers=HEADERS
        ).json()["prediction"] in (0, 1)

    def test_probability_is_float_between_0_and_1(self):
        prob = requests.post(
            f"{BASE_URL}/predict", json=VALID_PAYLOAD, headers=HEADERS
        ).json()["probability"]
        assert isinstance(prob, float)
        assert 0.0 <= prob <= 1.0

    def test_empty_payload_returns_422(self):
        assert (
            requests.post(f"{BASE_URL}/predict", json={}, headers=HEADERS).status_code
            == 422
        )

    def test_wrong_type_returns_422(self):
        assert (
            requests.post(
                f"{BASE_URL}/predict",
                json={**VALID_PAYLOAD, "heure_supplementaires": "bad"},
                headers=HEADERS,
            ).status_code
            == 422
        )
