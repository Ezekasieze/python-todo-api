from pathlib import Path
import sqlite3
from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


DATABASE_PATH = Path(__file__).with_name("todos.db")
app = FastAPI(title="Simple Todo API", version="1.0.0")


class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(default="", max_length=500)


class TodoUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    completed: Optional[bool] = None


def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database() -> None:
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS todos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                completed INTEGER NOT NULL DEFAULT 0
            )
            """
        )


initialize_database()


@app.get("/")
def home():
    return {"message": "Welcome to the Simple Todo API", "docs": "/docs"}


@app.get("/todos")
def list_todos():
    with get_connection() as connection:
        rows = connection.execute("SELECT * FROM todos ORDER BY id").fetchall()
    return [dict(row) | {"completed": bool(row["completed"])} for row in rows]


@app.post("/todos", status_code=201)
def create_todo(todo: TodoCreate):
    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO todos (title, description) VALUES (?, ?)",
            (todo.title, todo.description),
        )
        row = connection.execute(
            "SELECT * FROM todos WHERE id = ?", (cursor.lastrowid,)
        ).fetchone()
    return dict(row) | {"completed": bool(row["completed"])}


@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM todos WHERE id = ?", (todo_id,)
        ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return dict(row) | {"completed": bool(row["completed"])}


@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updates: TodoUpdate):
    changes = updates.model_dump(exclude_unset=True)
    if not changes:
        raise HTTPException(status_code=400, detail="Provide at least one field to update")

    with get_connection() as connection:
        existing = connection.execute(
            "SELECT * FROM todos WHERE id = ?", (todo_id,)
        ).fetchone()
        if existing is None:
            raise HTTPException(status_code=404, detail="Todo not found")

        values = {
            "title": changes.get("title", existing["title"]),
            "description": changes.get("description", existing["description"]),
            "completed": int(changes.get("completed", bool(existing["completed"]))),
        }
        connection.execute(
            "UPDATE todos SET title = ?, description = ?, completed = ? WHERE id = ?",
            (values["title"], values["description"], values["completed"], todo_id),
        )
        row = connection.execute(
            "SELECT * FROM todos WHERE id = ?", (todo_id,)
        ).fetchone()
    return dict(row) | {"completed": bool(row["completed"])}


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    with get_connection() as connection:
        cursor = connection.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Todo deleted successfully"}
