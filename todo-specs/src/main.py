from src.services import TaskService

def print_menu():
    """Prints the main menu."""
    print("\n--- To-Do List Menu ---")
    print("1. Add a new task")
    print("2. List all tasks")
    print("3. Update a task")
    print("4. Delete a task")
    print("5. Toggle task completion")
    print("6. Exit")

def main():
    """Main function to run the CLI."""
    task_service = TaskService()

    while True:
        print_menu()
        choice = input("Enter your choice: ")

        if choice == '1':
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            task = task_service.add_task(title, description)
            print(f"Task '{task.title}' added with ID {task.id}.")

        elif choice == '2':
            tasks = task_service.get_all_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("--------------------")
                for task in tasks:
                    status = "✅ Completed" if task.completed else "❌ Incomplete"
                    print(f"  ID: {task.id}")
                    print(f"  Title: {task.title}")
                    print(f"  Description: {task.description}")
                    print(f"  Status: {status}")
                    print("--------------------")

        elif choice == '3':
            try:
                task_id = int(input("Enter task ID to update: "))
                title = input("Enter new title: ")
                description = input("Enter new description: ")
                updated_task = task_service.update_task(task_id, title, description)
                if updated_task:
                    print(f"Task {task_id} updated.")
                else:
                    print(f"Task with ID {task_id} not found.")
            except ValueError:
                print("Invalid input. Please enter a number for the task ID.")

        elif choice == '4':
            try:
                task_id = int(input("Enter task ID to delete: "))
                if task_service.delete_task(task_id):
                    print(f"Task {task_id} deleted.")
                else:
                    print(f"Task with ID {task_id} not found.")
            except ValueError:
                print("Invalid input. Please enter a number for the task ID.")

        elif choice == '5':
            try:
                task_id = int(input("Enter task ID to toggle completion: "))
                task = task_service.toggle_task_completion(task_id)
                if task:
                    status = "Completed" if task.completed else "Incomplete"
                    print(f"Task {task_id} marked as {status}.")
                else:
                    print(f"Task with ID {task_id} not found.")
            except ValueError:
                print("Invalid input. Please enter a number for the task ID.")

        elif choice == '6':
            print("Exiting.")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
