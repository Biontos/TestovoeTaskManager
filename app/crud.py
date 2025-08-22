from uuid import uuid4
from sqlalchemy.orm import Session
from app import models, schemas, database

def create_task(task: schemas.TaskCreate):
    db = database.SessionLocal()
    new_task = models.Task(
        id=str(uuid4()),
        title=task.title,
        description=task.description,
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

def get_task(task_id: str):
    db = database.SessionLocal()
    return db.query(models.Task).filter(models.Task.id == task_id).first()

def get_tasks():
    db = database.SessionLocal()
    return db.query(models.Task).all()

def update_task(task_id: str, task: schemas.TaskUpdate):
    db = database.SessionLocal()
    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not db_task:
        return None
    db_task.title = task.title
    db_task.description = task.description
    db_task.status = task.status
    db.commit()
    db.refresh(db_task)
    return db_task

def delete_task(task_id: str):
    db = database.SessionLocal()
    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not db_task:
        return False
    db.delete(db_task)
    db.commit()
    return True