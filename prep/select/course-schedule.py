"""
n courses 0..n-1; prereq [a, b], b -> a
return True if can finish all courses

clarify:
    dup pairs -> allow
    self-loop -> cycle, False
    no prereqs -> True
"""

from collections import deque

# Kahn's start with node with indeg==0, enqueue starts and BFS to enqueue others
# return true if count enqueue ones == n, cycle will never be indeg==0
# T: O(V+E), S: O(V+E)
def can_finish(n, prereqs):
    graph = [[] for _ in range(n)]  # graph[u] = [nodes-u-ptr-to, ]
    indeg = [0] * n
    for a, b in prereqs:
        graph[b].append(a)
        indeg[a] += 1

    q = deque()
    for i in range(n):
        if indeg[i] == 0:
            q.append(i)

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
