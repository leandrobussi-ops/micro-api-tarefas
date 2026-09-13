from typing import Optional
from sqlalchemy.orm import Session
from app.models.task_model import Task
from app.schemas.task_schema import TaskCreate, TaskUpdate
from app.repository.task_repository import TaskRepository
from app.services.priority_advisor import PriorityAdvisor

class TaskService:
    @staticmethod
    def create_task(db: Session, task_data: TaskCreate) -> Task:
        data = task_data.model_dump()
        if not data.get("priority") or data["priority"] == "Baixa":
            data["priority"] = PriorityAdvisor.advise(data["title"], data.get("description") or "")
        return TaskRepository.create(db, Task(**data))
    @staticmethod
    def get_task(db: Session, task_id: int) -> Optional[Task]: return TaskRepository.get_by_id(db, task_id)
    @staticmethod
    def get_tasks(db: Session, completed: Optional[bool] = None) -> list[Task]: return TaskRepository.get_all(db, completed)
    @staticmethod
    def update_task(db: Session, task_id: int, task_data: TaskUpdate) -> Optional[Task]:
        task = TaskRepository.get_by_id(db, task_id)
        return TaskRepository.update(db, task, task_data.model_dump(exclude_unset=True)) if task else None
    @staticmethod
    def patch_task_completion(db: Session, task_id: int, completed: bool) -> Optional[Task]:
        task = TaskRepository.get_by_id(db, task_id)
        return TaskRepository.update(db, task, {"completed": completed}) if task else None
    @staticmethod
    def delete_task(db: Session, task_id: int) -> bool:
        task = TaskRepository.get_by_id(db, task_id)
        return TaskRepository.delete(db, task) if task else False
