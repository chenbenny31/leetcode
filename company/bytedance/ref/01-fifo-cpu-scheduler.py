# 01 · FIFO CPU Scheduler (ByteDance, Medium) — completion heap
# adapted from `select/py/extend/10-heap/09-first-fit-scheduler.py`
# cpu[i] is node i’s capacity. Each task is [cpu_need, earliest_start, duration].
# Return actual starts in input order. A waiting head blocks all later tasks.
#
# clarify:
# FIFO -> arrival then input index, nonnegative times, positive need and duration
# placement -> assume first fitting node, sharing allowed, no splitting
# guarantee -> every task fits on at least one idle node
# ties -> release all completions before placing, C++ long long for times

import heapq


def first_fit(free, need):
    for node in range(len(free)):
        if free[node] >= need:
            return node
    return -1


# T: O(tn + t log t), S: O(n + t)  # n nodes, t tasks
# core idea: process in FIFO order, jump to the next finish only if the head waits.
def schedule(cpu, tasks):
    free = cpu[:]
    order = []  # (arrival, task id) breaks ties by input order
    for i in range(len(tasks)):
        arrv = tasks[i][1]
        order.append((arrv, i))
    order.sort()

    starts = [0] * len(tasks)
    busy = []  # (finish, node, CPUs to release)
    head = 0
    now = 0
    while head < len(order):
        arrv, task = order[head]
        need, _, dur = tasks[task]
        now = max(now, arrv)

        # 1. Release all completions through now, one per iteration.
        if busy and busy[0][0] <= now:
            _, node, cpus = heapq.heappop(busy)
            free[node] += cpus
            continue

        # 2. If the head cannot fit, wait and retry it.
        node = first_fit(free, need)
        if node == -1:
            now, node, cpus = heapq.heappop(busy)
            free[node] += cpus
            continue

        # 3. Reserve CPUs before advancing the queue.
        starts[task] = now
        free[node] -= need
        heapq.heappush(busy, (now + dur, node, need))
        head += 1
    return starts


def test(label, cpu, tasks, want):
    ok = schedule(cpu, tasks) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("wait-twice", [4], [[2, 0, 3], [2, 0, 5], [4, 1, 1]], [0, 0, 5])
    test("empty", [1], [], [])
    test("blocked", [4], [[3, 0, 5], [4, 1, 2], [1, 2, 1]], [0, 5, 7])
    test("tie", [2], [[1, 0, 2], [1, 0, 2], [2, 2, 1]], [0, 0, 2])
    test("order", [4, 4, 3, 3], [[4, 3, 1], [4, 0, 6], [4, 1, 4]], [5, 0, 1])
    test("first-fit", [4, 3], [[3, 0, 4], [4, 0, 2]], [0, 4])


main()


# ==================== follow-up 1 ====================
# Many nodes: replace the linear first-fit scan with a max segment tree.
# For free = [2, 4, 6] and need = 3, choose node 1 even though node 2 has more.


# O(log n): skip the left half only when no node in it can fit the task.
def seg_tree_fit(tree, base, need):
    if tree[1] < need:
        return -1
    pos = 1
    while pos < base:
        pos *= 2
        if tree[pos] < need:
            pos += 1
    return pos - base


# T: O(n + t log(n + t)), S: O(n + t)
# core idea: each subtree stores the most free CPUs on any one node in its range.
def schedule_segment_tree(cpu, tasks):
    # Build in O(n). Leaves start at base, with unused leaves padded on the right.
    base = 1
    while base < len(cpu):
        base *= 2
    tree = [0] * (2 * base)
    for i in range(len(cpu)):
        tree[base + i] = cpu[i]
    for pos in range(base - 1, 0, -1):
        tree[pos] = max(tree[2 * pos], tree[2 * pos + 1])

    # Point update in O(log n): reserve with a negative delta, release with positive.
    def update(node, delta):
        pos = base + node
        tree[pos] += delta
        while pos > 1:
            pos //= 2
            tree[pos] = max(tree[2 * pos], tree[2 * pos + 1])

    order = []  # (arrival, task id) breaks ties by input order
    for i in range(len(tasks)):
        arrv = tasks[i][1]
        order.append((arrv, i))
    order.sort()

    starts = [0] * len(tasks)
    busy = []  # (finish, node, CPUs to release)
    head = 0
    now = 0
    while head < len(order):
        arrv, task = order[head]
        need, _, dur = tasks[task]
        now = max(now, arrv)

        # 1. Release all completions through now, one per iteration.
        if busy and busy[0][0] <= now:
            _, node, cpus = heapq.heappop(busy)
            update(node, cpus)
            continue

        # 2. If the head cannot fit, wait and retry it.
        node = seg_tree_fit(tree, base, need)
        if node == -1:
            now, node, cpus = heapq.heappop(busy)
            update(node, cpus)
            continue

        # 3. Reserve CPUs before advancing the queue.
        starts[task] = now
        update(node, -need)
        heapq.heappush(busy, (now + dur, node, need))
        head += 1
    return starts


# ==================== follow-up 2 ====================
# Pooled CPUs. A task can use multiple nodes and fits in the total capacity.


# T: O(n + t log t), S: O(t)
# core idea: when the head cannot fit, pop the next finish and retry the same task.
def schedule_pooled(cpu, tasks):
    free = sum(cpu)
    order = []  # (arrival, task id) breaks ties by input order
    for i in range(len(tasks)):
        arrv = tasks[i][1]
        order.append((arrv, i))
    order.sort()

    starts = [0] * len(tasks)
    busy = []  # (finish, CPUs to release)
    head = 0
    now = 0
    while head < len(order):
        arrv, task = order[head]
        need, _, dur = tasks[task]
        now = max(now, arrv)

        # Release finished work, or wait for more CPUs if the head is blocked.
        if busy and (busy[0][0] <= now or free < need):
            end, cpus = heapq.heappop(busy)
            now = max(now, end)
            free += cpus
            continue

        starts[task] = now
        free -= need
        heapq.heappush(busy, (now + dur, need))
        head += 1
    return starts


# follow-up:
# 3. backfill -> reserve the head’s earliest slot before admitting smaller jobs
