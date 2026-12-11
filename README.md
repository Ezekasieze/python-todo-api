# Simple Todo API

A small REST API built with Python, FastAPI, and SQLite. It lets you create, view, update, and delete todo items. FastAPI also provides an interactive page for trying the endpoints.

## Features

- Create a todo with a title and optional description
- List all todos or view one todo
- Update a todo, including its completed status
- Delete a todo
- Store data in a local SQLite database
- Validate request data and return useful HTTP errors
- Interactive API documentation at `/docs`

## Requirements

- Python 3.10 or newer
- pip

## Run locally

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the API:
   ```bash
   uvicorn main:app --reload
   ```
6. Visit `http://127.0.0.1:8000/docs` and try the endpoints.

The SQLite database file (`todos.db`) is created automatically the first time the app starts.

## Endpoints

| Method | URL | Purpose |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/todos` | List todos |
| POST | `/todos` | Create a todo |
| GET | `/todos/{todo_id}` | Get one todo |
| PUT | `/todos/{todo_id}` | Update a todo |
| DELETE | `/todos/{todo_id}` | Delete a todo |

### Example: create a todo

In `/docs`, open `POST /todos`, choose **Try it out**, and enter:

```json
{
  "title": "Learn FastAPI",
  "description": "Build a small API project"
}
```

To mark it completed, use `PUT /todos/1` with:

```json
{
  "completed": true
}
```

## What I learned

This project demonstrates basic REST API design, Python type hints, request validation with Pydantic, CRUD operations, SQL queries with SQLite, and API documentation.
