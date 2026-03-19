class DomainError(Exception):
    """Base exception for domain and application rule violations."""


class SkillNotFoundError(DomainError):
    """Raised when a requested skill does not exist."""


class PredictionNotFoundError(DomainError):
    """Raised when a prediction cannot be found."""


class InsufficientDataError(DomainError):
    """Raised when a model or report lacks enough historical data."""
