tasks_db = []

def get_all():
    return tasks_db

def get_by_id(task_id):
    for task in tasks_db:
        if task["id"] == task_id:
            return task
    return None

def create(task):
    tasks_db.append(task)
    return task

def update(task_id, updated_task):
    for i, task in enumerate(tasks_db):
        if task["id"] == task_id:
            tasks_db[i] = updated_task
            return updated_task
    return None

def delete(task_id):
    for task in tasks_db:
        if task["id"] == task_id:
            tasks_db.remove(task)
            return True
    return False
