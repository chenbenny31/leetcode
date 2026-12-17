# 26 · Course Schedule (LC 207, Medium) — Topological sort
# Adapted from select/py/must/08-graphs/02-course-schedule.py
# n courses 0..n-1; prereq [a, b] means take b before a. Can every course be finished?
#
# clarify:
# duplicate pairs -> counted twice in indeg and listed twice in graph, still correct
# self prereq [a, a] -> a cycle, so false
# no prereqs -> true

from collections import deque


# T: O(V + E), S: O(V + E)
# core idea: take zero-indegree courses and unlock their dependents.
def can_finish(n, prereqs):
    # graph[prereq] lists the courses that require it.
    graph = [[] for _ in range(n)]
    # indeg[course] counts its unfinished prerequisites.
    indeg = [0] * n
    for course, prereq in prereqs:
        graph[prereq].append(course)
        indeg[course] += 1

    ready = deque()
    for course in range(n):
        if indeg[course] == 0:
            ready.append(course)

    taken = 0
    while ready:
        cur = ready.popleft()
        taken += 1
        for nxt in graph[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                ready.append(nxt)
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


# T: O(V + E), S: O(V + E)
# core idea: a course waits for its latest prerequisite to finish.
def course_plan(durations, prereqs):
    n = len(durations)
    # Each edge points from a prerequisite to a dependent course.
    graph = [[] for _ in range(n)]
    indeg = [0] * n
    for course, prereq in prereqs:
        graph[prereq].append(course)
        indeg[course] += 1
    ready = deque()
    for course in range(n):
        if indeg[course] == 0:
            ready.append(course)

    # Each prerequisite can push the earliest finish time later.
    finish = durations[:]
    makespan = 0
    order = []
    while ready:
        cur = ready.popleft()
        order.append(cur)
        makespan = max(makespan, finish[cur])
        for nxt in graph[cur]:
            earliest_end = finish[cur] + durations[nxt]
            finish[nxt] = max(finish[nxt], earliest_end)
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                ready.append(nxt)
    if len(order) < n:
        return [], -1
    return order, makespan
