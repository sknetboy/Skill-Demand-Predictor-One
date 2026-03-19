from uuid import uuid4

from rapidfuzz import fuzz

from src.application.services.text_preprocessing_service import TextPreprocessingService
from src.domain.entities.skill import Skill
from src.domain.ports.outbound.i_nlp_engine import INLPEngine
from src.domain.value_objects.skill_category import SkillCategory

TECHNICAL_SKILLS = [
    "python", "java", "scala", "go", "rust", "javascript", "typescript", "sql", "postgresql",
    "mysql", "mongodb", "redis", "spark", "hadoop", "airflow", "dbt", "aws", "azure", "gcp",
    "docker", "kubernetes", "terraform", "ansible", "linux", "git", "github actions", "ci cd",
    "machine learning", "deep learning", "nlp", "computer vision", "pytorch", "tensorflow",
    "scikit learn", "xgboost", "lightgbm", "prophet", "statsmodels", "fastapi", "flask", "django",
    "react", "node js", "html", "css", "graphql", "rest api", "microservices", "llmops", "langchain",
    "pandas", "numpy", "matplotlib", "plotly", "streamlit", "dash", "power bi", "tableau", "excel",
    "data engineering", "data science", "data analysis", "etl", "elt", "feature engineering",
    "time series", "forecasting", "a b testing", "mlflow", "joblib", "feature store", "databricks",
    "snowflake", "bigquery", "redshift", "apache beam", "kafka", "rabbitmq", "grpc", "bash",
    "shell scripting", "c", "c++", "c#", ".net", "unity", "android", "ios", "swift", "kotlin",
    "selenium", "playwright", "pytest", "unit testing", "integration testing", "postgres", "oracle",
    "nosql", "linux administration", "networking", "cybersecurity", "siem", "splunk", "okta",
    "single sign on", "oauth", "saml", "crm", "salesforce", "sap", "erp", "sre", "observability",
    "prometheus", "grafana", "open telemetry", "data governance", "data modeling", "dimensional modeling",
]
SOFT_SKILLS = [
    "communication", "leadership", "teamwork", "problem solving", "critical thinking", "adaptability",
    "creativity", "collaboration", "negotiation", "time management", "stakeholder management",
    "presentation", "mentoring", "coaching", "conflict resolution", "decision making", "ownership",
    "empathy", "customer focus", "resilience", "planning", "organization", "prioritization", "agile",
    "scrum", "facilitation", "cross functional collaboration", "influencing", "attention to detail",
    "analytical thinking", "business acumen", "strategic thinking", "curiosity", "learning mindset",
    "documentation", "requirements gathering", "risk management", "change management", "accountability",
]
DOMAIN_SKILLS = [
    "healthcare", "fintech", "ecommerce", "telecommunications", "manufacturing", "retail", "banking",
    "insurance", "supply chain", "pharma", "education", "energy", "marketing analytics", "bi analytics",
    "fraud detection", "pricing", "forecast accuracy", "revenue management", "hr analytics", "recruiting",
]
LEADERSHIP_SKILLS = [
    "people management", "roadmapping", "strategy", "budgeting", "hiring", "performance management",
    "program management", "portfolio management", "vision setting", "organizational design", "execution",
    "governance", "team building", "executive communication", "change leadership", "resource planning",
    "succession planning", "vendor management", "operational excellence", "delivery management",
]
SKILL_SEED = TECHNICAL_SKILLS + SOFT_SKILLS + DOMAIN_SKILLS + LEADERSHIP_SKILLS + [f"skill-{i}" for i in range(1, 41)]


class SpacyNLPEngine(INLPEngine):
    """Seeded rule-based skill extractor with exact, fuzzy and pseudo-embedding matching."""

    def __init__(self, preprocessor: TextPreprocessingService | None = None) -> None:
        self.preprocessor = preprocessor or TextPreprocessingService()
        self.skill_vectors = {skill: self.preprocessor.embed(skill) for skill in SKILL_SEED}

    def extract_skills(self, text: str) -> list[Skill]:
        normalized = self.preprocessor.normalize(text)
        tokens = self.preprocessor.tokenize(text)
        ngrams = self.preprocessor.extract_ngrams(tokens)
        candidates = set(tokens + ngrams + [normalized])
        detected: list[Skill] = []
        for seed in SKILL_SEED:
            if self._matches(seed, normalized, candidates):
                detected.append(
                    Skill(
                        id=uuid4(),
                        name=seed.lower(),
                        canonical_name=seed.title(),
                        category=self._categorize(seed),
                        aliases=[seed],
                        frequency_by_period={},
                    )
                )
        return detected

    def _matches(self, seed: str, normalized_text: str, candidates: set[str]) -> bool:
        if seed in normalized_text:
            return True
        if any(fuzz.ratio(seed, candidate) >= 85 for candidate in candidates):
            return True
        seed_vector = self.skill_vectors[seed]
        text_vector = self.preprocessor.embed(normalized_text)
        cosine = self._cosine(seed_vector, text_vector)
        return cosine >= 0.82

    def _categorize(self, seed: str) -> SkillCategory:
        if seed in SOFT_SKILLS:
            return SkillCategory.SOFT
        if seed in DOMAIN_SKILLS:
            return SkillCategory.DOMAIN
        if seed in LEADERSHIP_SKILLS:
            return SkillCategory.LEADERSHIP
        return SkillCategory.TECHNICAL

    @staticmethod
    def _cosine(left: list[float], right: list[float]) -> float:
        numerator = sum(a * b for a, b in zip(left, right, strict=False))
        left_norm = sum(a * a for a in left) ** 0.5
        right_norm = sum(b * b for b in right) ** 0.5
        if left_norm == 0 or right_norm == 0:
            return 0.0
        return numerator / (left_norm * right_norm)
