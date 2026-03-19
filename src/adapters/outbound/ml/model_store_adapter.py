from uuid import UUID

from src.domain.ports.outbound.i_ml_model_store import IForecastModel, IMLModelStore


class ModelStoreAdapter(IMLModelStore):
    """Registry-based delegator that exposes a single configurable model store port."""

    def __init__(self, selected_model: str, registry: dict[str, IMLModelStore]) -> None:
        self.selected_model = selected_model
        self.registry = registry

    def train(self, skill_id: UUID, series: dict[str, int]) -> dict[str, float | str]:
        return self.registry[self.selected_model].train(skill_id, series)

    def load(self, skill_id: UUID) -> IForecastModel:
        return self.registry[self.selected_model].load(skill_id)

    def save_metadata(self, skill_id: UUID, metadata: dict[str, object]) -> None:
        self.registry[self.selected_model].save_metadata(skill_id, metadata)
