
tasks = []

def show_tasks():
    if not tasks:
        print("No tasks yet!")
    else:
        for number, task in enumerate(tasks, 1):
            print(f"{number}. {task}")

while True:
    print("\n===== DAILY TASK MANAGER =====")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
