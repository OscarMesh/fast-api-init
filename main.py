from enum import  IntEnum
from typing import Optional, List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI()

class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3

class TodoBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=512, description="The name of the todo")
    description: str = Field(...,  description="The description of the todo")
    priority: Priority = Field(default=Priority.LOW, description="The priority of the todo")

class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    id: int = Field(..., description="Unique identifier for the todo")
   

class TodoUpdate(TodoBase):
    title: Optional[str] = Field(None, min_length=3, max_length=512, description="The name of the todo")
    description: Optional[str] = Field(None, description="The description of the todo")
    priority: Optional[Priority] = Field(None, description="The priority of the todo")

all_todos = [
    Todo(
        id=1,
        title="Buy groceries",
        description="Buy groceries",
        priority=Priority.LOW
    ),
    Todo(
        id=2,
        title="Buy groceries",
        description="Buy groceries",
        priority=Priority.MEDIUM
    ),
    Todo(
        id=3,
        title="Buy groceries",
        description="Buy groceries",
        priority=Priority.HIGH
    )
]





@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int):
    for todo in all_todos:
        if todo.id == todo_id:
            return todo
        raise HTTPException(status_code=404, detail="Todo not found")


@app.get("/todos", response_model=List[Todo])
def get_todos(first_n: int = None):
    if first_n:
        return all_todos[:first_n]
    return all_todos


@app.post("/todos", response_model=Todo)
def create_todo(todo: TodoCreate):
    new_todo_id = max(todo.id for todo in all_todos) + 1
    new_todo = Todo(
        id=new_todo_id,
        title=todo.title,
        description=todo.description,
        priority=todo.priority
    )    
    all_todos.append(new_todo)
    return new_todo

@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, updated_todo: TodoUpdate):
    for todo in all_todos:
        if todo.id == todo_id:
            if updated_todo.title is not None:
                todo.title = updated_todo.title
            if updated_todo.description is not None:
                todo.description = updated_todo.description
            if updated_todo.priority is not None:
                todo.priority = updated_todo.priority
            return todo
        raise HTTPException(status_code=404, detail="Todo not found")


@app.delete("/todos/{todo_id}", response_model=Todo)
def delete_todo(todo_id: int):
    for idx, todo in enumerate(all_todos):
        if todo.id == todo_id:
            all_todos.pop(idx)
            return todo
        raise HTTPException(status_code=404, detail="Todo not found")
