from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class Task(BaseModel):
    id: int
    title: str
    completed: bool = False


tasks = []


@app.get("/")
def read_root():
    return {"message": "Welcome to To-Do List API!"}


@app.get("/tasks")
def get_tasks():
    return tasks


@app.post("/tasks")
def add_task(task: Task):
    tasks.append(task.dict())
    return {"message": "Task added successfully", "task": task}


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return {"message": f"Task {task_id} deleted"}
    return {"error": "Task not found"}
