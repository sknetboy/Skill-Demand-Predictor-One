from uuid import uuid4

from src.adapters.outbound.ml.sklearn_model_adapter import SklearnModelAdapter
from src.application.services.model_evaluation_service import ModelEvaluationService


def test_model_training_and_selection_roundtrip(tmp_path) -> None:
    adapter = SklearnModelAdapter(model_dir=str(tmp_path))
    skill_id = uuid4()
    metrics = adapter.train(skill_id, {"2024-Q1": 10, "2024-Q2": 12, "2024-Q3": 15, "2024-Q4": 18, "2025-Q1": 21})
    model = adapter.load(skill_id)
    forecast = model.predict(2)
    winner = ModelEvaluationService().select_best({"sklearn": metrics, "prophet": {"mape": metrics["mape"] + 1}})

    assert metrics["model_name"].startswith("sklearn")
    assert len(forecast) == 2
    assert winner == "sklearn"
