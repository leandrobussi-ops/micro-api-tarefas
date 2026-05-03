from fastapi import APIRouter, HTTPException
from app.models.task import Task
from app.services import task_service

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.get("/")
def list_tasks():
    return task_service.list_tasks()

@router.get("/{task_id}")
def get_task(task_id: int):
    task = task_service.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return task

@router.post("/")
def create_task(task: Task):
    return task_service.create_task(task)

@router.put("/{task_id}")
def update_task(task_id: int, task: Task):
    updated = task_service.update_task(task_id, task)
    if not updated:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return updated

@router.delete("/{task_id}")
def delete_task(task_id: int):
    if not task_service.delete_task(task_id):
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return {"message": "Tarefa removida com sucesso"}
``
