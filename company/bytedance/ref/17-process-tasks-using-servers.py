# 17 · Process Tasks Using Servers (LC 1882; recommended for ByteDance infra, not a
# reported question). servers[s] = weight of server s; task t arrives at second t and
# needs tasks[t] seconds. A task goes to the free server with the smallest weight,
# then smallest index. If none is free, it waits for the earliest server to free up
# (ties again by weight, then index), and tasks are assigned in arrival order.
# Return the server index used by each task.
# core idea: a heap of free (weight, idx) and a heap of busy (free time, weight, idx).

import heapq


# Each server enters and leaves the heaps once per task. T: O((n + m) log n), S: O(n).
def assign_tasks(servers, tasks):
    free = []
    for idx in range(len(servers)):
        free.append((servers[idx], idx))
    heapq.heapify(free)
    # busy = (time it frees up, weight, idx)
    busy = []
    out = []
    now = 0
    for task in range(len(tasks)):
        now = max(now, task)
        if len(free) == 0:
            # nobody is free: jump to the moment the first server finishes
            now = max(now, busy[0][0])
        while len(busy) > 0 and busy[0][0] <= now:
            done = heapq.heappop(busy)
            heapq.heappush(free, (done[1], done[2]))
        weight, idx = heapq.heappop(free)
        heapq.heappush(busy, (now + tasks[task], weight, idx))
        out.append(idx)
    return out


def test(label, servers, tasks, want):
    print(label, "PASS" if assign_tasks(servers, tasks) == want else "FAIL")


def main():
    test("lc-example-1", [3, 3, 2], [1, 2, 3, 2, 1, 2], [2, 2, 0, 2, 1, 2])
    test("lc-example-2", [5, 1, 4, 3, 2], [2, 1, 2, 4, 5, 2, 1], [1, 4, 1, 4, 1, 3, 2])


main()


# ==================== follow-up 1 ====================
# Positive integer work and speeds. Round runtime up to the next whole second.
# The placement priority remains (weight, server id).


# core idea: only the finish time changes. Free all tied servers before choosing.
# T: O((n + m) log(n + 1)), S: O(n) excluding output
def assign_by_speed(servers, tasks, speeds):
    free = []
    for i, weight in enumerate(servers):
        free.append((weight, i))
    heapq.heapify(free)
    busy = []
    now = 0
    out = []
    for arrival, work in enumerate(tasks):
        now = max(now, arrival)
        if not free:
            now = max(now, busy[0][0])
        while busy and busy[0][0] <= now:
            _, idx = heapq.heappop(busy)
            heapq.heappush(free, (servers[idx], idx))
        _, idx = heapq.heappop(free)
        duration = (work + speeds[idx] - 1) // speeds[idx]
        heapq.heappush(busy, (now + duration, idx))
        out.append(idx)
    return out
