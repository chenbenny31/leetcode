# problem:
# LC 1192 Critical Connections in a Network (Hard)
# return every edge of a connected undirected graph whose removal disconnects it

# clarify:
# graph -> connected (given); the DFS starts only at server 0
# parallel edges -> none (given); the parent check would miss them
# output order -> any
# large n -> explicit stack, no recursion

# design:
# Tarjan bridges
# (p, cur) is a bridge when cur's subtree cannot reach p or above


# T: O(V + E), S: O(V + E)
def critical_connections(n, edges):
    graph = [[] for _ in range(n)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    order = [-1] * n
    low = [0] * n
    bridges = []
    timer = 0
    for start in range(n):
        if order[start] != -1:
            continue
        order[start] = timer
        low[start] = timer
        timer += 1
        stack = [(start, -1, iter(graph[start]))]
        while stack:
            cur, parent, neighbors = stack[-1]
            nxt = next(neighbors, None)
            if nxt is None:
                stack.pop()
                if parent != -1:
                    if low[cur] > order[parent]:
                        bridges.append([parent, cur])
                    low[parent] = min(low[parent], low[cur])
            elif nxt != parent:
                if order[nxt] == -1:
                    order[nxt] = timer
                    low[nxt] = timer
                    timer += 1
                    stack.append((nxt, cur, iter(graph[nxt])))
                else:
                    low[cur] = min(low[cur], order[nxt])
    return bridges


def test(label, n, edges, want):
    got = critical_connections(n, edges)
    ok = sorted(got) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("triangle-plus-tail", 4, [[0, 1], [1, 2], [2, 0], [1, 3]], [[1, 3]])
    test("all-in-cycle", 3, [[0, 1], [1, 2], [2, 0]], [])
    test("path", 3, [[0, 1], [1, 2]], [[0, 1], [1, 2]])
    test("single-server", 1, [], [])


main()


# follow-up:
# 1. disconnected graph -> launch DFS from each unseen vertex
# 2. parallel edges -> skip the incoming edge ID only
