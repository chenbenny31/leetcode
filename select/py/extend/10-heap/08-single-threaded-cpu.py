# LC 1834 Single-Threaded CPU (Medium) — sort by arrival + min-heap simulation
# tasks[i] = [enqueue_time, processing_time]. When idle, the CPU starts the available
# task with the shortest processing time (ties: smaller index). Return the run order.
#
# clarify:
# preemption -> none, a started task runs to the end
# nothing available -> the CPU waits for the next arrival
# tie on processing time -> smaller index
# time range -> sums pass 2^31: C++ long long

import heapq


# core idea: walk tasks in arrival order; push all that arrived, run the heap top, jump
# the clock when nothing is waiting
# T: O(n log n), S: O(n)
def get_order(tasks):
    n = len(tasks)
    # [enqueue_time, processing_time, task id], sorted by arrival
    jobs = []
    for i in range(n):
        jobs.append([tasks[i][0], tasks[i][1], i])
    jobs.sort()
    # (processing_time, task id) of arrived tasks; shortest, then smallest id on top
    ready = []
    order = []
    time = 0
    nxt = 0
    while len(order) < n:
        # idle: jump to the next arrival instead of ticking
        if not ready and time < jobs[nxt][0]:
            time = jobs[nxt][0]
        while nxt < n and jobs[nxt][0] <= time:
            heapq.heappush(ready, (jobs[nxt][1], jobs[nxt][2]))
            nxt += 1
        proc, task_id = heapq.heappop(ready)
        time += proc
        order.append(task_id)
    return order


# ==================== follow-up 1 ====================
# k servers (LC 1882) -> heap of free (weight, server) + heap of busy (free time, ..)


# task j arrives at second j and runs tasks[j] seconds on the free server of smallest
# (weight, index). T: O((n + m) log n) for n servers, m tasks; S: O(n + m)
def assign_tasks(servers, tasks):
    free = []
    for i in range(len(servers)):
        heapq.heappush(free, (servers[i], i))
    # (free time, weight, server), earliest release first
    busy = []
    result = []
    time = 0
    for j in range(len(tasks)):
        time = max(time, j)
        # every server is busy: wait for the first release
        if not free and busy[0][0] > time:
            time = busy[0][0]
        while busy and busy[0][0] <= time:
            _, weight, server = heapq.heappop(busy)
            heapq.heappush(free, (weight, server))
        weight, server = heapq.heappop(free)
        result.append(server)
        heapq.heappush(busy, (time + tasks[j], weight, server))
    return result


# ==================== tests ====================


def test(label, tasks, want):
    ok = get_order(tasks) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("shortest-first", [[0, 5], [1, 2], [1, 1]], [0, 2, 1])
    test("tie-by-index", [[0, 3], [0, 1], [0, 1]], [1, 2, 0])
    test("idle-gap", [[10, 1], [0, 2]], [1, 0])
    test("big-times", [[0, 1000000000], [0, 1000000000], [1, 1]], [0, 2, 1])


main()

# follow-up:
# 1. k servers (LC 1882) -> heap of free (weight, server) + heap of busy (free time, ..)
# 2. preemptive (shortest remaining first) -> run to next arrival, push remainder back
# 3. FIFO instead of shortest -> no heap, just walk the jobs in arrival order
