# src/logic.py

from typing import List, Optional
from .models import TodoItem, Status

class TaskNotFoundError(Exception):
    """Custom exception for when a task is not found."""
    pass

class TodoLogic:
    """Handles the business logic for the to-do application."""

    def __init__(self):
        self._items: List[TodoItem] = []
        self._next_id = 1

    def add_todo(self, description: str) -> TodoItem:
        """Adds a new to-do item."""
        item = TodoItem(id=self._next_id, description=description)
        self._items.append(item)
        self._next_id += 1
        return item

    def view_todos(self) -> List[TodoItem]:
        """Returns all to-do items."""
        return self._items

    def _find_todo_by_id(self, task_id: int) -> Optional[TodoItem]:
        """Finds a to-do item by its ID."""
        for item in self._items:
            if item.id == task_id:
                return item
        return None

    def update_todo(self, task_id: int, new_description: str) -> TodoItem:
        """Updates the description of a to-do item."""
        item = self._find_todo_by_id(task_id)
        if not item:
            raise TaskNotFoundError(f"Task with ID {task_id} not found.")
        item.description = new_description
        return item

    def delete_todo(self, task_id: int):
        """Deletes a to-do item."""
        item = self._find_todo_by_id(task_id)
        if not item:
            raise TaskNotFoundError(f"Task with ID {task_id} not found.")
        self._items.remove(item)

    def complete_todo(self, task_id: int) -> TodoItem:
        """Marks a to-do item as complete."""
        item = self._find_todo_by_id(task_id)
        if not item:
            raise TaskNotFoundError(f"Task with ID {task_id} not found.")
        item.status = "Complete"
        return item
