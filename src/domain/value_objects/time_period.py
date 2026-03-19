from dataclasses import dataclass
import re


@dataclass(frozen=True, slots=True)
class TimePeriod:
    """Validated quarter or year identifier used across the domain."""

    value: str

    def __post_init__(self) -> None:
        if not re.fullmatch(r"\d{4}(-Q[1-4])?", self.value):
            raise ValueError("TimePeriod must use YYYY or YYYY-QN format")

    @property
    def year(self) -> int:
        return int(self.value[:4])

    @property
    def quarter(self) -> int | None:
        return int(self.value[-1]) if "-Q" in self.value else None
