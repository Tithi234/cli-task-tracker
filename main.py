import argparse
from storage import load_tasks, save_tasks


def add_task(description):
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "description": description,
        "completed": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully.")


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        status = "✔" if task["completed"] else "✘"
        print(f"{task['id']}. [{status}] {task['description']}")


def complete_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print("Task marked as completed.")
            return

    print("Task not found.")


def delete_task(task_id):
    tasks = load_tasks()
    tasks = [task for task in tasks if task["id"] != task_id]

    # Reassign IDs
    for index, task in enumerate(tasks):
        task["id"] = index + 1

    save_tasks(tasks)
    print("Task deleted successfully.")


def main():
    parser = argparse.ArgumentParser(description="CLI Task Tracker")
    parser.add_argument("command", choices=["add", "list", "complete", "delete"])
    parser.add_argument("--desc", help="Task description")
    parser.add_argument("--id", type=int, help="Task ID")

    args = parser.parse_args()

    if args.command == "add":
        if not args.desc:
            print("Please provide --desc for the task.")
        else:
            add_task(args.desc)

    elif args.command == "list":
        list_tasks()

    elif args.command == "complete":
        if not args.id:
            print("Please provide --id.")
        else:
            complete_task(args.id)

    elif args.command == "delete":
        if not args.id:
            print("Please provide --id.")
        else:
            delete_task(args.id)


if __name__ == "__main__":
    main()
