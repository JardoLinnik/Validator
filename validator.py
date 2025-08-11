from datetime import date
from models import VacationPeriod, DeveloperSchedule, TeamSchedule

def validate_vacation(schedule: DeveloperSchedule, team_schedule: TeamSchedule) -> list[str]:
    errors = []
    total_days = sum((p.end - p.start).days + 1 for p in shedule.periods)

    for period in periods:
        if period.start >=period.end :
            errors.append("Дата начала отпуска должна быть раньше даты окончания.")
    
    for other in team_schedule.developers:
        if other.developer_name != schedule.developer_name:
            for period in shedule.periods:
                for other_period in other_periods:
                    if period.start <= other_period.end and period.end >= other.period.start:
                        errors.append(f"Отпуск пересекается с {other.developer_name}.")
       
    for period in schedule.periods:
        days = (period.end - period.start).days + 1
        if days < 3:
            errors.append("В каждом периоде должно быть не менее 2 выходных и 1 рабочего дня.")
    
    if total_days>28:
        errors.append("Суммарная продолжительность отпуска не должна превышать 28 дней.")
    
    
    
return errors 