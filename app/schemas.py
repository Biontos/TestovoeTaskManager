from pydantic import BaseModel
from enum import Enum

class TaskStatus(str, Enum):
    created = "created"
    in_progress = "in_progress"
    completed = "completed"

class TaskBase(BaseModel):
    title: str
    description: str | None = None

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    status: TaskStatus

class Task(TaskBase):
    id: str
    status: TaskStatus

    class Config:
        orm_mode = True