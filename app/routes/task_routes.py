from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.schemas.task_schema import TaskCreate, TaskUpdate, Task as TaskSchema
from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["tasks"])
@router.post("/", response_model=TaskSchema)
def create_task(task: TaskCreate, db: Session = Depends(get_db)): return TaskService.create_task(db, task)
@router.get("/", response_model=List[TaskSchema])
def get_tasks(completed: Optional[bool] = Query(None, description="Filtrar por status de conclusão"), db: Session = Depends(get_db)): return TaskService.get_tasks(db, completed)
@router.get("/{task_id}", response_model=TaskSchema)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = TaskService.get_task(db, task_id)
    if not task: raise HTTPException(404, "Tarefa não encontrada")
    return task
@router.put("/{task_id}", response_model=TaskSchema)
def update_task(task_id: int, task: TaskUpdate, db: Session = Depends(get_db)):
    updated = TaskService.update_task(db, task_id, task)
    if not updated: raise HTTPException(404, "Tarefa não encontrada")
    return updated
@router.patch("/{task_id}/complete", response_model=TaskSchema)
def patch_task_complete(task_id: int, completed: bool = True, db: Session = Depends(get_db)):
    updated = TaskService.patch_task_completion(db, task_id, completed)
    if not updated: raise HTTPException(404, "Tarefa não encontrada")
    return updated
@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    if not TaskService.delete_task(db, task_id): raise HTTPException(404, "Tarefa não encontrada")
    return {"msg": "Tarefa deletada"}
@router.get("/test/status")
def test_tasks_status(): return {"msg": "rota de tarefas funcionando"}
