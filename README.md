# Task Manager

A desktop task management application built with Python, PySide6, and SQLite. The application provides a graphical interface for creating, organising, and tracking tasks with persistent local storage.

## Features

- Create tasks with a title, description, and priority.
- Assign three priority levels: Low, Medium, and High.
- Mark tasks as completed.
- Delete existing tasks.
- Filter the task list to display only open tasks.
- Automatically store tasks in a local SQLite database.
- Validate user input and prevent empty task entries.
- Prevent unintended modification of table entries.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Application logic |
| PySide6 | Graphical user interface |
| SQLite | Persistent data storage |
| Git | Version control |

## Installation

### Requirements

- Python 3
- PySide6

Install the required dependency:

```bash
pip install PySide6
```

### Run the application

```bash
python main.py
```

The SQLite database is automatically created when the application starts.

## Project Structure

The application separates graphical user interface logic from database operations to improve maintainability and readability.

- `main.py` — User interface and application logic.
- `database.py` — Database management and CRUD operations.
- `.gitignore` — Excludes local database files and Python cache files.

## Development Process

This project was developed as a practical programming assessment based on a simulated client assignment.

After completing the initial implementation, the application underwent a review and refactoring process focused on:

- Improving input validation.
- Correcting database connection handling.
- Reducing duplicated code.
- Improving user interface behaviour.
- Fixing logical errors.
- Improving overall code maintainability.

## Learning Objectives

The project provided practical experience in:

- Desktop application development.
- Event-driven programming.
- Relational databases and SQL.
- CRUD operations.
- Separation of responsibilities.
- Debugging and refactoring.
- Version control with Git.
- Translating functional requirements into a working application.

## Project Status

The initial requirements have been implemented, and the application has undergone manual functional testing.

This project is part of my personal software development portfolio and represents my ongoing journey towards becoming a professional software developer.