# 04 · All Paths From Source Lead to Destination (TikTok Infra round 3,
# 1point3acres 1194630, 2026-10) — LC 1059
# Directed graph with n nodes, edges [a, b]; may have cycles and self-loops. Return
# True iff every path from source ends at destination: every dead end reachable from
# source is destination, and no cycle is reachable (a cycle = a path that never ends).
#
# clarify:
# destination has outgoing edges -> paths keep going past it -> False
# source == destination with no edges -> True
# deep paths -> use the iterative follow-up to avoid Python's recursion limit


# T: O(V + E), S: O(V + E)
# core idea: a node is safe only after every outgoing path is proven safe.
def leads_to_destination(n, edges, source, destination):
    # graph[u] = nodes reachable in one step from u
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)

    color = [0] * n  # 0 = unseen, 1 = on path, 2 = safe

    def dfs(cur):
        if color[cur] == 1:
            return False
        if color[cur] == 2:
            return True
        if not graph[cur]:
            return cur == destination

        color[cur] = 1  # enter
        for nxt in graph[cur]:
            if not dfs(nxt):
                return False
        color[cur] = 2  # every child is safe
        return True

    return dfs(source)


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


# ==================== follow-up 1 ====================
# Deep paths -> use a stack to hold the current DFS path.


# T: O(V + E), S: O(V + E)
# core idea: peek at the current node, push one child, pop when finished.
def leads_to_destination_iterative(n, edges, source, destination):
    # graph[u] holds untried neighbors. The input edges stay unchanged.
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)

    color = [0] * n  # 0 = unseen, 1 = on path, 2 = safe
    stk = [source]
    while stk:
        cur = stk[-1]

        # 1. Check for a dead end only on the first visit.
        if color[cur] == 0:
            if not graph[cur] and cur != destination:
                return False
            color[cur] = 1

        # 2. All outgoing edges have been checked. Backtrack.
        if not graph[cur]:
            color[cur] = 2
            stk.pop()
            continue

        # 3. Explore one edge, keeping cur on the path.
        nxt = graph[cur].pop()
        if color[nxt] == 1:
            return False
        if color[nxt] == 2:
            continue

        stk.append(nxt)
    return True


# ==================== follow-up 2 ====================
# Return [] on success. A failure path ends at a wrong sink or repeats a node.


# T: O(V + E), S: O(V + E)
# core idea: the stack already holds the path. Append the repeated node for a cycle.
def bad_path(n, edges, source, destination):
    # graph[u] holds untried neighbors.
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)

    color = [0] * n  # 0 = unseen, 1 = on path, 2 = safe
    stk = [source]
    while stk:
        cur = stk[-1]

        # 1. Check for a dead end only on the first visit.
        if color[cur] == 0:
            if not graph[cur] and cur != destination:
                return stk
            color[cur] = 1

        # 2. All outgoing edges have been checked. Backtrack.
        if not graph[cur]:
            color[cur] = 2
            stk.pop()
            continue

        # 3. Explore one edge, keeping cur on the path.
        nxt = graph[cur].pop()
        if color[nxt] == 1:
            stk.append(nxt)
            return stk
        if color[nxt] == 2:
            continue

        stk.append(nxt)
    return []
