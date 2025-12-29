from typing import Dict, List
from src.models import Task

class TaskService:
    """Manages the business logic for tasks."""
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str) -> Task:
        """Adds a new task."""
        task = Task(id=self._next_id, title=title, description=description)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """Returns a list of all tasks."""
        return list(self._tasks.values())

    def get_task(self, task_id: int) -> Task | None:
        """Returns a single task by its ID."""
        return self._tasks.get(task_id)

    def update_task(self, task_id: int, title: str, description: str) -> Task | None:
        """Updates a task's title and description."""
        task = self.get_task(task_id)
        if task:
            task.title = title
            task.description = description
        return task

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def toggle_task_completion(self, task_id: int) -> Task | None:
        """Toggles the completion status of a task."""
        task = self.get_task(task_id)
        if task:
            task.completed = not task.completed
        return task
