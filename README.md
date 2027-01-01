# Python To-Do CLI

A simple command-line to-do list manager written in Python. Tasks are
stored in a JSON file, so your list is saved between runs — no database
or extra packages needed.

## Features

- Add tasks from the terminal
- List all tasks with their status (`[ ]` pending, `[x]` done)
- Mark a task as done by its id
- Delete a task by its id
- Clear all completed tasks at once with `clear`
- Empty or whitespace-only task titles are rejected
- Persistent storage in a human-readable `todos.json` file
- Custom storage file path with `--file`

## Tech Stack

- Python 3
- Standard library only (`argparse`, `json`, `os`, `sys`)

## Project Structure

```
python-todo-cli/
├── todo.py       # complete program
├── test_todo.py  # unit tests
└── todos.json    # created automatically on first use
```

## How to Run

```bash
cd python-todo-cli

# Add tasks
python todo.py add "Buy groceries"
python todo.py add "Finish Python practice"

# List tasks
python todo.py list

# Mark task 1 as done
python todo.py done 1

# Delete task 2
python todo.py delete 2

# Remove every completed task at once
python todo.py clear
```

## Tests

```bash
python -m unittest test_todo
```

## Example

```
$ python todo.py add "Buy groceries"
Added task #1: Buy groceries

$ python todo.py list
[ ] #1  Buy groceries

1 task(s), 1 pending.

$ python todo.py done 1
Marked done: #1  Buy groceries
```

## Author

**Tanmay Singh** — Trainee Engineer, Software Development @ BEL
[LinkedIn](https://www.linkedin.com/in/tanmay-singh-b7819625a)
