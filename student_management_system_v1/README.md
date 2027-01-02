# Student Management System

A simple, menu-based Student Management System written in beginner-friendly Python.

## Features

- Add a student
- View all students
- Update a student's information
- Delete a student
- Exit the program

## Python concepts used

- Variables and basic data types
- `input()` and `print()`
- Conditions (`if`, `elif`, and `else`)
- Loops (`while` and `for`)
- Lists
- Dictionaries
- Functions
- Classes and objects

## Project structure

```text
student_management_system/
├── main.py
├── student.py
├── management.py
├── README.md
└── .gitignore
```

### What each Python file does

- `main.py`: Shows the menu, gets the user's choice, and starts the program.
- `student.py`: Defines the `Student` class. Each student object stores its information in a dictionary.
- `management.py`: Defines the `StudentManagementSystem` class and contains the add, view, update, and delete operations.

## How to run

1. Make sure Python 3 is installed.
2. Open a terminal in this project folder.
3. Run:

```bash
python main.py
```

On some Windows installations, use:

```bash
py main.py
```

## How the data is stored

The management-system object has a list named `students`. Each item in that list is a `Student` object. Each Student object has a dictionary named `details`, containing the student's ID, name, age, and department.

Records are stored only while the program is running. They are not saved permanently, so they disappear when the program closes. File storage or a database can be added in a later version.

## Note

This project is intentionally kept simple so that a beginner can understand and explain the code. It uses no external Python libraries.
