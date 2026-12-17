# Library Management System

A simple Python project to manage books in memory.

This is a learning project. It practises the basic backend jobs — creating, reading, updating, and deleting records — using a Python list of dictionaries.

## Features

- Add a book with an ID and title
- List all books
- Find one book by ID
- Update a book title by ID
- Delete a book by ID

## How to run

```bash
python books.py
```

## Example output

```text
[{'id': 1, 'title': 'Clean Code'}, {'id': 2, 'title': 'Python Basics'}, {'id': 3, 'title': 'Atomic Habits'}]
{'id': 2, 'title': 'Python Basics'}
True
True
[{'id': 2, 'title': 'Python Basics - Updated'}, {'id': 3, 'title': 'Atomic Habits'}]
```

## Tests

Simple automatic checks prove that adding, finding, updating, and deleting books work:

```bash
python -m unittest test_books.py
```

## What I learned

- Using lists and dictionaries to store records
- Writing small functions for each job
- Searching records by ID
- Updating and deleting records safely, with `True` / `False` results
- Returning `None` when a record is not found
- Writing simple automatic tests with `unittest`

## Status

Basic version complete, with tests.

## Next improvements

- Save books in a SQL database instead of memory
- Add author and borrowing information
- Turn the project into a REST API

---

By Ammar Nadeem — Software Engineering Student (5th Semester) @ UMT Lahore | Aspiring Backend Developer
