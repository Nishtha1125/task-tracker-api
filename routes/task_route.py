from fastapi import APIRouter
from typing import Optional, Literal

from models.task_model import taskCreate, taskStatus

from controller.task_controller import (
    get_tasks_all_controller,
    create,
    get_task_controller,
    update
)

router = APIRouter()


@router.post("/tasks")
def create_task(task: taskCreate):
    return create(task)

@router.get("/tasks")
def get_all_tasks(
    status: Optional[Literal["pending", "in_progress", "completed"]] = None
):
    return get_tasks_all_controller(status)


@router.get("/tasks/{task_id}")
def get_task(task_id: int):
    return get_task_controller(task_id)


@router.patch("/tasks/{task_id}/status")
def update_task_status(task_id: int, status: taskStatus):
    return update(task_id, status)