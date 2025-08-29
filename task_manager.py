# This is the main entry point for the TaskManager application.

from taskmanager.core import TaskManager

def main():
    """Main function to run the TaskManager CLI."""
    task_manager = TaskManager()

    while True:
        print("\nTaskManager Menu:")
        print("1. Add a task")
        print("2. List all tasks")
        print("3. Mark a task as complete")
        print("4. Delete a task")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            description = input("Enter task description: ")
            task_manager.add_task(description)
            print("Task added.")
        elif choice == "2":
            if not task_manager.tasks:
                print("No tasks to show.")
            else:
                for i, task in enumerate(task_manager.tasks):
                    print(f"{i + 1}. {task}")
        elif choice == "3":
            try:
                task_num = int(input("Enter task number to mark as complete: "))
                if task_manager.mark_task_complete(task_num - 1):
                    print("Task marked as complete.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        elif choice == "4":
            try:
                task_num = int(input("Enter task number to delete: "))
                if task_manager.delete_task(task_num - 1):
                    print("Task deleted.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        elif choice == "5":
            print("Exiting TaskManager.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
