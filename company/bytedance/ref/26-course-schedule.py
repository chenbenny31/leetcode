# 26 · Course Schedule (LC 207, Medium) — Topological sort
# Adapted from select/py/must/08-graphs/02-course-schedule.py
# n courses 0..n-1; prereq [a, b] means take b before a. Can every course be finished?
#
# clarify:
# duplicate pairs -> counted twice in indeg and listed twice in graph, still correct
# self prereq [a, a] -> a cycle, so false
# no prereqs -> true

from collections import deque


# core idea: Kahn: start from the courses with no prereqs; taking one lowers the count of
# the courses that need it; a blocked course is in a cycle or depends on one
# T: O(V + E), S: O(V + E)
def can_finish(n, prereqs):
    # graph[b] = courses that need b first
    graph = [[] for _ in range(n)]
    # indeg[a] = prereqs of a not taken yet
    indeg = [0] * n
    for a, b in prereqs:
        graph[b].append(a)
        indeg[a] += 1

    # courses whose prereqs are all taken
    q = deque()
    for c in range(n):
        if indeg[c] == 0:
            q.append(c)
    taken = 0
    while q:
        cur = q.popleft()
        taken += 1
        for nxt in graph[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    return taken == n


# ==================== tests ====================


def test(label, n, prereqs, want):
    ok = can_finish(n, prereqs) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("no-prereqs", 1, [], True)
    test("chain", 2, [[1, 0]], True)
    test("two-cycle", 2, [[1, 0], [0, 1]], False)
    test("disconnected-cycle", 3, [[1, 2], [2, 1]], False)
    test("self-loop", 1, [[0, 0]], False)
    test("diamond", 4, [[1, 0], [2, 0], [3, 1], [3, 2]], True)
    test("duplicate-pair", 2, [[1, 0], [1, 0]], True)
    test("cycle-after-start", 3, [[1, 0], [2, 1], [1, 2]], False)


main()


# ==================== follow-up 1 ====================
# Unlimited parallelism. Return (order, makespan) or ([], -1) on a cycle.


# core idea: a course waits for its latest prerequisite to finish.
# T: O(V + E), S: O(V + E)
def course_plan(durations, prereqs):
    n = len(durations)
    graph = [[] for _ in durations]
    indeg = [0] * n
    for a, b in prereqs:
        graph[b].append(a)
        indeg[a] += 1
    q = deque()
    for i in range(n):
        if indeg[i] == 0:
            q.append(i)
    finish = durations[:]
    order = []
    while q:
        cur = q.popleft()
        order.append(cur)
        for nxt in graph[cur]:
            finish[nxt] = max(finish[nxt], finish[cur] + durations[nxt])
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    if len(order) < n:
        return [], -1
    return order, max(finish, default=0)
