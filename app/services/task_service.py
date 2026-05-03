from app.repository import task_repository

def list_tasks():
    return task_repository.get_all()

def get_task(task_id):
    return task_repository.get_by_id(task_id)

def create_task(task):
    return task_repository.create(task.dict())

def update_task(task_id, task):
    return task_repository.update(task_id, task.dict())

def delete_task(task_id):
    return task_repository.delete(task_id)
