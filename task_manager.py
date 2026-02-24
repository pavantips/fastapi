from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="My Task Manager")

# ---------- Schemas ----------

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = ""
    status: Optional[str] = "pending"

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

class Task(BaseModel):
    id: int
    title: str
    description: str
    status: str

# ---------- In-memory storage ----------

tasks: dict[int, Task] = {}
counter: int = 0

# ---------- Endpoints ----------

@app.get("/tasks", response_model=list[Task])
def list_tasks():
    """Return all tasks."""
    return list(tasks.values())


@app.post("/tasks", response_model=Task, status_code=201)
def add_task(data: TaskCreate):
    """Add a new task."""
    global counter
    counter += 1
    task = Task(
        id=counter,
        title=data.title,
        description=data.description or "",
        status=data.status or "pending",
    )
    tasks[counter] = task
    return task


@app.put("/tasks/{task_id}", response_model=Task)
def edit_task(task_id: int, data: TaskUpdate):
    """Edit an existing task by ID."""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

    existing = tasks[task_id]
    updated = existing.model_copy(update={
        k: v for k, v in data.model_dump().items() if v is not None
    })
    tasks[task_id] = updated
    return updated


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    """Delete a task by ID."""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

    del tasks[task_id]
    return {"message": f"Task {task_id} deleted successfully"}


@app.get("/health")
def health():
    return {"status": "ok"}
