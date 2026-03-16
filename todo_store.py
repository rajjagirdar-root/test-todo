import json
import os

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "tasks.json")


def load_tasks(path=None):
    if path is None:
        path = DEFAULT_PATH
    if not os.path.exists(path):
        return []
    with open(path, "r") as f:
        return json.load(f)


def save_tasks(tasks, path=None):
    if path is None:
        path = DEFAULT_PATH
    with open(path, "w") as f:
        json.dump(tasks, f, indent=2)


def next_id(tasks):
    if not tasks:
        return 1
    return max(t["id"] for t in tasks) + 1
