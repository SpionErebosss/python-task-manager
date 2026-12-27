# Task Manager

A desktop task management application built with Python, PySide6, and SQLite. The application provides a graphical user interface for creating, organising, and tracking tasks with persistent local storage.

## Features

- Create tasks with a title, description, and priority.
- Assign three priority levels: Low, Medium, and High.
- Mark tasks as completed.
- Delete existing tasks.
- Filter the task list to display only open tasks.
- Automatically store tasks in a local SQLite database.
- Validate user input and prevent empty or whitespace-only entries.
- Prevent unintended modification of table entries.
- Restore saved tasks when the application is restarted.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Application logic |
| PySide6 | Graphical user interface |
| SQLite | Persistent data storage |
| Git | Version control |

## Screenshot

![Task Manager](screenshots/task-manager.png)

## Installation

### Requirements

- Python 3.14 (development and testing version)
- PySide6 6.12.1

### 1. Clone the repository

```bash
git clone https://github.com/SpionErebosss/python-task-manager.git
cd python-task-manager
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the application

```bash
python main.py
```

The SQLite database is automatically created when the application starts. No additional database configuration is required.

## Project Structure

```text
python-task-manager/
├── main.py
├── database.py
├── requirements.txt
├── README.md
└── .gitignore
```

| File | Description |
|---|---|
| `main.py` | Graphical user interface and application logic |
| `database.py` | Database management and CRUD operations |
| `requirements.txt` | Required Python dependencies |
| `README.md` | Project documentation |
| `.gitignore` | Excludes local database files and Python cache files |

The application separates user interface logic from database operations to improve readability and maintainability.

## Development Process

This project was developed as a practical programming assessment based on a simulated client assignment with defined functional requirements.

After completing the initial implementation, the application underwent a code review and refactoring process focused on:

- Improving input validation.
- Correcting database connection handling.
- Reducing duplicated code.
- Improving user interface behaviour.
- Fixing logical errors.
- Improving overall code maintainability.

The initial implementation and subsequent improvements are documented in the Git commit history.

## Testing

Manual functional testing was performed to verify:

- Task creation and deletion.
- Task completion.
- Priority assignment.
- Filtering of open tasks.
- Handling of invalid or empty input.
- Handling of missing task selections.
- Data persistence after restarting the application.
- Correct user interface updates after database operations.

## Learning Objectives

This project provided practical experience in:

- Desktop application development with Python and PySide6.
- Event-driven programming.
- Relational databases and SQL.
- CRUD operations.
- Input validation and error handling.
- Separation of responsibilities.
- Debugging and refactoring.
- Version control with Git.
- Translating functional requirements into a working application.

## Project Status

The initial functional requirements have been implemented, and the application has undergone manual testing and refactoring.

This project is part of my personal software development portfolio and demonstrates my practical experience in building, testing, and improving desktop applications.
