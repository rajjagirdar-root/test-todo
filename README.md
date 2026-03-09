# Todo App

A simple command-line todo app built with Python.

## Features

- Add, complete, and delete tasks
- List all tasks with status
- Persistent storage (tasks saved to a JSON file)
- Filter tasks by status (all / done / pending)

## Requirements

- Python 3.10+

## Setup

```bash
# Clone the repo
git clone <repo-url>
cd test-project

# (Optional) Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Add a task
python todo.py add "Buy groceries"

# List all tasks
python todo.py list

# List only pending tasks
python todo.py list --status pending

# Complete a task by ID
python todo.py done 1

# Delete a task by ID
python todo.py delete 1
```

## Project Structure

```
test-project/
├── README.md
├── TICKETS.md
├── requirements.txt
├── todo.py          # Main CLI entry point
├── todo_store.py    # Task persistence (JSON read/write)
└── tests/
    └── test_todo.py # Unit tests
```

## Running Tests

```bash
python -m pytest tests/
```
