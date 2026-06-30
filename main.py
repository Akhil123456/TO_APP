import json
#This is a Test branch
def show_menu():
    print("\n-----To-Do App Menu-----")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Mark Task and Done")
    print("4. Save and Exit")
    print("5. Test")

def add_task(tasks):
    task_name = input("Enter the task name: ")
    task = {
        "name": task_name,
        "status": "Pending"
    }
    tasks.append(task)
    print(f"Task '{task_name}' added successfully!")

def view_tasks(tasks):
    if len(tasks) == 0:
        print("\nNo tasks found.")
        main()
    else:
        print("\n-----Your Tasks-----")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task['name']} - {task['status']}")

def mark_task(tasks):
    view_tasks(tasks)
    task_index = int(input("Enter the task number to mark as done: ")) - 1
    if 0 <= task_index < len(tasks):
        tasks[task_index]["status"] = "Done"
        print(f"Task '{tasks[task_index]['name']}' marked as done!")
    else:
        print("\nInvalid task number.")

def save_tasks(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)
    print("Tasks saved successfully!")

def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            tasks = json.load(file)
            return tasks
    except FileNotFoundError:
        return []

def main():
    while True:
        show_menu()
        choice = input("Enter your choice (add, view, done or save): ")

        if choice.lower() == "add":
            add_task(tasks)
        elif choice.lower() == "view":
            view_tasks(tasks)
        elif choice.lower() == "done":
            mark_task(tasks)
        elif choice.lower() == "save":
            save_tasks(tasks)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

print("\nGood morning! Welcome to the To-do App.")
tasks = load_tasks()
main()





    