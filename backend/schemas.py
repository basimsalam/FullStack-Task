from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, date

class EmployeeSkillCreate(BaseModel):
    skill_id: int
    proficiency_level: str
    acquired_date: Optional[date] = None

class EmployeeCreate(BaseModel):
    name: str
    email: str
    department: str
    skills: List[EmployeeSkillCreate] = []

class TrainingCreate(BaseModel):
    title: str
    description: str
    skill_id: int

class AssignTraining(BaseModel):
    employee_id: int
    training_id: int

class EmployeeTrainingResponse(BaseModel):
    training_id: int
    title: str
    assigned_date: datetime

class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: str
    department: Optional[str]

class EmployeeSkillBase(BaseModel):
    employee_id: int
    skill_id: int
    proficiency_level: str
    acquired_date: Optional[date]

class EmployeeSkillResponse(EmployeeSkillBase):
    id: int
    skill_name: Optional[str]  # name of the skill

    class Config:
        orm_mode = True

class SkillCreate(BaseModel):
    name: str
    description: str

class SkillResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]

    class Config:
        orm_mode = True
