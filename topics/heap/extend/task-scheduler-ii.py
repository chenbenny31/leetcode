# problem:
# LC 2365 Task Scheduler II
# Find earliest completion day for tasks in fixed order

# clarify:
# cooldown -> minimum intervening days for equal tasks

# design:
# map task -> next allowed day


# T: O(n), S: O(n)
def task_scheduler_fixed_order(tasks, space):
    # next_day[task] = first day this task may run again
    next_day = {}
    day = 0
    for task in tasks:
        day += 1
        if task in next_day:
            day = max(day, next_day[task])
        next_day[task] = day + space + 1
    return day


def test(label, tasks, space, want):
    ok = task_scheduler_fixed_order(tasks, space) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("cooldown", [1, 1], 2, 4)
    test("distinct", [1, 2], 3, 2)


main()


# follow-up:
# 1. variable cooldown -> store the next day by task type
# 2. related problem -> heap/must/task-scheduler.py
