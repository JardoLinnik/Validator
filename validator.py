from datetime import date
from models import VacationPeriod,DeveloperSchedule

def validate_vacation(schedule: DeveloperSchedule, team_schedule: TeamSchedule) -> list[str]:
    errors = []

for period in periods:
    if period.start >=period.end :
        errors.append("Дата начала отпуска должна быть раньше даты окончания.")
    
return errors