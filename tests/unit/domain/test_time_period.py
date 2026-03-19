import pytest

from src.domain.value_objects.time_period import TimePeriod


def test_time_period_accepts_quarter() -> None:
    period = TimePeriod("2024-Q3")
    assert period.year == 2024
    assert period.quarter == 3


def test_time_period_rejects_invalid_values() -> None:
    with pytest.raises(ValueError):
        TimePeriod("Q3-2024")
