# This file will contain the unit tests for the core logic
# in taskmanager/core.py.

import unittest
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from taskmanager.core import Task, TaskManager

class TestTask(unittest.TestCase):
    """Tests for the Task class."""

    def test_task_creation(self):
        """Test that a task is created with the correct description and status."""
        task = Task("Buy milk")
        self.assertEqual(task.description, "Buy milk")
        self.assertFalse(task.completed)

class TestTaskManager(unittest.TestCase):
    """Tests for the TaskManager class."""

    def test_task_manager_creation(self):
        """Test that the task manager is created with an empty list of tasks."""
        tm = TaskManager()
        self.assertEqual(tm.tasks, [])

    def test_add_task(self):
        """Test that a task can be added to the task manager."""
        tm = TaskManager()
        tm.add_task("Go to the gym")
        self.assertEqual(len(tm.tasks), 1)
        self.assertEqual(tm.tasks[0].description, "Go to the gym")

    def test_mark_task_complete(self):
        """Test that a task can be marked as complete."""
        tm = TaskManager()
        tm.add_task("Test task")
        self.assertFalse(tm.tasks[0].completed)
        tm.mark_task_complete(0)
        self.assertTrue(tm.tasks[0].completed)

    def test_mark_task_complete_invalid_index(self):
        """Test that marking a task with an invalid index fails."""
        tm = TaskManager()
        tm.add_task("Test task")
        self.assertFalse(tm.mark_task_complete(1))

    def test_delete_task(self):
        """Test that a task can be deleted."""
        tm = TaskManager()
        tm.add_task("Task to be deleted")
        self.assertEqual(len(tm.tasks), 1)
        tm.delete_task(0)
        self.assertEqual(len(tm.tasks), 0)

    def test_delete_task_invalid_index(self):
        """Test that deleting a task with an invalid index fails."""
        tm = TaskManager()
        tm.add_task("Test task")
        self.assertFalse(tm.delete_task(1))

if __name__ == "__main__":
    unittest.main()
