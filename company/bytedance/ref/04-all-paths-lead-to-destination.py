# 04 · All Paths From Source Lead to Destination (TikTok Infra round 3,
# 1point3acres 1194630, 2026-10) — LC 1059
# Directed graph with n nodes, edges [a, b]; may have cycles and self-loops. Return
# True iff every path from source ends at destination: every dead end reachable from
# source is destination, and no cycle is reachable (a cycle = a path that never ends).
#
# clarify:
# destination has outgoing edges -> paths keep going past it -> False
# source == destination with no edges -> True
# core idea: three-color DFS; gray = on the current path (a cycle), black = proven good.


# Each node is finished once. T: O(V + E), S: O(V + E).
def leads_to_destination(n, edges, source, destination):
    # graph[u] = nodes u has an edge to
    graph = [[] for _ in range(n)]
    for a, b in edges:
        graph[a].append(b)
    # color[u]: 0 = not seen, 1 = on the current path, 2 = every path from u is good
    color = [0] * n

    def dfs(cur):
        if color[cur] == 1:
            return False
        if color[cur] == 2:
            return True
        if len(graph[cur]) == 0:
            return cur == destination
        color[cur] = 1
        for nxt in graph[cur]:
            if not dfs(nxt):
                return False
        color[cur] = 2
        return True

    return dfs(source)


def test(label, n, edges, source, destination, want):
    got = leads_to_destination(n, edges, source, destination)
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("dead-end", 3, [[0, 1], [0, 2]], 0, 2, False)
    test("diamond", 4, [[0, 1], [0, 2], [1, 3], [2, 3]], 0, 3, True)
    test("cycle", 3, [[0, 1], [1, 1], [1, 2]], 0, 2, False)


main()


# ==================== follow-up 1, 2 ====================
# Return [] on success. A failure path ends at a wrong sink or repeats a node.


# core idea: store the next edge index with each active node. Gray means on stack.
# T: O(V + E), S: O(V + E)
def bad_path(n, edges, source, destination):
    graph = [[] for _ in range(n)]
    for a, b in edges:
        graph[a].append(b)
    color = [0] * n
    stack = [(source, 0)]
    color[source] = 1
    while stack:
        cur, i = stack[-1]
        if not graph[cur] and cur != destination:
            break
        if i == len(graph[cur]):
            color[cur] = 2
            stack.pop()
            continue
        nxt = graph[cur][i]
        stack[-1] = (cur, i + 1)
        if color[nxt] == 1:
            stack.append((nxt, 0))
            break
        if color[nxt] == 0:
            color[nxt] = 1
            stack.append((nxt, 0))

    path = []
    for node, _ in stack:
        path.append(node)
    return path
