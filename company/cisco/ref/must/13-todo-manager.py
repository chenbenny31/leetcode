# 13 · Todo Task Manager Operations (Cisco onsite, Medium) — dict + CRUD
# CREATE id title starts new. READ id returns id|title|status. UPDATE_TITLE and
# UPDATE_STATUS take id and the new field. DELETE takes id. Return one str per op.
# Successful writes return OK. Errors are EXISTS, NOT_FOUND or INVALID_STATUS.
#
# clarify:
# ids -> nonnegative decimal integers, normalize leading zeros, reuse after delete
# missing id and invalid status -> assume NOT_FOUND takes priority
# transitions -> any of new, pending, resolved, no mutation on error
# inputs -> valid operation names and arity, titles have no pipe
# class API -> create also supports generated ids, missing get raises KeyError

VALID_STATUSES = ("new", "pending", "resolved")


class Task:
    def __init__(self, task_id, title, status):
        self.task_id = task_id
        self.title = title
        self.status = status


class TodoManager:
    # tasks[task_id] = live Task
    def __init__(self):
        self.tasks = {}
        self.next_id = 1

    def _check_status(self, status):
        if status not in VALID_STATUSES:
            raise ValueError("invalid status: " + str(status))

    def _find(self, task_id):
        if task_id not in self.tasks:
            raise KeyError(task_id)
        return self.tasks[task_id]

    # T: O(1) amortized CRUD, O(n log n) for list_tasks
    def create(self, title, status="new"):
        self._check_status(status)
        while self.next_id in self.tasks:
            self.next_id += 1
        task_id = self.next_id
        self.next_id += 1
        self.tasks[task_id] = Task(task_id, title, status)
        return task_id

    def get(self, task_id):
        return self._find(task_id)

    def update(self, task_id, title=None, status=None):
        task = self._find(task_id)
        # validate before changing anything, so a bad call leaves the task as it was
        if status is not None:
            self._check_status(status)
        if title is not None:
            task.title = title
        if status is not None:
            task.status = status
        return task

    def delete(self, task_id):
        self._find(task_id)
        del self.tasks[task_id]

    def list_tasks(self, status=None):
        if status is not None:
            self._check_status(status)
        result = []
        for task_id in sorted(self.tasks):
            task = self.tasks[task_id]
            if status is None or task.status == status:
                result.append(task)
        return result

    def apply(self, op):
        action = op[0]
        task_id = int(op[1])
        if action == "CREATE":
            if task_id in self.tasks:
                return "EXISTS"
            self.tasks[task_id] = Task(task_id, op[2], "new")
            return "OK"

        if task_id not in self.tasks:
            return "NOT_FOUND"
        task = self.tasks[task_id]
        if action == "READ":
            return f"{task_id}|{task.title}|{task.status}"
        if action == "UPDATE_TITLE":
            self.update(task_id, title=op[2])

        elif action == "UPDATE_STATUS":
            if op[2] not in VALID_STATUSES:
                return "INVALID_STATUS"
            self.update(task_id, status=op[2])

        elif action == "DELETE":
            self.delete(task_id)
        return "OK"


# core idea: use one manager per batch and validate before touching a task.
# T: O(num of operations + output chars), S: O(live tasks) besides output
def manageTasks(operations):
    todo = TodoManager()
    res = []
    for op in operations:
        res.append(todo.apply(op))
    return res


def test(label, operations, want):
    ok = manageTasks(operations) == want
    print(label, "PASS" if ok else "FAIL")


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def raises(error, func, *args):
    try:
        func(*args)
    except error:
        return True
    return False


def main():
    ops = [["CREATE", "0", "go"], ["CREATE", "00", "x"], ["READ", "0"]]
    test("exists", ops, ["OK", "EXISTS", "0|go|new"])
    ops = [["CREATE", "3", "a"], ["UPDATE_TITLE", "3", "b c"],
           ["UPDATE_STATUS", "3", "pending"], ["READ", "3"]]
    test("edit", ops, ["OK", "OK", "OK", "3|b c|pending"])
    ops = [["CREATE", "2", "a"], ["UPDATE_STATUS", "2", "resolved"],
           ["UPDATE_STATUS", "2", "bad"], ["READ", "2"]]
    test("unchanged", ops, ["OK", "OK", "INVALID_STATUS", "2|a|resolved"])
    ops = [["CREATE", "4", "a"], ["DELETE", "4"], ["READ", "4"], ["CREATE", "4", "b"]]
    test("reuse", ops, ["OK", "OK", "NOT_FOUND", "OK"])
    ops = [["DELETE", "1"], ["UPDATE_TITLE", "1", "b"], ["UPDATE_STATUS", "1", "bad"]]
    test("missing", ops, ["NOT_FOUND", "NOT_FOUND", "NOT_FOUND"])

    todo = TodoManager()
    first = todo.create("write tests")
    second = todo.create("fix flaky test", "pending")
    check("create-default-new", todo.get(first).status == "new")

    todo.update(first, status="resolved")
    check("update-status", todo.get(first).status == "resolved")
    check("bad-status-rejected", raises(ValueError, todo.update, second, None, "done"))
    check("bad-update-no-change", todo.get(second).status == "pending")

    check("filter-by-status", [t.task_id for t in todo.list_tasks("pending")] == [second])
    todo.delete(first)
    check("deleted-gone", raises(KeyError, todo.get, first))
    check("unknown-id", raises(KeyError, todo.delete, 99))
    check("ids-not-reused", todo.create("next") == 3)


main()

# follow-up:
# 1. ordered transitions -> check a dict of legal next statuses before updating
# 2. persistence -> store tasks in SQLite with id as primary key
# 3. concurrent operations -> lock the whole lookup and mutation
# 4. pytest -> fixture for a fresh manager, parametrize invalid updates
