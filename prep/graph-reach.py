"""
edges = list of (u, v), with direction u -> v; ids are ints
return reachable node from start in any order

clarify:
    start itself -> count as reachable
    cycles, self loop, dup edges -> allowed
    nodes ids -> 0..n-1
    any order
"""

from collections import defaultdict

# core idea: adj-dict, DFS with stack from start, mark node on push
# T: O(V+E), S: O(V+E)
def reachable(edges, start):
    graph = defaultdict(list)  # graph[u] = nodes v with edge u->v
    for u, v in edges:
        graph[u].append(v)

    result = []
    visited = {start}
    pending = [start]
    while pending:
        cur = pending.pop()
        result.append(cur)
        for nxt in graph[cur]:
            if nxt in visited:
                continue
            visited.add(nxt)
            pending.append(nxt)
    return result

def test(label, edges, start, want):
    ok = sorted(reachable(edges, start)) == sorted(want)
    print(label, "PASS" if ok else "FAIL")

def main():
    test("no-edges", [], 1, [1])
    test("chain", [(1, 2), (2, 3)], 1, [1, 2, 3])
    test("direction", [(1, 2)], 2, [2])
    test("not-in-graph", [(1, 2)], 9, [9])
    test("cycle+self-loop+dup-edge", [(1, 2), (2, 1), (2, 1), (2, 2)], 1, [1, 2])

main()
