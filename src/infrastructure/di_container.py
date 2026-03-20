from typing import Any
from sqlalchemy.orm import Session

from src.adapters.outbound.ml.model_store_adapter import ModelStoreAdapter
from src.adapters.outbound.ml.prophet_model_adapter import ProphetModelAdapter
from src.adapters.outbound.ml.sklearn_model_adapter import SklearnModelAdapter
from src.adapters.outbound.nlp.spacy_nlp_engine import SpacyNLPEngine
from src.adapters.outbound.persistence.postgres_job_posting_repository import PostgresJobPostingRepository
from src.adapters.outbound.persistence.postgres_prediction_repository import PostgresPredictionRepository
from src.adapters.outbound.persistence.postgres_skill_repository import PostgresSkillRepository
from src.adapters.outbound.persistence.postgres_lms_repository import PostgresLMSRepository
from src.adapters.outbound.persistence.redis_cache_adapter import RedisCacheAdapter
from src.application.services.model_evaluation_service import ModelEvaluationService
from src.application.use_cases.analyze_trends import AnalyzeTrends
from src.application.use_cases.detect_emerging_skills import DetectEmergingSkills
from src.application.use_cases.extract_skills import ExtractSkills
from src.application.use_cases.ingest_job_postings import IngestJobPostings
from src.application.use_cases.predict_skill_demand import PredictSkillDemand
from src.application.use_cases.train_prediction_model import TrainPredictionModel
from src.application.use_cases.recommend_reskilling import RecommendReskilling
from src.application.use_cases.prioritize_training import PrioritizeTraining
from src.infrastructure.config import Settings
from src.infrastructure.database import Base, SessionLocal, engine
from src.infrastructure.logging_config import configure_logging


def build_container(session: Any = None) -> dict[str, object]:
    """Build manual dependency container with swappable adapters."""
    configure_logging()
    # Base.metadata.create_all(bind=engine) # Comentado para usar Alembic
    settings = Settings()
    active_session = session or SessionLocal()
    model_registry = {
        "prophet": ProphetModelAdapter(),
        "sklearn": SklearnModelAdapter(),
    }
    model_store = ModelStoreAdapter(settings.model_backend, model_registry)
    skill_repo = PostgresSkillRepository(active_session)
    prediction_repo = PostgresPredictionRepository(active_session)
    lms_repo = PostgresLMSRepository(active_session)
    cache = RedisCacheAdapter(settings)
    
    return {
        "settings": settings,
        "session": active_session,
        "job_posting_repo": PostgresJobPostingRepository(active_session),
        "skill_repo": skill_repo,
        "prediction_repo": prediction_repo,
        "lms_repo": lms_repo,
        "cache": cache,
        "nlp_engine": SpacyNLPEngine(),
        "extract_skills": ExtractSkills(SpacyNLPEngine()),
        "ingest_job_postings": IngestJobPostings(PostgresJobPostingRepository(active_session)),
        "analyze_trends": AnalyzeTrends(skill_repo),
        "detect_emerging_skills": DetectEmergingSkills(skill_repo),
        "predict_skill_demand": PredictSkillDemand(skill_repo, prediction_repo, model_store),
        "train_prediction_model": TrainPredictionModel(skill_repo, model_registry, ModelEvaluationService()),
        "recommend_reskilling": RecommendReskilling(lms_repo, skill_repo),
        "prioritize_training": PrioritizeTraining(lms_repo, prediction_repo),
        "model_registry": model_registry,
    }
