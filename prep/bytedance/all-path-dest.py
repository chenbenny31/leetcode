"""
digraph, n nodes, edges [a, b], may cycle or self-loop
return True iff every path from src ends at dest, no cycle

clarify:
    src == dest -> True
"""

# recur, T: O(V + E), S: O(V + E)
def leads_to_destination(n, edges, src, dst):
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
    color = [0] * n  # 0=not-seen, 1=on-path, 2=visited

    def dfs(cur):
        if color[cur] == 1:
            return False
        if color[cur] == 2:
            return True
        if not graph[cur]:
            return cur == dst

        color[cur] = 1
        for nxt in graph[cur]:
            if not dfs(nxt):
                return False
        color[cur] = 2
        return True

    return dfs(src)

def test(label, n, edges, source, destination, want):
    got = leads_to_destination(n, edges, source, destination)
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("already-there", 1, [], 0, 0, True)
    test("past-destination", 2, [[0, 1]], 0, 0, False)
    test("unreachable-cycle", 3, [[0, 1], [2, 2]], 0, 1, True)
    test("dead-end", 3, [[0, 1], [0, 2]], 0, 2, False)
    test("diamond", 4, [[0, 1], [0, 2], [1, 3], [2, 3]], 0, 3, True)
    test("cycle", 3, [[0, 1], [1, 1], [1, 2]], 0, 2, False)


main()

# iter, T: O(V + E), S: O(V + E)
def leads_to_destination_iter(n, edges, src, dst):
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)

    parent = [-1] * n
    color = [0] * n  # 0=unseen, 1=onpath, 2=visited
    stk = [src]
    while stk:
        cur = stk[-1]
        if color[cur] == 0:
            if not graph[cur] and cur != dst:
                return False
            color[cur] = 1

        if not graph[cur]:  # reach leaf
            color[cur] = 2
            stk.pop()
            continue

        nxt = graph[cur].pop()
        if color[nxt] == 1:  # check nxt first
            return False
        if color[nxt] == 2:
            continue
        stk.append(nxt)
    return True
