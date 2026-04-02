tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("No tasks yet!")
    else:
        print("\nTasks:")
        for i in range(len(tasks)):
            print(str(i+1) + ". " + tasks[i])

def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    print("Task added!")

def delete_task():
    show_tasks()
    try:
        num = int(input("Enter task number: "))
        removed = tasks.pop(num - 1)
        print("Removed:", removed)
    except:
        print("Invalid input!")

def main():
    while True:
        print("\n===== TO-DO MENU =====")
        print("1. Show Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

# THIS LINE IS VERY IMPORTANT
main()