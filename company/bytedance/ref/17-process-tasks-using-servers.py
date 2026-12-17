# 17 · Process Tasks Using Servers (LC 1882, Medium) — two heaps
# Task i arrives at second i and runs for tasks[i] seconds. Return the server
# assigned to each task in arrival order.
#
# clarify:
# priority -> free server with lowest weight, then lowest index
# no free server -> wait for the next finish, release all ties before assigning
# time -> use long long in C++ for accumulated durations

import heapq


# T: O(n + m log n), S: O(n)  # n servers, m tasks
# core idea: free servers compete by weight, busy servers by finish time.
def assign_tasks(servers, tasks):
    free = []  # (weight, server)
    for i in range(len(servers)):
        free.append((servers[i], i))
    heapq.heapify(free)
    busy = []  # (finish, server)
    now = 0
    out = []
    for arrv in range(len(tasks)):
        dur = tasks[arrv]

        # 1. Wait for the task and at least one available server.
        now = max(now, arrv)
        if not free:
            now = max(now, busy[0][0])

        # 2. Release every tie before comparing weights.
        while busy and busy[0][0] <= now:
            _, server = heapq.heappop(busy)
            heapq.heappush(free, (servers[server], server))

        # 3. Assign the lightest available server.
        _, server = heapq.heappop(free)
        heapq.heappush(busy, (now + dur, server))
        out.append(server)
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


# T: O(n + m log n), S: O(n)
# core idea: only the finish time changes. Free all tied servers before choosing.
def assign_by_speed(servers, tasks, speeds):
    free = []  # (weight, server)
    for i in range(len(servers)):
        free.append((servers[i], i))
    heapq.heapify(free)
    busy = []  # (finish, server)
    now = 0
    out = []
    for arrv in range(len(tasks)):
        work = tasks[arrv]

        # 1. Wait for the task and at least one available server.
        now = max(now, arrv)
        if not free:
            now = max(now, busy[0][0])

        # 2. Release every tie before comparing weights.
        while busy and busy[0][0] <= now:
            _, server = heapq.heappop(busy)
            heapq.heappush(free, (servers[server], server))

        # 3. Assign the lightest available server.
        _, server = heapq.heappop(free)
        speed = speeds[server]
        dur = (work + speed - 1) // speed
        heapq.heappush(busy, (now + dur, server))
        out.append(server)
    return out
