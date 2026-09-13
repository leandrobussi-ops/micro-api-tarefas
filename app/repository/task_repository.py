from typing import Optional
from sqlalchemy.orm import Session
from app.models.task_model import Task

class TaskRepository:
    @staticmethod
    def create(db: Session, task: Task) -> Task:
        db.add(task); db.commit(); db.refresh(task); return task
    @staticmethod
    def get_by_id(db: Session, task_id: int) -> Optional[Task]:
        return db.query(Task).filter(Task.id == task_id).first()
    @staticmethod
    def get_all(db: Session, completed: Optional[bool] = None) -> list[Task]:
        query = db.query(Task)
        if completed is not None: query = query.filter(Task.completed == completed)
        return query.order_by(Task.id).all()
    @staticmethod
    def update(db: Session, task: Task, values: dict) -> Task:
        for key, value in values.items(): setattr(task, key, value)
        db.commit(); db.refresh(task); return task
    @staticmethod
    def delete(db: Session, task: Task) -> bool:
        db.delete(task); db.commit(); return True
