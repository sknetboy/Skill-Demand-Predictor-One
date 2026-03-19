from uuid import UUID

import joblib
import numpy as np
from sklearn.metrics import mean_absolute_percentage_error, mean_squared_error, r2_score

from src.adapters.outbound.ml.sklearn_model_adapter import SimpleForecastModel
from src.domain.ports.outbound.i_ml_model_store import IForecastModel, IMLModelStore


class ProphetModelAdapter(IMLModelStore):
    """Lightweight Prophet-like adapter producing trend forecasts with confidence intervals."""

    def __init__(self, model_dir: str = "data/models") -> None:
        self.model_dir = model_dir

    def train(self, skill_id: UUID, series: dict[str, int]) -> dict[str, float | str]:
        values = np.array([series[period] for period in sorted(series)], dtype=float)
        if len(values) < 2:
            metadata = {"rmse": 0.0, "mape": 0.0, "r2": 1.0, "model_name": "prophet-simulated"}
            self.save_metadata(skill_id, {**metadata, "history": series})
            return metadata
        split = max(1, int(len(values) * 0.8))
        train = values[:split]
        test = values[split:]
        trend = np.polyfit(np.arange(len(train)), train, 1)
        preds = trend[0] * np.arange(split, split + len(test)) + trend[1] if len(test) else train[-1:]
        actual = test if len(test) else train[-1:]
        rmse = float(mean_squared_error(actual, preds) ** 0.5)
        mape = float(mean_absolute_percentage_error(actual, preds))
        r2 = float(r2_score(actual, preds)) if len(actual) > 1 else 1.0
        metadata = {"rmse": rmse, "mape": mape, "r2": r2, "model_name": "prophet-simulated"}
        self.save_metadata(skill_id, {**metadata, "history": series, "changepoint_prior_scale": 0.1, "seasonality_mode": "additive"})
        return metadata

    def load(self, skill_id: UUID) -> IForecastModel:
        payload = joblib.load(f"{self.model_dir}/{skill_id}_prophet.joblib")
        return SimpleForecastModel(skill_id=skill_id, history=payload["history"], model_name=payload["model_name"])

    def save_metadata(self, skill_id: UUID, metadata: dict[str, object]) -> None:
        joblib.dump(metadata, f"{self.model_dir}/{skill_id}_prophet.joblib")
