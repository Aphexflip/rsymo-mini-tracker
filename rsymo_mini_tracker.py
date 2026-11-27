"""A small personal task tracker. Standard library only."""
import argparse
import json
import os
import sys
import tempfile
from pathlib import Path


class TrackerError(Exception):
    pass


def default_path():
    custom = os.environ.get("RSYMO_TRACKER_FILE")
    return Path(custom) if custom else Path.home() / ".rsymo_mini_tracker.json"


def load_tasks(path):
    if not path.exists():
        return []
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise TrackerError(f"Invalid JSON in {path}") from exc


def save_tasks(path, tasks):
    path.parent.mkdir(parents=True, exist_ok=True)
    # Atomic replace
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, delete=False
    ) as tmp:
        json.dump(tasks, tmp, indent=2)
        tmp_path = Path(tmp.name)
    tmp_path.replace(path)


def next_id(tasks):
    if not tasks:
        return 1
    return max(t["id"] for t in tasks) + 1


def add_task(path, text):
    tasks = load_tasks(path)
    task = {"id": next_id(tasks), "text": text, "done": False}
    tasks.append(task)
    save_tasks(path, tasks)
    return task


def list_tasks(path):
    return load_tasks(path)


def mark_done(path, task_id):
    tasks = load_tasks(path)
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(path, tasks)
            return t
    raise TrackerError(f"No task with id {task_id}")


def delete_task(path, task_id):
    tasks = load_tasks(path)
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        raise TrackerError(f"No task with id {task_id}")
    save_tasks(path, new_tasks)
    return True


def main():
    parser = argparse.ArgumentParser(description="rsymo mini tracker")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add", help="Add a task")
    p_add.add_argument("text")

    sub.add_parser("list", help="List tasks")

    p_done = sub.add_parser("done", help="Mark done")
    p_done.add_argument("id", type=int)

    p_del = sub.add_parser("delete", help="Delete task")
    p_del.add_argument("id", type=int)

    args = parser.parse_args()
    path = default_path()

    try:
        if args.cmd == "add":
            task = add_task(path, args.text)
            print(f"Added #{task['id']}: {task['text']}")
        elif args.cmd == "list":
            tasks = list_tasks(path)
            if not tasks:
                print("No tasks.")
            for t in tasks:
                mark = "x" if t["done"] else " "
                print(f"[{mark}] #{t['id']} {t['text']}")
        elif args.cmd == "done":
            task = mark_done(path, args.id)
            print(f"Marked #{task['id']} done.")
        elif args.cmd == "delete":
            delete_task(path, args.id)
            print(f"Deleted #{args.id}.")
    except TrackerError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
