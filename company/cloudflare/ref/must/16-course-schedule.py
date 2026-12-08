# 16 · Course Schedule (Cloudflare phone screen 2025-12, the coded Medium) — LC 207
# n courses 0..n-1; prereq [a, b] means take b before a. Can every course be finished?
#
# clarify:
# duplicate pairs -> counted twice in indeg and listed twice in graph, still correct
# self prereq [a, a] -> a cycle, so false
# no prereqs -> true

from collections import deque


# core idea: Kahn: start from the courses with no prereqs; taking one lowers the count of
# the courses that need it; a course never reaching 0 is on a cycle
# T: O(V + E), S: O(V + E)
def can_finish(n, prereqs):
    # graph[pre] = courses that need pre first
    graph = [[] for _ in range(n)]
    # indeg[course] = prereqs of course not taken yet
    indeg = [0] * n
    for course, pre in prereqs:
        graph[pre].append(course)
        indeg[course] += 1

    # courses whose prereqs are all taken
    q = deque()
    for course in range(n):
        if indeg[course] == 0:
            q.append(course)
    taken = 0
    while q:
        cur = q.popleft()
        taken += 1
        for next_course in graph[cur]:
            indeg[next_course] -= 1
            if indeg[next_course] == 0:
                q.append(next_course)
    return taken == n


# ==================== follow-up 1 ====================
# return an order (LC 210) -> append each course when popped; [] if a cycle is left

# T: O(V + E), S: O(V + E)
def find_order(n, prereqs):
    graph = [[] for _ in range(n)]
    indeg = [0] * n
    for course, pre in prereqs:
        graph[pre].append(course)
        indeg[course] += 1

    q = deque()
    for course in range(n):
        if indeg[course] == 0:
            q.append(course)
    order = []
    while q:
        cur = q.popleft()
        order.append(cur)
        for next_course in graph[cur]:
            indeg[next_course] -= 1
            if indeg[next_course] == 0:
                q.append(next_course)
    if len(order) < n:
        return []
    return order


# ==================== tests ====================


def test(label, n, prereqs, want):
    ok = can_finish(n, prereqs) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("no-prereqs", 1, [], True)
    test("chain", 2, [[1, 0]], True)
    test("two-cycle", 2, [[1, 0], [0, 1]], False)
    test("self-loop", 1, [[0, 0]], False)
    test("diamond", 4, [[1, 0], [2, 0], [3, 1], [3, 2]], True)
    test("duplicate-pair", 2, [[1, 0], [1, 0]], True)
    test("cycle-after-start", 3, [[1, 0], [2, 1], [1, 2]], False)


main()
