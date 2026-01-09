from fastapi import FastAPI, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
import uuid

from . import models, database, orchestrator, signals
from .database import engine, get_db, TaskORM

# Create database tables
database.Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI-Driven Task Management System (ATMS)")

@app.post("/tasks/", response_model=models.Task)
async def create_task(task: models.TaskCreate, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    task_id = str(uuid.uuid4())
    db_task = TaskORM(
        id=task_id,
        title=task.title,
        description=task.description,
        deadline=task.deadline,
        estimated_minutes=task.estimated_minutes,
        priority=task.priority,
        tags=task.tags,
        metadata_json=task.metadata
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    # Convert to Pydantic for signal and AI processing
    pydantic_task = models.Task.from_orm(db_task)

    # Emit signal
    signals.signals.emit("on_task_created", pydantic_task)

    # Background AI analysis
    background_tasks.add_task(run_ai_analysis, task_id)

    return pydantic_task

@app.get("/tasks/", response_model=List[models.Task])
def read_tasks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    tasks = db.query(TaskORM).offset(skip).limit(limit).all()
    return tasks

@app.get("/tasks/{task_id}", response_model=models.Task)
def read_task(task_id: str, db: Session = Depends(get_db)):
    db_task = db.query(TaskORM).filter(TaskORM.id == task_id).first()
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task

@app.patch("/tasks/{task_id}", response_model=models.Task)
def update_task(task_id: str, task_update: models.TaskUpdate, db: Session = Depends(get_db)):
    db_task = db.query(TaskORM).filter(TaskORM.id == task_id).first()
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    update_data = task_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_task, key, value)

    db.commit()
    db.refresh(db_task)

    pydantic_task = models.Task.from_orm(db_task)
    if pydantic_task.status == models.TaskStatus.COMPLETED:
        signals.signals.emit("on_task_completed", pydantic_task)

    return pydantic_task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: str, db: Session = Depends(get_db)):
    db_task = db.query(TaskORM).filter(TaskORM.id == task_id).first()
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(db_task)
    db.commit()
    return {"detail": "Task deleted"}

async def run_ai_analysis(task_id: str):
    db = database.SessionLocal()
    try:
        db_task = db.query(TaskORM).filter(TaskORM.id == task_id).first()
        if db_task:
            pydantic_task = models.Task.from_orm(db_task)
            score = await orchestrator.orchestrator.analyze_task(pydantic_task)
            db_task.ai_priority_score = score
            db.commit()
            print(f"[AI] Task {task_id} analyzed. Score: {score:.2f}")
    finally:
        db.close()
