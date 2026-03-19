from src.application.dtos.prediction_dto import PredictionDTO, PredictionRequestDTO
from src.domain.exceptions.domain_exceptions import InsufficientDataError
from src.domain.ports.inbound.i_predict_skill_demand import IPredictSkillDemand
from src.domain.ports.outbound.i_ml_model_store import IMLModelStore
from src.domain.ports.outbound.i_prediction_repository import IPredictionRepository
from src.domain.ports.outbound.i_skill_repository import ISkillRepository


class PredictSkillDemand(IPredictSkillDemand):
    """Load a trained model, generate forecasts and persist them."""

    def __init__(
        self,
        skill_repo: ISkillRepository,
        prediction_repo: IPredictionRepository,
        ml_model_store: IMLModelStore,
    ) -> None:
        self.skill_repo = skill_repo
        self.prediction_repo = prediction_repo
        self.ml_model_store = ml_model_store

    def execute(self, request: PredictionRequestDTO) -> list[PredictionDTO]:
        skill = self.skill_repo.get_by_id(request.skill_id)
        if len(skill.frequency_by_period) < 4:
            raise InsufficientDataError(f"Se necesitan al menos 4 períodos para {skill.name}")
        model = self.ml_model_store.load(skill.id)
        predictions = model.predict(horizon=request.horizon_periods)
        result = [PredictionDTO.from_model_output(skill.id, prediction) for prediction in predictions]
        self.prediction_repo.save_batch([item.to_entity() for item in result])
        return result
