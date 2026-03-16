import pytest
import todo_store
from todo_store import load_tasks, next_id


@pytest.fixture(autouse=True)
def tmp_store(monkeypatch, tmp_path):
    store_path = str(tmp_path / "tasks.json")
    monkeypatch.setattr(todo_store, "DEFAULT_PATH", store_path)
    return store_path


def make_args(**kwargs):
    class Args:
        pass
    a = Args()
    for k, v in kwargs.items():
        setattr(a, k, v)
    return a


def test_add_task(tmp_store, capsys):
    from todo import cmd_add
    cmd_add(make_args(description="Buy milk"))
    tasks = load_tasks(tmp_store)
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["description"] == "Buy milk"
    assert tasks[0]["status"] == "pending"
    assert "created_at" in tasks[0]
    out = capsys.readouterr().out
    assert "Added task #1" in out


def test_add_multiple_tasks_increments_id(tmp_store):
    from todo import cmd_add
    cmd_add(make_args(description="Task one"))
    cmd_add(make_args(description="Task two"))
    tasks = load_tasks(tmp_store)
    assert tasks[0]["id"] == 1
    assert tasks[1]["id"] == 2


def test_list_all_tasks(tmp_store, capsys):
    from todo import cmd_add, cmd_list
    cmd_add(make_args(description="Task A"))
    cmd_add(make_args(description="Task B"))
    capsys.readouterr()
    cmd_list(make_args(status=None))
    out = capsys.readouterr().out
    assert "Task A" in out
    assert "Task B" in out


def test_list_empty(tmp_store, capsys):
    from todo import cmd_list
    cmd_list(make_args(status=None))
    out = capsys.readouterr().out
    assert "No tasks found." in out


def test_list_filter_pending(tmp_store, capsys):
    from todo import cmd_add, cmd_done, cmd_list
    cmd_add(make_args(description="Task pending"))
    cmd_add(make_args(description="Task done"))
    cmd_done(make_args(id=2))
    capsys.readouterr()
    cmd_list(make_args(status="pending"))
    out = capsys.readouterr().out
    assert "Task pending" in out
    assert "Task done" not in out


def test_list_filter_done(tmp_store, capsys):
    from todo import cmd_add, cmd_done, cmd_list
    cmd_add(make_args(description="Task pending"))
    cmd_add(make_args(description="Task done"))
    cmd_done(make_args(id=2))
    capsys.readouterr()
    cmd_list(make_args(status="done"))
    out = capsys.readouterr().out
    assert "Task done" in out
    assert "Task pending" not in out


def test_complete_task(tmp_store, capsys):
    from todo import cmd_add, cmd_done
    cmd_add(make_args(description="Finish report"))
    cmd_done(make_args(id=1))
    tasks = load_tasks(tmp_store)
    assert tasks[0]["status"] == "done"
    out = capsys.readouterr().out
    assert "marked as done" in out


def test_complete_task_invalid_id(tmp_store, capsys):
    from todo import cmd_done
    cmd_done(make_args(id=99))
    out = capsys.readouterr().out
    assert "Error" in out
    assert "not found" in out


def test_delete_task(tmp_store, capsys):
    from todo import cmd_add, cmd_delete
    cmd_add(make_args(description="Temp task"))
    cmd_delete(make_args(id=1))
    tasks = load_tasks(tmp_store)
    assert len(tasks) == 0
    out = capsys.readouterr().out
    assert "Deleted" in out


def test_delete_task_invalid_id(tmp_store, capsys):
    from todo import cmd_delete
    cmd_delete(make_args(id=42))
    out = capsys.readouterr().out
    assert "Error" in out
    assert "not found" in out


def test_next_id_empty():
    assert next_id([]) == 1


def test_next_id_with_tasks():
    tasks = [{"id": 1}, {"id": 3}, {"id": 2}]
    assert next_id(tasks) == 4
