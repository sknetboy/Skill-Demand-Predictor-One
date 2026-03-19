class ModelEvaluationService:
    """Compare trained forecasting models and select the most accurate one."""

    def select_best(self, metrics: dict[str, dict[str, float]]) -> str:
        return min(metrics, key=lambda model_name: metrics[model_name].get("mape", float("inf")))
