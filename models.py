from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime
from enum import Enum
import uuid

class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class TaskStatus(str, Enum):
    BACKLOG = "backlog"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    DEFERRED = "deferred"

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    deadline: Optional[datetime] = None
    estimated_minutes: int = 30
    priority: Priority = Priority.MEDIUM
    tags: List[str] = []
    metadata: Dict[str, str] = {}

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    deadline: Optional[datetime] = None
    estimated_minutes: Optional[int] = None
    priority: Optional[Priority] = None
    status: Optional[TaskStatus] = None
    tags: Optional[List[str]] = None
    metadata: Optional[Dict[str, str]] = None

class Task(TaskBase):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = Field(default_factory=datetime.now)
    ai_priority_score: float = 0.0
    status: TaskStatus = TaskStatus.BACKLOG

    class Config:
        from_attributes = True
