from sqlalchemy import Column, String, Enum
from sqlalchemy.ext.declarative import declarative_base
import enum

Base = declarative_base()

class TaskStatus(str, enum.Enum):
    created = "created"
    in_progress = "in_progress"
    completed = "completed"

class Task(Base):
    __tablename__ = "tasks"

    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    status = Column(Enum(TaskStatus), default=TaskStatus.created)