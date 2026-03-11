import argparse
from datetime import datetime, timezone
import todo_store


def cmd_add(args):
    tasks = todo_store.load_tasks()
    task = {
        "id": todo_store.next_id(tasks),
        "description": args.description,
        "status": "pending",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    tasks.append(task)
    todo_store.save_tasks(tasks)
    print(f"Added task #{task['id']}: {task['description']}")


def cmd_list(args):
    tasks = todo_store.load_tasks()
    if args.status:
        tasks = [t for t in tasks if t["status"] == args.status]
    if not tasks:
        print("No tasks found.")
        return
    print(f"{'ID':<6} {'Status':<10} Description")
    print("-" * 50)
    for t in tasks:
        print(f"{t['id']:<6} {t['status']:<10} {t['description']}")


def cmd_done(args):
    tasks = todo_store.load_tasks()
    for task in tasks:
        if task["id"] == args.id:
            task["status"] = "done"
            todo_store.save_tasks(tasks)
            print(f"Task #{args.id} marked as done.")
            return
    print(f"Error: Task #{args.id} not found.")


def cmd_delete(args):
    tasks = todo_store.load_tasks()
    new_tasks = [t for t in tasks if t["id"] != args.id]
    if len(new_tasks) == len(tasks):
        print(f"Error: Task #{args.id} not found.")
        return
    todo_store.save_tasks(new_tasks)
    print(f"Deleted task #{args.id}.")


def main():
    parser = argparse.ArgumentParser(description="Todo CLI")
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", help="Task description")

    list_parser = subparsers.add_parser("list", help="List tasks")
    list_parser.add_argument("--status", choices=["pending", "done"], help="Filter by status")

    done_parser = subparsers.add_parser("done", help="Mark a task as done")
    done_parser.add_argument("id", type=int, help="Task ID")

    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="Task ID")

    args = parser.parse_args()

    if args.command == "add":
        cmd_add(args)
    elif args.command == "list":
        cmd_list(args)
    elif args.command == "done":
        cmd_done(args)
    elif args.command == "delete":
        cmd_delete(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
