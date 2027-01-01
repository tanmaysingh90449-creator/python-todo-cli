#!/usr/bin/env python3
"""A simple command-line to-do list manager with JSON storage.

Usage examples:
    python todo.py add "Buy groceries"
    python todo.py list
    python todo.py done 1
    python todo.py delete 1
    python todo.py clear
"""

import argparse
import json
import os
import sys

DEFAULT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "todos.json")


def load_tasks(path):
    """Load tasks from the JSON file, returning an empty list if absent."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print(f"Warning: could not read {path}, starting with an empty list.")
        return []


def save_tasks(path, tasks):
    """Save tasks to the JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


def next_id(tasks):
    return max((task["id"] for task in tasks), default=0) + 1


def add_task(tasks, title):
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty.")
    task = {"id": next_id(tasks), "title": title, "done": False}
    tasks.append(task)
    return task


def clear_completed(tasks):
    """Remove every completed task in place; return how many were removed."""
    remaining = [task for task in tasks if not task["done"]]
    removed = len(tasks) - len(remaining)
    tasks[:] = remaining
    return removed


def find_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def cmd_add(args):
    tasks = load_tasks(args.file)
    try:
        task = add_task(tasks, args.title)
    except ValueError as exc:
        print(exc)
        sys.exit(1)
    save_tasks(args.file, tasks)
    print(f"Added task #{task['id']}: {task['title']}")


def cmd_list(args):
    tasks = load_tasks(args.file)
    if not tasks:
        print("No tasks yet. Add one with: python todo.py add \"Your task\"")
        return
    for task in tasks:
        status = "[x]" if task["done"] else "[ ]"
        print(f"{status} #{task['id']}  {task['title']}")
    pending = sum(1 for task in tasks if not task["done"])
    print(f"\n{len(tasks)} task(s), {pending} pending.")


def cmd_done(args):
    tasks = load_tasks(args.file)
    task = find_task(tasks, args.id)
    if task is None:
        print(f"No task with id #{args.id}.")
        sys.exit(1)
    task["done"] = True
    save_tasks(args.file, tasks)
    print(f"Marked done: #{task['id']}  {task['title']}")


def cmd_delete(args):
    tasks = load_tasks(args.file)
    task = find_task(tasks, args.id)
    if task is None:
        print(f"No task with id #{args.id}.")
        sys.exit(1)
    tasks.remove(task)
    save_tasks(args.file, tasks)
    print(f"Deleted: #{task['id']}  {task['title']}")


def cmd_clear(args):
    tasks = load_tasks(args.file)
    removed = clear_completed(tasks)
    if removed == 0:
        print("No completed tasks to clear.")
        return
    save_tasks(args.file, tasks)
    print(f"Cleared {removed} completed task(s).")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Command-line to-do list manager")
    parser.add_argument(
        "--file", default=DEFAULT_FILE,
        help="Path to the JSON storage file (default: todos.json)",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_add = subparsers.add_parser("add", help="Add a new task")
    p_add.add_argument("title", help="Task title")
    p_add.set_defaults(func=cmd_add)

    p_list = subparsers.add_parser("list", help="List all tasks")
    p_list.set_defaults(func=cmd_list)

    p_done = subparsers.add_parser("done", help="Mark a task as done")
    p_done.add_argument("id", type=int, help="Task id")
    p_done.set_defaults(func=cmd_done)

    p_delete = subparsers.add_parser("delete", help="Delete a task")
    p_delete.add_argument("id", type=int, help="Task id")
    p_delete.set_defaults(func=cmd_delete)

    p_clear = subparsers.add_parser("clear", help="Remove all completed tasks")
    p_clear.set_defaults(func=cmd_clear)

    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
