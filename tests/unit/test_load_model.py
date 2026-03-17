
from unittest.mock import patch

from app.model_loader import load_model_bundle  # adjust import if needed


def test_load_model_bundle():
    mock_bundle = {
        "model": "fake_model",
        "threshold": 0.75,
        "train_id_employee": [1, 2, 3],
    }

    with patch("app.model_loader.joblib.load", return_value=mock_bundle) as mock_load:
        with patch("app.model_loader.settings") as mock_settings:
            mock_settings.model_path = "fake/path/model.joblib"

            model, threshold, train_ids = load_model_bundle()

            # Assertions
            mock_load.assert_called_once_with("fake/path/model.joblib")
            assert model == "fake_model"
            assert threshold == 0.75
            assert train_ids == [1, 2, 3]