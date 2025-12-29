import unittest
from src.services import TaskService

class TestTaskService(unittest.TestCase):

    def setUp(self):
        self.task_service = TaskService()

    def test_add_task(self):
        task = self.task_service.add_task("Test Title", "Test Description")
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(len(self.task_service.get_all_tasks()), 1)

    def test_get_all_tasks(self):
        self.task_service.add_task("Task 1", "Desc 1")
        self.task_service.add_task("Task 2", "Desc 2")
        tasks = self.task_service.get_all_tasks()
        self.assertEqual(len(tasks), 2)

    def test_get_task(self):
        task = self.task_service.add_task("Test Task", "Test Desc")
        retrieved_task = self.task_service.get_task(task.id)
        self.assertEqual(retrieved_task.title, "Test Task")

    def test_update_task(self):
        task = self.task_service.add_task("Old Title", "Old Desc")
        updated_task = self.task_service.update_task(task.id, "New Title", "New Desc")
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Desc")

    def test_delete_task(self):
        task = self.task_service.add_task("To Be Deleted", "...")
        self.assertTrue(self.task_service.delete_task(task.id))
        self.assertIsNone(self.task_service.get_task(task.id))

    def test_toggle_task_completion(self):
        task = self.task_service.add_task("Test", "...")
        self.assertFalse(task.completed)
        self.task_service.toggle_task_completion(task.id)
        self.assertTrue(self.task_service.get_task(task.id).completed)
        self.task_service.toggle_task_completion(task.id)
        self.assertFalse(self.task_service.get_task(task.id).completed)

if __name__ == '__main__':
    unittest.main()
