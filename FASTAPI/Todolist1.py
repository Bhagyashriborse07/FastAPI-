todo_list = []

def add_task():
    task = input("Enter a task: ")
    todo_list.append({"Task": task, "status": "pending"})
    print("New task added successfully!\n")


def view_task():
    print("\nYour todo list:")
    if len(todo_list) == 0:
        print("No pending task\n")
    else:
        for index, task in enumerate(todo_list, 1):
            print(f"{index}. {task['Task']} - {task['status']}")
    print("\n")


def remove_task():
    if len(todo_list) == 0:
        print("List is empty!\n")
    else:
        try:
            search_index = int(input("Enter the task no you want to remove: ")) - 1
            if 0 <= search_index < len(todo_list):
                removed_task = todo_list.pop(search_index)
                print(f"Task removed: {removed_task['Task']}\n")
            else:
                print("Invalid task no!\n")
        except ValueError:
            print("Please enter a valid number!\n")


def mark_done():
    if len(todo_list) == 0:
        print("List is empty!\n")
    else:
        try:
            search_index = int(input("Enter the task no you want to mark as complete: ")) - 1
            if 0 <= search_index < len(todo_list):
                todo_list[search_index]["status"] = "done"
                print(f"Task '{todo_list[search_index]['Task']}' has been marked as done!\n")
            else:
                print("Invalid task no!\n")
        except ValueError:
            print("Please enter a valid number!\n")


def menu():
    while True:
        print("**** Main Menu ****")
        print("1. Add a new task")
        print("2. View all tasks")
        print("3. Remove a task")
        print("4. Complete a task")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_task()
        elif choice == "3":
            remove_task()
        elif choice == "4":
            mark_done()
        elif choice == "5":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")


# ✅ Start the program
menu()
