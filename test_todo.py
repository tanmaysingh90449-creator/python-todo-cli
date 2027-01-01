"""Unit tests for todo.py. Run with: python -m unittest test_todo"""

import unittest

from todo import add_task, clear_completed, find_task, next_id


class TestAddTask(unittest.TestCase):
    def test_add_task_assigns_incrementing_ids(self):
        tasks = []
        first = add_task(tasks, "Buy groceries")
        second = add_task(tasks, "Finish Python practice")
        self.assertEqual(first["id"], 1)
        self.assertEqual(second["id"], 2)
        self.assertFalse(first["done"])

    def test_add_task_strips_surrounding_whitespace(self):
        tasks = []
        task = add_task(tasks, "  Read a book  ")
        self.assertEqual(task["title"], "Read a book")

    def test_add_task_rejects_empty_title(self):
        with self.assertRaises(ValueError):
            add_task([], "   ")


class TestClearCompleted(unittest.TestCase):
    def test_clear_removes_only_completed_tasks(self):
        tasks = [
            {"id": 1, "title": "Done one", "done": True},
            {"id": 2, "title": "Still pending", "done": False},
            {"id": 3, "title": "Done two", "done": True},
        ]
        removed = clear_completed(tasks)
        self.assertEqual(removed, 2)
        self.assertEqual([task["id"] for task in tasks], [2])

    def test_clear_with_nothing_completed_removes_nothing(self):
        tasks = [{"id": 1, "title": "Pending", "done": False}]
        self.assertEqual(clear_completed(tasks), 0)
        self.assertEqual(len(tasks), 1)


class TestHelpers(unittest.TestCase):
    def test_next_id_on_empty_list(self):
        self.assertEqual(next_id([]), 1)

    def test_find_task_returns_none_for_missing_id(self):
        self.assertIsNone(find_task([], 99))


if __name__ == "__main__":
    unittest.main()
