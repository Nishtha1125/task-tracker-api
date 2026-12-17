from pydantic import BaseModel
from typing import Literal

class taskCreate(BaseModel):
    title: str
    description: str
    status: Literal["pending", "in_progress", "completed"]

class task(BaseModel):
    task_id: int
    title: str
    description: str
    status: Literal["pending", "in_progress", "completed"]

class taskStatus(BaseModel):
    status: Literal["pending", "in_progress", "completed"]