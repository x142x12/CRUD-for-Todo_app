from fastapi import FastAPI, HTTPException, Depends, BackgroundTasks, Query
from schemas import TodoCreate, TodoOut
from db import get_db
from models import Todo

app = FastAPI()

# Background task
def log_todo_added(title: str):
    print(f"[Background Task] New todo added: {title}")

# Create todo
@app.post("/todos/", response_model=TodoOut)
def create_todo(todo: TodoCreate, background_tasks: BackgroundTasks, db=Depends(get_db)):
    new_todo = Todo(**todo.dict())
    db.append(new_todo)
    background_tasks.add_task(log_todo_added, new_todo.title)
    return new_todo

# Get all todos (optional filter)
@app.get("/todos/", response_model=list[TodoOut])
def list_todos(completed: bool | None = Query(None), db=Depends(get_db)):
    if completed is None:
        return db
    return [todo for todo in db if todo.completed == completed]

# Get single todo
@app.get("/todos/{todo_id}", response_model=TodoOut)
def get_todo(todo_id: int, db=Depends(get_db)):
    for todo in db:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

# Delete a todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db=Depends(get_db)):
    for todo in db:
        if todo.id == todo_id:
            db.remove(todo)
            return {"message": "Todo deleted"}
    raise HTTPException(status_code=404, detail="Todo not found")
