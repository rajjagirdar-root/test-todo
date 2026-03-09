# Tickets

## T-001: Project setup
**Status:** Todo
**Priority:** High

Set up the base project structure:
- [ ] Create `requirements.txt` with dependencies (`pytest`)
- [ ] Create `todo.py` with CLI argument parsing using `argparse`
- [ ] Create `todo_store.py` for JSON-based task storage

---

## T-002: Add task
**Status:** Todo
**Priority:** High

Implement the `add` command:
- [ ] Accept a task description string
- [ ] Assign an auto-incrementing integer ID
- [ ] Save task with fields: `id`, `description`, `status` ("pending"), `created_at`
- [ ] Print confirmation with the new task ID

---

## T-003: List tasks
**Status:** Todo
**Priority:** High

Implement the `list` command:
- [ ] Display all tasks in a formatted table (ID, status, description)
- [ ] Support `--status` flag to filter by `pending` or `done`
- [ ] Show a message when no tasks exist

---

## T-004: Complete task
**Status:** Todo
**Priority:** High

Implement the `done` command:
- [ ] Accept a task ID
- [ ] Mark the task's status as "done"
- [ ] Print confirmation
- [ ] Show error if task ID not found

---

## T-005: Delete task
**Status:** Todo
**Priority:** Medium

Implement the `delete` command:
- [ ] Accept a task ID
- [ ] Remove the task from storage
- [ ] Print confirmation
- [ ] Show error if task ID not found

---

## T-006: Unit tests
**Status:** Todo
**Priority:** Medium

Write tests covering:
- [ ] Adding a task
- [ ] Listing tasks (all, filtered)
- [ ] Completing a task
- [ ] Deleting a task
- [ ] Error cases (invalid ID, empty list)
