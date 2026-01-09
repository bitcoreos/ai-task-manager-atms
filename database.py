from sqlalchemy import create_engine, Column, String, Float, DateTime, Integer, JSON, Enum as SQLEnum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .models import Priority, TaskStatus
import datetime

SQLALCHEMY_DATABASE_URL = "sqlite:///./atms.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class TaskORM(Base):
    __tablename__ = "tasks"

    id = Column(String, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    deadline = Column(DateTime, nullable=True)
    estimated_minutes = Column(Integer, default=30)
    priority = Column(SQLEnum(Priority), default=Priority.MEDIUM)
    ai_priority_score = Column(Float, default=0.0)
    status = Column(SQLEnum(TaskStatus), default=TaskStatus.BACKLOG)
    tags = Column(JSON, default=[])
    metadata_json = Column(JSON, default={})

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
