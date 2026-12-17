from fastapi import HTTPException
from models.task_model import task, taskCreate, taskStatus

tasks = []
task_id = 0


def get_tasks_all_controller(status=None):

    if status:
        return [t for t in tasks if t.status == status]

    return tasks

def create(new_task: taskCreate):
    global task_id

    task_id = task_id + 1

    new_task = task(
        task_id=task_id,
        **new_task.dict()
    )

    tasks.append(new_task)

    return new_task

def get_task_controller(taskid: int):

    for t in tasks:
        if t.task_id == taskid:
            return t

    raise HTTPException(status_code=404, detail="Task not found")


def update(taskid: int, updated_status: taskStatus):

    for t in tasks:
        if t.task_id == taskid:
            t.status = updated_status.status
            return t

    raise HTTPException(status_code=404, detail="Task not found")