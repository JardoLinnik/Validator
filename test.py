import pytest
from datetime import date
from models import VacationPeriod, DeveloperSchedule, TeamSchedule
from validators import validate_vacation

def test_start_after_end():
    schedule = DeveloperSchedule(
        developer_name="Иван",
        periods=[VacationPeriod(start=date(2025, 8, 10), end=date(2025, 8, 5))]
    )
    team = TeamSchedule(developers=[schedule])

    errors = validate_vacation(schedule, team)
    assert "Дата начала отпуска должна быть раньше даты окончания." in errors

def test_overlap_with_other():
    schedule = DeveloperSchedule(
        developer_name="Иван",
        periods=[VacationPeriod(start=date(2025, 8, 1), end=date(2025, 8, 10))]
    )
    other = DeveloperSchedule(
        developer_name="Пётр",
        periods=[VacationPeriod(start=date(2025, 8, 5), end=date(2025, 8, 15))]
    )
    team = TeamSchedule(developers=[schedule, other])

    errors = validate_vacation(schedule, team)
    assert any("Пётр" in e for e in errors)

def test_too_short_period():
    schedule = DeveloperSchedule(
        developer_name="Иван",
        periods=[VacationPeriod(start=date(2025, 8, 1), end=date(2025, 8, 2))]
    )
    team = TeamSchedule(developers=[schedule])

    errors = validate_vacation(schedule, team)
    assert "В каждом периоде должно быть не менее 2 выходных и 1 рабочего дня." in errors

def test_total_more_than_28():
    schedule = DeveloperSchedule(
        developer_name="Иван",
        periods=[
            VacationPeriod(start=date(2025, 1, 1), end=date(2025, 1, 20)),
            VacationPeriod(start=date(2025, 2, 1), end=date(2025, 2, 15)),
        ]
    )
    team = TeamSchedule(developers=[schedule])

    errors = validate_vacation(schedule, team)
    assert "Суммарная продолжительность отпуска не должна превышать 28 дней." in errors

def test_own_periods_overlap():
    schedule = DeveloperSchedule(
        developer_name="Иван",
        periods=[
            VacationPeriod(start=date(2025, 8, 1), end=date(2025, 8, 10)),
            VacationPeriod(start=date(2025, 8, 5), end=date(2025, 8, 15)),
        ]
    )
    team = TeamSchedule(developers=[schedule])

    errors = validate_vacation(schedule, team)
    assert "Периоды отпуска одного разработчика пересекаются." in errors

def test_no_14_day_period():
    schedule = DeveloperSchedule(
        developer_name="Иван",
        periods=[VacationPeriod(start=date(2025, 8, 1), end=date(2025, 8, 10))]
    )
    team = TeamSchedule(developers=[schedule])

    errors = validate_vacation(schedule, team)
    assert "Должен быть хотя бы один период отпуска продолжительностью 14 дней." in errors