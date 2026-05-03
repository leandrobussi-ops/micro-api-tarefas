from fastapi import FastAPI
from app.routes.task_routes import router as task_router

app = FastAPI(title="Micro API de Tarefas")

app.include_router(task_router)

@app.get("/")
def root():
    return {"message": "API de Tarefas rodando!"}
