import json
from pathlib import Path

from src.application.services.model_evaluation_service import ModelEvaluationService
from src.domain.ports.outbound.i_ml_model_store import IMLModelStore
from src.domain.ports.outbound.i_skill_repository import ISkillRepository


class TrainPredictionModel:
    """Train all configured model adapters and register the best model per skill."""

    def __init__(
        self,
        skill_repo: ISkillRepository,
        model_registry: dict[str, IMLModelStore],
        evaluator: ModelEvaluationService,
    ) -> None:
        self.skill_repo = skill_repo
        self.model_registry = model_registry
        self.evaluator = evaluator

    def execute(self) -> dict[str, dict[str, float | str]]:
        summary: dict[str, dict[str, float | str]] = {}
        for skill in self.skill_repo.list(limit=1000, offset=0):
            metrics: dict[str, dict[str, float]] = {}
            for model_name, adapter in self.model_registry.items():
                trained_metrics = adapter.train(skill.id, skill.frequency_by_period)
                metrics[model_name] = {
                    "rmse": float(trained_metrics["rmse"]),
                    "mape": float(trained_metrics["mape"]),
                    "r2": float(trained_metrics["r2"]),
                }
            best = self.evaluator.select_best(metrics)
            summary[str(skill.id)] = {"best_model": best, **metrics[best]}
        Path("data/models/training_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
        return summary


def main() -> None:
    from src.infrastructure.di_container import build_container

    container = build_container()
    trainer = container["train_prediction_model"]
    trainer.execute()


if __name__ == "__main__":
    main()
