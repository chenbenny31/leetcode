# 01 · FIFO CPU Scheduler (ByteDance, Medium) — completion heap
# adapted from `select/py/extend/10-heap/09-first-fit-scheduler.py`
# cpu[i] is node i’s capacity. Each task is [cpu_need, earliest_start, duration].
# Return actual starts in input order. A waiting head blocks all later tasks.
#
# clarify:
# FIFO -> assume arrival time then input idx, times >= 0, duration > 0
# placement -> assume first fitting node, sharing allowed, no splitting
# impossible task -> assume every task fits on an idle node
# ties -> release all completions before placing, C++ long long for times

import heapq


# core idea: process in FIFO order, jump to the next finish only if the head waits.
# T: O(t * (n + log t)), S: O(n + t)
def schedule(cpu, tasks):
    free = cpu[:]
    order = []
    for i in range(len(tasks)):
        order.append((tasks[i][1], i))
    order.sort()

    starts = [0] * len(tasks)
    # busy holds (finish, node, CPUs to release)
    busy = []
    now = 0
    for arrival, i in order:
        need, _, duration = tasks[i]
        now = max(now, arrival)
        while True:
            while busy and busy[0][0] <= now:
                _, node, count = heapq.heappop(busy)
                free[node] += count

            node = 0
            while node < len(cpu) and free[node] < need:
                node += 1
            if node < len(cpu):
                break
            now = busy[0][0]

        starts[i] = now
        free[node] -= need
        heapq.heappush(busy, (now + duration, node, need))
    return starts


def test(label, cpu, tasks, want):
    ok = schedule(cpu, tasks) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [1], [], [])
    test("blocked", [4], [[3, 0, 5], [4, 1, 2], [1, 2, 1]], [0, 5, 7])
    test("tie", [2], [[1, 0, 2], [1, 0, 2], [2, 2, 1]], [0, 0, 2])
    test("order", [4, 4, 3, 3], [[4, 3, 1], [4, 0, 6], [4, 1, 4]], [5, 0, 1])
    test("first-fit", [4, 3], [[3, 0, 4], [4, 0, 2]], [0, 4])


main()

# follow-up:
# 1. many nodes -> segment tree of max free CPUs, descend left first
# 2. pooled CPUs -> replace free array with a single counter
# 3. backfill -> reserve the head’s earliest slot before admitting smaller jobs
