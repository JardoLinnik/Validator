from datime import date
from dataclasses import dataclass


@dataclass
class VacationPeriod:
    start: date
    end: date
    
@dataclass
class DeveloperSchedule:
    developer_name: str
    periods: List[VacationPeriod]
    
@dataclass
class TeamSchedule:
    developers: List[DeveloperSchedule]  