from datetime import datetime


class ToDoList:
    def __init__(self):
        self.tasks = []

    def generate_id(self):
        if not self.tasks:
            return 1
        return max(task["id"] for task in self.tasks) + 1

    def add_task(self, title, description=""):
        if title.strip() == "":
            print("Task title cannot be empty.")
            return

        task = {
            "id": self.generate_id(),
            "title": title,
            "description": description,
            "completed": False,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }

        self.tasks.append(task)
        print("Task added successfully.")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks found.")
            return

        print("\nYour Tasks:")
        for task in self.tasks:
            status = "[X]" if task["completed"] else "[ ]"
            print(f"{task['id']}. {status} {task['title']}")
            if task["description"]:
                print(f"   {task['description']}")
            print(f"   Created: {task['created']}")
        print()

    def complete_task(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = not task["completed"]
                print("Task status updated.")
                return
        print("Task not found.")

    def update_task(self, task_id, title=None, description=None):
        for task in self.tasks:
            if task["id"] == task_id:
                if title:
                    task["title"] = title
                if description:
                    task["description"] = description
                print("Task updated.")
                return
        print("Task not found.")

    def delete_task(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                self.tasks.remove(task)
                print("Task deleted.")
                return
        print("Task not found.")


def main():
    todo = ToDoList()

    while True:
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Complete")
        print("4. Edit Task")
        print("5. Delete Task")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Title: ")
            description = input("Description (optional): ")
            todo.add_task(title, description)

        elif choice == "2":
            todo.view_tasks()

        elif choice == "3":
            try:
                task_id = int(input("Task ID: "))
                todo.complete_task(task_id)
            except:
                print("Invalid ID.")

        elif choice == "4":
            try:
                task_id = int(input("Task ID: "))
                title = input("New title (leave blank to keep same): ")
                description = input("New description (leave blank to keep same): ")

                if title == "":
                    title = None
                if description == "":
                    description = None

                todo.update_task(task_id, title, description)
            except:
                print("Invalid ID.")

        elif choice == "5":
            try:
                task_id = int(input("Task ID: "))
                todo.delete_task(task_id)
            except:
                print("Invalid ID.")

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
