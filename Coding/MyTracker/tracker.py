import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


tasks = load_tasks()

while True:
    print("\n--- My Tracker ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Exit")
    print("4. Mark task as done")
    print("5. Delete task")
    print("6. Edit task")
    print("7. Clear completed tasks")

    choice = input("Choose (1/2/3/4/5/6/7): ").strip()

    if choice == "1":
        task = input("Enter task: ").strip()
        if task:
            tasks.append({"title": task, "done": False})
            save_tasks(tasks)
            print("Task added and saved!")
        else:
            print("Empty task not added.")
    elif choice == "2":
        if not tasks:
            print("No tasks yet.")
        else:
            for i, item in enumerate(tasks, start=1):
                status = "Done" if item["done"] else "Pending"
                print(f"{i}. [{status}] {item['title']}")
    elif choice == "3":
        print("Exiting tracker.")
        break
    elif choice == "4":
        if not tasks:
            print("No tasks to mark done.")
        else:
            for i, item in enumerate(tasks, start=1):
                status = "Done" if item["done"] else "Pending"
                print(f"{i}. [{status}] {item['title']}")
            num_text = input("Enter task number to mark done: ").strip()
            if num_text.isdigit():
                idx = int(num_text) - 1
                if 0 <= idx < len(tasks):
                    tasks[idx]["done"] = True
                    save_tasks(tasks)
                    print(f"Marked '{tasks[idx]['title']}' as Done and saved!")
                else:
                    print("Invalid task number.")
            else:
                print("Please enter a valid number.")
    elif choice == "5":
        if not tasks:
            print("No tasks to delete.")
        else:
            for i, item in enumerate(tasks, start=1):
                status = "Done" if item["done"] else "Pending"
                print(f"{i}. [{status}] {item['title']}")
            num_text = input("Enter task number to delete: ").strip()
            if num_text.isdigit():
                idx = int(num_text) - 1
                if 0 <= idx < len(tasks):
                    removed = tasks.pop(idx)
                    save_tasks(tasks)
                    print(f"Deleted '{removed['title']}' and saved!")
                else:
                    print("Invalid task number.")
            else:
                print("Please enter a valid number.")
    elif choice == "6":
        if not tasks:
            print("No tasks to edit.")
        else:
            for i, item in enumerate(tasks, start=1):
                status = "Done" if item["done"] else "Pending"
                print(f"{i}. [{status}] {item['title']}")
            num_text = input("Enter task number to edit: ").strip()
            if num_text.isdigit():
                idx = int(num_text) - 1
                if 0 <= idx < len(tasks):
                    new_title = input("Enter new task title: ").strip()
                    if new_title:
                        old_title = tasks[idx]["title"]
                        tasks[idx]["title"] = new_title
                        save_tasks(tasks)
                        print(f"Updated '{old_title}' to '{new_title}' and saved!")
                    else:
                        print("Empty title not saved.")
                else:
                    print("Invalid task number.")
            else:
                print("Please enter a valid number.")
    elif choice == "7":
        remaining = [item for item in tasks if not item["done"]]
        removed_count = len(tasks) - len(remaining)
        if removed_count == 0:
            print("No completed tasks to clear.")
        else:
            tasks = remaining
            save_tasks(tasks)
            print(f"Cleared {removed_count} completed task(s) and saved!")
    else:
        print("Invalid choice. Enter 1, 2, 3, 4, 5, 6, or 7.")