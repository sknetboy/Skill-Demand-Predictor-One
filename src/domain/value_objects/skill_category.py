from enum import Enum


class SkillCategory(str, Enum):
    """Canonical categories for detected labor skills."""

    TECHNICAL = "technical"
    SOFT = "soft"
    DOMAIN = "domain"
    LEADERSHIP = "leadership"
