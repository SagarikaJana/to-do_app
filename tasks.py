import argparse
import json
import os

FILE = "tasks.json"

def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f)

def save(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def add(title):
    tasks = load()
    tasks.append({"id": len(tasks) + 1, "title": title, "done": False})
    save(tasks)
    print(f"Added: {title}")

def list_tasks():
    tasks = load()
    if not tasks:
        print("No tasks yet.")
    for t in tasks:
        status = "✓" if t["done"] else "○"
        print(f"[{status}] {t['id']}. {t['title']}")

def done(task_id):
    tasks = load()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
    save(tasks)
    print(f"Marked task {task_id} as done.")

def undo(task_id):
    tasks = load()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = False
    save(tasks)
    print(f"Marked task {task_id} as undone.")

parser = argparse.ArgumentParser(description="CLI Task Manager")
sub = parser.add_subparsers(dest="command")

add_p = sub.add_parser("add")
add_p.add_argument("title")

sub.add_parser("list")

done_p = sub.add_parser("done")
done_p.add_argument("id", type=int)

undo_p = sub.add_parser("undo")
undo_p.add_argument("id", type=int)

args = parser.parse_args()

if args.command == "add":
    add(args.title)
elif args.command == "list":
    list_tasks()
elif args.command == "done":
    done(args.id)
elif args.command == "undo":
    undo(args.id)