tasks = []


def add_task():
    description = input("Enter task: ").strip()

    if not description:
        print("Task cannot be empty.")
        return

    task = {"description": description, "completed": False}

    tasks.append(task)

    print("Task added successfully")


def view_tasks():
    if len(tasks) == 0:
        print("No tasks available")
        return

    print("\n YOUR TASKS")

    for number, task in enumerate(tasks, start=1):
        status = "DONE" if task["completed"] else "PENDING"

        print(f"{number}. {task['description']} [{status}]")


def complete_task():
    view_tasks()

    try:
        number = int(input("Task number to complete: "))

        index = number - 1

        if index < 0 or index >= len(tasks):
            print("Task does not exist.")
            return

        tasks[index]["completed"] = True
        print("Task completed")

    except ValueError:
        print("Please enter a valid number")


def delete_task():
    view_tasks()

    try:
        number = int(input("Task number to delete: "))
        index = number - 1

        if index < 0 or index >= len(tasks):
            print("Task does not exist.")
            return

        removed = tasks.pop(index)

        print(f"Deleted: {removed['description']}")

    except ValueError:
        print("Invalid input.")


def main():
    while True:
        print("\n--- TO-DO MANAGER ---")
        print("1. Add task")
        print("2. View tasks")
        print("3. Complete task")
        print("4. Delete task")
        print("5. Task statistics")
        print("0. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            delete_task()
        elif choice == "5":

            completed = sum(1 for task in tasks if task["completed"])

            pending = len(tasks) - completed
            print(f"Total: {len(tasks)}")
            print(f"Completed: {completed}")
            print(f"Pending: {pending}")

        elif choice == "0":
            print("Goodbye")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
