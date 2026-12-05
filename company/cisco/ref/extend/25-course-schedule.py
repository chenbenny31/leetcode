# 25 · Course Schedule (extends must/10 and must/11, Medium) — LC 207, Kahn
# copy of `select/py/08-graphs/02-course-schedule.py`
# LC 207 Course Schedule (Medium) — Kahn's topological sort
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

# follow-up:
# 1. return an order (LC 210) -> append cur when popped; [] if fewer than n taken
# 2. DFS instead -> three colors; reaching a gray node means a cycle
# 3. min semesters (LC 1136) -> BFS by layers, count the layers
# 4. min total time (LC 2050) -> along the topological order, finish = max of prereqs
