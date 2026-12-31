tasks = []

while True:
    print("\n--- My Tracker ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Exit")
    print("4. Mark task as done")

    choice = input("Choose (1/2/3/4): ").strip()

    if choice == "1":
        task = input("Enter task: ").strip()
        if task:
            tasks.append({"title": task, "done": False})
            print("Task added!")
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
                    print(f"Marked '{tasks[idx]['title']}' as Done!")
                else:
                    print("Invalid task number.")
            else:
                print("Please enter a valid number.")
    else:
        print("Invalid choice. Enter 1, 2, 3, or 4.")