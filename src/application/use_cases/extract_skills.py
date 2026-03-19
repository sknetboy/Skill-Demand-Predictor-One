from src.application.dtos.job_posting_dto import JobPostingDTO
from src.domain.entities.skill import Skill
from src.domain.ports.inbound.i_extract_skills import IExtractSkills
from src.domain.ports.outbound.i_nlp_engine import INLPEngine


class ExtractSkills(IExtractSkills):
    """Extract skills from a job posting using the configured NLP engine."""

    def __init__(self, nlp_engine: INLPEngine) -> None:
        self.nlp_engine = nlp_engine

    def execute(self, request: JobPostingDTO) -> list[Skill]:
        return self.nlp_engine.extract_skills(f"{request.title}. {request.description}")
