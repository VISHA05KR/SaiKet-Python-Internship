tasks = []
def add_task():

    description = input("Enter your task: ").strip()

    if not description:
        print("Task cannot be empty!")
        return

    task = {
        "id": len(tasks) + 1,
        "description": description,
        "completed": False
    }

    tasks.append(task)

    print("Task added successfully!")

def view_tasks():

    if not tasks:
        print("\nNo tasks available!")
        return

    print("\n===== YOUR TASKS =====")

    for task in tasks:

        status = "Completed" if task["completed"] else "Pending"

        print(
            f'{task["id"]}. {task["description"]} - {status}'
        )

def complete_task():

    if not tasks:
        print("\nNo tasks available!")
        return

    view_tasks()

    try:
        task_id = int(input("\nEnter task ID to complete: "))

        for task in tasks:

            if task["id"] == task_id:

                if task["completed"]:
                    print("Task is already completed!")
                else:
                    task["completed"] = True
                    print("Task marked as completed!")

                return

        print("Invalid task ID!")

    except ValueError:
        print("Please enter a valid number!")

def main():

    while True:

        print("\n==========================")
        print("      TO-DO LIST")
        print("==========================")

        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            print("Thank you for using To-Do List!")
            break

        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()