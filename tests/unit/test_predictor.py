from unittest.mock import MagicMock

import pandas as pd
import pytest

from app.predictor import make_prediction


def _mock_model(decision_value: float) -> MagicMock:
    model = MagicMock()
    model.decision_function.return_value = [decision_value]
    return model


class TestMakePredictionReturnShape:

    def test_returns_dict(self):
        result = make_prediction(_mock_model(0.5), 0.0, {"heure_supplementaires": 1})
        assert isinstance(result, dict)

    def test_returns_probability_key(self):
        result = make_prediction(_mock_model(0.5), 0.0, {"heure_supplementaires": 1})
        assert "probability" in result

    def test_returns_prediction_key(self):
        result = make_prediction(_mock_model(0.5), 0.0, {"heure_supplementaires": 1})
        assert "prediction" in result

    def test_probability_is_float(self):
        result = make_prediction(_mock_model(0.5), 0.0, {"heure_supplementaires": 1})
        assert isinstance(result["probability"], float)

    def test_prediction_is_int(self):
        result = make_prediction(_mock_model(0.5), 0.0, {"heure_supplementaires": 1})
        assert isinstance(result["prediction"], int)


class TestMakePredictionThreshold:

    def test_prediction_1_when_above_threshold(self):
        result = make_prediction(_mock_model(0.8), 0.5, {"heure_supplementaires": 5})
        assert result["prediction"] == 1

    def test_prediction_0_when_below_threshold(self):
        result = make_prediction(_mock_model(0.2), 0.5, {"heure_supplementaires": 0})
        assert result["prediction"] == 0

    def test_prediction_1_when_equal_to_threshold(self):
        """Boundary: exactly at threshold → positive (>=)."""
        result = make_prediction(_mock_model(0.5), 0.5, {"heure_supplementaires": 2})
        assert result["prediction"] == 1

    def test_probability_matches_model_output(self):
        result = make_prediction(
            _mock_model(0.123456), 0.0, {"heure_supplementaires": 1}
        )
        assert result["probability"] == pytest.approx(0.123456)


class TestMakePredictionModelCall:

    def test_decision_function_called_once(self):
        model = _mock_model(0.5)
        make_prediction(model, 0.0, {"heure_supplementaires": 1})
        model.decision_function.assert_called_once()

    def test_decision_function_called_with_dataframe(self):
        model = _mock_model(0.5)
        make_prediction(model, 0.0, {"heure_supplementaires": 1})
        call_args = model.decision_function.call_args
        df_arg = call_args.kwargs.get("X")
        if df_arg is None:
            df_arg = call_args.args[0]
        assert isinstance(df_arg, pd.DataFrame)

    def test_input_data_passed_correctly(self):
        model = _mock_model(0.5)
        make_prediction(model, 0.0, {"heure_supplementaires": 7})
        call_args = model.decision_function.call_args
        df_arg = call_args.kwargs.get("X")
        if df_arg is None:
            df_arg = call_args.args[0]
        assert df_arg.iloc[0]["heure_supplementaires"] == 7


class TestMakePredictionEdgeCases:

    def test_zero_overtime(self):
        result = make_prediction(_mock_model(-0.1), 0.0, {"heure_supplementaires": 0})
        assert result["prediction"] == 0

    def test_very_high_overtime(self):
        result = make_prediction(_mock_model(5.0), 0.0, {"heure_supplementaires": 999})
        assert result["prediction"] == 1

    def test_negative_decision_value(self):
        result = make_prediction(_mock_model(-999.0), 0.0, {"heure_supplementaires": 1})
        assert result["prediction"] == 0

    def test_very_high_threshold(self):
        result = make_prediction(
            _mock_model(0.99), 1000.0, {"heure_supplementaires": 1}
        )
        assert result["prediction"] == 0

    def test_very_low_threshold(self):
        result = make_prediction(
            _mock_model(-999.0), -1000.0, {"heure_supplementaires": 1}
        )
        assert result["prediction"] == 1
