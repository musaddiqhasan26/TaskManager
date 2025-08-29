# This file will contain the core logic for the TaskManager,
# including the Task and TaskManager classes.

class Task:
    """Represents a single task."""
    def __init__(self, description):
        self.description = description
        self.completed = False

    def mark_as_complete(self):
        """Marks the task as complete."""
        self.completed = True

    def __repr__(self):
        status = "✓" if self.completed else "✗"
        return f"[{status}] {self.description}"


class TaskManager:
    """Manages a collection of tasks."""
    def __init__(self):
        self.tasks = []

    def add_task(self, description):
        self.tasks.append(Task(description))

    def mark_task_complete(self, task_index):
        """Marks a task as complete."""
        if 0 <= task_index < len(self.tasks):
            self.tasks[task_index].mark_as_complete()
            return True
        return False

    def delete_task(self, task_index):
        """Deletes a task."""
        if 0 <= task_index < len(self.tasks):
            del self.tasks[task_index]
            return True
        return False
