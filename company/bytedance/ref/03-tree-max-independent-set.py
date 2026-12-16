# 03 · Max-Weight Independent Set (TikTok Infra round 1, 1point3acres 1194630, 2026-10)
# n nodes 0..n-1 with int weights w[i]; edges are undirected pairs. Pick a set of
# nodes with no two adjacent and the largest total weight (an empty pick = 0).
#
# clarify (ask first! the report only says "a weighted graph"):
# general graph -> NP-hard; no poly-time algorithm is expected, so ask for a limit
# this file assumes a tree or a forest (no cycles), i.e. LC 337 House Robber III
# negative weights -> allowed; such a node is simply never worth taking
# core idea: tree DP, each node returns (best if taken, best if skipped).


# Post-order DFS from every unvisited root. T: O(n), S: O(n) (recursion depth).
def max_independent_set(w, edges):
    n = len(w)
    # graph[u] = neighbors of u
    graph = [[] for _ in range(n)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    seen = [False] * n

    def dfs(cur):
        seen[cur] = True
        take = w[cur]
        skip = 0
        for nxt in graph[cur]:
            if seen[nxt]:
                continue
            child_take, child_skip = dfs(nxt)
            # cur taken -> children must be skipped; cur skipped -> children free
            take += child_skip
            skip += max(child_take, child_skip)
        return take, skip

    total = 0
    for root in range(n):
        if not seen[root]:
            take, skip = dfs(root)
            total += max(take, skip)
    return total


def test(label, w, edges, want):
    print(label, "PASS" if max_independent_set(w, edges) == want else "FAIL")


def main():
    test("path-ends", [3, 2, 3], [[0, 1], [1, 2]], 6)
    test("star-center", [10, 1, 1, 1], [[0, 1], [0, 2], [0, 3]], 10)
    test("forest-and-negative", [1, 5, 4, 4, -2], [[0, 1], [2, 3]], 9)


main()


# ==================== follow-up 1, 3 ====================
# A ring in input order. An empty selection is allowed.


# core idea: skip one endpoint of the closing edge and solve a path.
# T: O(n), S: O(1)
def max_ring(w):
    def path(left, right):
        take = 0
        skip = 0
        for i in range(left, right):
            take, skip = skip + w[i], max(take, skip)
        return max(take, skip)

    if len(w) < 2:
        return path(0, len(w))
    return max(path(1, len(w)), path(0, len(w) - 1))


# core idea: record parents first, then fold each child into its parent in reverse.
# T: O(n + edges), S: O(n + edges)
def max_forest_iterative(w, edges):
    graph = [[] for _ in w]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)

    parent = [-1] * len(w)
    order = []
    for root in range(len(w)):
        if parent[root] != -1:
            continue
        parent[root] = root
        stack = [root]
        while stack:
            cur = stack.pop()
            order.append(cur)
            for nxt in graph[cur]:
                if parent[nxt] == -1:
                    parent[nxt] = cur
                    stack.append(nxt)
                elif nxt != parent[cur]:
                    raise ValueError("expected a forest")

    take = w[:]
    skip = [0] * len(w)
    total = 0
    for cur in reversed(order):
        p = parent[cur]
        if p == cur:
            total += max(take[cur], skip[cur])
        else:
            take[p] += skip[cur]
            skip[p] += max(take[cur], skip[cur])
    return total


# ==================== follow-up 2 ====================
# General undirected graph with up to 40 vertices, no self-loops.


# core idea: precompute the best independent set inside every right-side mask.
# Enumerate independent left subsets while removing blocked right neighbors.
# T: O(n + edges + 2^ceil(n/2)), S: O(n + 2^floor(n/2))
def max_graph_mitm(w, edges):
    n = len(w)
    half = n // 2
    neighbors = [0] * n
    for a, b in edges:
        neighbors[a] |= 1 << b
        neighbors[b] |= 1 << a

    # Low bits encode the right side. Skipping or taking one bit shrinks the mask.
    dp = [0] * (1 << half)
    for mask in range(1, len(dp)):
        bit = mask & -mask
        i = bit.bit_length() - 1
        rest = mask ^ bit
        dp[mask] = max(dp[rest], w[i] + dp[rest & ~neighbors[i]])

    def dfs(left, right):
        if not left:
            return dp[right]
        bit = left & -left
        i = bit.bit_length() - 1
        rest = left ^ bit
        skip = dfs(rest, right)
        take = w[i] + dfs(rest & ~neighbors[i], right & ~neighbors[i])
        return max(skip, take)

    right = (1 << half) - 1
    return dfs(((1 << n) - 1) ^ right, right)
