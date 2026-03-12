"""
Integration tests — call the real deployed API on HuggingFace.
Run AFTER deployment only: pytest tests/integration/ -v
"""

import time

import pytest
import requests

from tests.config import settings

headers = {
    "Authorization": f"Bearer {settings.hgf_api_token}",  # ton HF_TOKEN
    "Content-Type": "application/json",
}


@pytest.fixture(scope="session", autouse=True)
def wake_up_space():
    """Wake HF Space before running tests."""
    requests.get(f"{settings.api_url}/", headers=headers)
    time.sleep(5)


class TestRootDeployed:

    def test_status_200(self):
        assert requests.get(f"{settings.api_url}/", headers=headers).status_code == 200

    def test_message_present(self):
        assert "message" in requests.get(f"{settings.api_url}/", headers=headers).json()


class TestPredictDeployed:

    def test_status_200(self):
        r = requests.post(
            f"{settings.api_url}/predict",
            json={"heure_supplementaires": 1},
            headers=headers,
        )
        assert r.status_code == 200

    def test_returns_prediction_and_probability(self):
        r = requests.post(
            f"{settings.api_url}/predict",
            json={"heure_supplementaires": 1},
            headers=headers,
        )
        assert set(r.json().keys()) == {"prediction", "probability"}

    def test_prediction_is_binary(self):
        r = requests.post(
            f"{settings.api_url}/predict",
            json={"heure_supplementaires": 1},
            headers=headers,
        )
        assert r.json()["prediction"] in (0, 1)

    def test_probability_is_float(self):
        r = requests.post(
            f"{settings.api_url}/predict",
            json={"heure_supplementaires": 1},
            headers=headers,
        )
        assert isinstance(r.json()["probability"], float)

    def test_missing_field_returns_422(self):
        assert (
            requests.post(
                f"{settings.api_url}/predict", json={}, headers=headers
            ).status_code
            == 422
        )

    def test_wrong_type_returns_422(self):
        r = requests.post(
            f"{settings.api_url}/predict",
            json={"heure_supplementaires": "bad"},
            headers=headers,
        )
        assert r.status_code == 422

    def test_zero_hours(self):
        assert (
            requests.post(
                f"{settings.api_url}/predict",
                json={"heure_supplementaires": 0},
                headers=headers,
            ).status_code
            == 200
        )

    def test_high_hours(self):
        assert (
            requests.post(
                f"{settings.api_url}/predict",
                json={"heure_supplementaires": 1},
                headers=headers,
            ).status_code
            == 200
        )
