# FastAPI Todo Application

A simple RESTful API for managing todo items built with FastAPI. This application allows you to create, read, update, and delete todo items with priorities.

## Features

- Create, read, update, and delete todo items
- Set priorities (LOW, MEDIUM, HIGH) for each todo
- Detailed todo items with name and description
- In-memory storage (no database required)
- RESTful API endpoints
- Data validation using Pydantic models

## Requirements

- Python 3.7+
- FastAPI
- Pydantic
- Uvicorn (for running the server)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd introduction-to-fast-api
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   # or
   source .venv/bin/activate  # On Unix or MacOS
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Start the FastAPI server using Uvicorn:

```bash
fastapi dev main.py --port 9999
```

The server will start at `http://127.0.0.1:9999`

```bash
uvicorn main:api --reload
```

The server will start at `http://127.0.0.1:8000`

## API Endpoints

### Get All Todos
- **GET** `/todos`
  - Optional query parameter: `first_n` (int) - Limit number of todos returned
  - Example: `GET /todos?first_n=3`

### Get Single Todo
- **GET** `/todos/{todo_id}`
  - Example: `GET /todos/1`

### Create a Todo
- **POST** `/todos`
  - Request body (JSON):
    ```json
    {
        "todo_name": "Example Todo",
        "todo_description": "This is an example todo",
        "priority": 1
    }
    ```
  - Priority can be: 1, 2, or 3

### Update a Todo
- **PUT** `/todos/{todo_id}`
  - Request body (JSON) - all fields are optional:
    ```json
    {
        "todo_name": "Updated Todo Name",
        "todo_description": "Updated description",
        "priority": 2
    }
    ```

### Delete a Todo
- **DELETE** `/todos/{todo_id}`
  - Example: `DELETE /todos/1`

## Data Models

### Todo
- `todo_id` (int): Unique identifier
- `todo_name` (str, required, 3-512 characters): Name of the todo
- `todo_description` (str, required): Detailed description
- `priority` (Priority enum, default=LOW): Priority level (LOW, MEDIUM, HIGH)

## Example Usage

Using `curl` to interact with the API:

```bash
# Get all todos
curl http://127.0.0.1:8000/todos

# Create a new todo
curl -X POST -H "Content-Type: application/json" -d '{"todo_name":"New Task","todo_description":"This is a new task","priority":"MEDIUM"}' http://127.0.0.1:8000/todos

# Update a todo
curl -X PUT -H "Content-Type: application/json" -d '{"priority":"HIGH"}' http://127.0.0.1:8000/todos/1

# Delete a todo
curl -X DELETE http://127.0.0.1:8000/todos/1
```

## Interactive API Documentation

Once the server is running, you can access the interactive API documentation at:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
