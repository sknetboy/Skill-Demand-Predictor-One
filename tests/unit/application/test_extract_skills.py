from src.adapters.outbound.nlp.spacy_nlp_engine import SpacyNLPEngine
from src.application.dtos.job_posting_dto import JobPostingDTO
from src.application.use_cases.extract_skills import ExtractSkills


def test_extract_skills_returns_detected_items() -> None:
    use_case = ExtractSkills(SpacyNLPEngine())
    result = use_case.execute(
        JobPostingDTO(
            title="ML Engineer",
            description="Strong Python, SQL and communication skills required.",
            industry="Technology",
            country="US",
            posted_at="2024-05-01",
        )
    )
    assert any(skill.name == "python" for skill in result)
