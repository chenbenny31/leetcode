"""
clarify:
    dup pairs -> still correct
    self-loop -> a cycle -> False
    no prereqs -> True
"""

from collections import deque

# Kahn's starts from indeg=0 nodes, BFS traversal and lower indeg, enqueue indeg=0 nodes
# T: O(V+E), S: O(V+E)
def can_finish(n, prereqs):
    graph = [[] for _ in range(n)]  # graph[pre] = courses need pre
    indeg = [0] * n
    for cur, pre in prereqs:
        graph[pre].append(cur)
        indeg[cur] += 1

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
