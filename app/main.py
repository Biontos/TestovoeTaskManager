from fastapi import FastAPI, HTTPException
from uuid import uuid4
from app import models, schemas, crud, database

app = FastAPI(title="Task Manager API")

models.Base.metadata.create_all(bind=database.engine)


@app.post("/tasks/", response_model=schemas.Task)
def create_task(task: schemas.TaskCreate):
    return crud.create_task(task)


@app.get("/tasks/{task_id}", response_model=schemas.Task)
def get_task(task_id: str):
    db_task = crud.get_task(task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task


@app.get("/tasks/", response_model=list[schemas.Task])
def get_tasks():
    return crud.get_tasks()


@app.put("/tasks/{task_id}", response_model=schemas.Task)
def update_task(task_id: str, task: schemas.TaskUpdate):
    db_task = crud.update_task(task_id, task)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task


@app.delete("/tasks/{task_id}")
def delete_task(task_id: str):
    success = crud.delete_task(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"ok": True}