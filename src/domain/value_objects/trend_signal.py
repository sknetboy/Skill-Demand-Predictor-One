from enum import Enum


class TrendSignal(str, Enum):
    """Trend labels produced from historical demand behavior."""

    EMERGING = "emerging"
    STABLE = "stable"
    DECLINING = "declining"
