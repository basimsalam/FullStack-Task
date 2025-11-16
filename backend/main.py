from fastapi import FastAPI, HTTPException, Depends, Body
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timedelta
from typing import List
from database import SessionLocal, engine, Base
import models, schemas

Base.metadata.create_all(bind=engine)
app = FastAPI()



app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Get all employees
@app.get("/employee", response_model=list[schemas.EmployeeResponse])
def get_employees(db: Session = Depends(get_db)):
    employees = db.query(models.Employee).all()
    return employees


# 1. Add Employee
@app.post("/employee", response_model=schemas.EmployeeResponse)
def create_employee(employee: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    # Check for existing employee
    existing = db.query(models.Employee).filter(models.Employee.email == employee.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")

    # Create employee
    db_employee = models.Employee(
        name=employee.name,
        email=employee.email,
        department=employee.department
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)

    # Add skills if any
    for skill in employee.skills:
        db_skill = models.EmployeeSkill(
            employee_id=db_employee.id,
            skill_id=skill.skill_id,
            proficiency_level=skill.proficiency_level,
            acquired_date=skill.acquired_date
        )
        db.add(db_skill)
    db.commit()

    return db_employee

# 2. Add Training
@app.post("/training")
def create_training(training: schemas.TrainingCreate, db: Session = Depends(get_db)):
    db_training = models.Training(**training.dict())
    db.add(db_training)
    db.commit()
    db.refresh(db_training)
    return db_training

# 3. Assign Training with 2-year rule
@app.post("/assign-training")
def assign_training(assign: schemas.AssignTraining, db: Session = Depends(get_db)):
    two_years_ago = datetime.utcnow() - timedelta(days=2*365)
    existing = db.query(models.EmployeeTraining).filter(
        models.EmployeeTraining.employee_id == assign.employee_id,
        models.EmployeeTraining.training_id == assign.training_id,
        models.EmployeeTraining.assigned_date >= two_years_ago
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Training already assigned within last 2 years")
    
    new_assignment = models.EmployeeTraining(**assign.dict())
    db.add(new_assignment)
    db.commit()
    db.refresh(new_assignment)
    return new_assignment

# 4. Get Employee Trainings
@app.get("/employee/{employee_id}/trainings", response_model=list[schemas.EmployeeTrainingResponse])
def get_employee_trainings(employee_id: int, db: Session = Depends(get_db)):
    trainings = db.query(models.EmployeeTraining, models.Training).join(
        models.Training, models.EmployeeTraining.training_id == models.Training.id
    ).filter(models.EmployeeTraining.employee_id == employee_id).all()

    result = [
        schemas.EmployeeTrainingResponse(
            training_id=t.Training.id,
            title=t.Training.title,
            assigned_date=t.EmployeeTraining.assigned_date
        )
        for t in trainings
    ]
    return result

@app.get("/employee/{employee_id}/skills", response_model=List[schemas.EmployeeSkillResponse])
def get_employee_skills(employee_id: int, db: Session = Depends(get_db)):
    # Join EmployeeSkill with Skill to get skill name
    skills = (
        db.query(models.EmployeeSkill, models.Skill.name.label("skill_name"))
        .join(models.Skill, models.EmployeeSkill.skill_id == models.Skill.id)
        .filter(models.EmployeeSkill.employee_id == employee_id)
        .all()
    )

    # Transform to dict to match Pydantic response
    result = []
    for emp_skill, skill_name in skills:
        result.append(
            schemas.EmployeeSkillResponse(
                id=emp_skill.id,
                employee_id=emp_skill.employee_id,
                skill_id=emp_skill.skill_id,
                proficiency_level=emp_skill.proficiency_level,
                acquired_date=emp_skill.acquired_date,
                skill_name=skill_name,  # <-- add skill_name
            )
        )
    return result

@app.post("/recommend-training")
def recommend_training(data: dict = Body(...), db: Session = Depends(get_db)):
    employee_id = data["employee_id"]
    two_years_ago = datetime.utcnow() - timedelta(days=2*365)
    
    # Trainings already taken in last 2 years
    recent_training_ids = [
        t.training_id
        for t in db.query(models.EmployeeTraining).filter(
            models.EmployeeTraining.employee_id == employee_id,
            models.EmployeeTraining.assigned_date >= two_years_ago
        ).all()
    ]
    
    # Recommend trainings not taken recently
    recommended = db.query(models.Training).filter(~models.Training.id.in_(recent_training_ids)).all()
    
    if not recommended:
        raise HTTPException(status_code=404, detail="No recommended trainings available")
    
    # Return in JSON-friendly format
    return [
        {
            "training_id": t.id,
            "title": t.title,
            "description": t.description
        } for t in recommended
    ]

    
@app.post("/skills/", response_model=schemas.SkillResponse)
def add_skill(skill: schemas.SkillCreate, db: Session = Depends(get_db)):
    # Check if skill already exists
    existing = db.query(models.Skill).filter(models.Skill.name == skill.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Skill already exists")

    # Create and save the new skill
    db_skill = models.Skill(name=skill.name, description=skill.description)
    db.add(db_skill)
    db.commit()
    db.refresh(db_skill)
    return db_skill
