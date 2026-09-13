from typing import Optional
from pydantic import BaseModel, Field
class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    description: Optional[str] = None
    completed: bool = False
    priority: Optional[str] = "Baixa"
class TaskCreate(TaskBase): pass
class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=120)
    description: Optional[str] = None
    completed: Optional[bool] = None
    priority: Optional[str] = None
class Task(TaskBase):
    id: int
    model_config = {"from_attributes": True}
