from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.db import Base, engine
from app.models.task_model import Task  # noqa: F401
from app.routes import task_routes

app = FastAPI(title="Micro API de Tarefas", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
Base.metadata.create_all(bind=engine)
app.include_router(task_routes.router)

@app.get("/")
def root(): return {"status": "ok", "message": "API de Tarefas rodando!"}
