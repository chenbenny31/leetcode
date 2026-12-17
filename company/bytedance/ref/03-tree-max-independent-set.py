# 03 · Max-Weight Independent Set (TikTok Infra round 1, 1point3acres 1194630, 2026-10)
# n nodes 0..n-1 with int weights w[i]; edges are undirected pairs. Pick a set of
# nodes with no two adjacent and the largest total weight (an empty pick = 0).
#
# clarify (ask first! the report only says "a weighted graph"):
# general graph -> NP-hard; no poly-time algorithm is expected, so ask for a limit
# this file assumes a tree or a forest (no cycles), i.e. LC 337 House Robber III
# negative weights -> allowed; such a node is simply never worth taking


# Deep chains -> use the iterative follow-up to avoid the recursion limit.
# T: O(n), S: O(n)
# core idea: tree DP, each node returns (best if taken, best if skipped).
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
            # Taking cur rules out nxt. Skipping cur leaves both choices open.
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


# ==================== follow-up 1 ====================
# A ring in input order. An empty selection is allowed.


# T: O(n), S: O(1)
# core idea: skip one endpoint of the closing edge and solve a path.
def max_ring(w):
    def path(left, right):
        take = 0
        skip = 0
        for i in range(left, right):
            new_take = skip + w[i]
            skip = max(take, skip)
            take = new_take
        return max(take, skip)

    if len(w) < 2:
        return path(0, len(w))
    return max(path(1, len(w)), path(0, len(w) - 1))


# ==================== follow-up 3 ====================
# Deep forest -> use an explicit stack and reject cycles.


# T: O(n), S: O(n)  # forest
# core idea: record parents first, then fold each child into its parent in reverse.
def max_forest_iterative(w, edges):
    graph = [[] for _ in w]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)

    # 1. Record parents before children. Roots point to themselves.
    parent = [-1] * len(w)
    order = []
    for root in range(len(w)):
        if parent[root] != -1:
            continue
        parent[root] = root
        stk = [root]
        while stk:
            cur = stk.pop()
            order.append(cur)
            for nxt in graph[cur]:
                if parent[nxt] == -1:
                    parent[nxt] = cur
                    stk.append(nxt)
                elif nxt != parent[cur]:
                    raise ValueError("expected a forest")

    # 2. Process children first so each subtree contributes exactly once.
    take = w[:]
    skip = [0] * len(w)
    total = 0
    for i in range(len(order) - 1, -1, -1):
        cur = order[i]
        p = parent[cur]
        if p == cur:
            total += max(take[cur], skip[cur])
            continue

        take[p] += skip[cur]
        skip[p] += max(take[cur], skip[cur])
    return total


# ==================== follow-up 2 ====================
# General undirected graph with up to 40 vertices, no self-loops.


# Enumerate independent left subsets while removing blocked right neighbors.
# T: O(2^(n/2)), S: O(2^(n/2))
# core idea: try left subsets and look up the best compatible right subset.
def max_graph_mitm(w, edges):
    n = len(w)
    half = n // 2
    # Use 64-bit masks in C++. Each one-bit mask identifies one vertex.
    bit_to_node = {}
    for i in range(n):
        bit_to_node[1 << i] = i

    neighbors = [0] * n
    for a, b in edges:
        neighbors[a] |= 1 << b
        neighbors[b] |= 1 << a

    # Low bits encode the right side. Skipping or taking one bit shrinks the mask.
    dp = [0] * (1 << half)
    for mask in range(1, len(dp)):
        bit = mask & -mask
        i = bit_to_node[bit]
        rest = mask ^ bit
        dp[mask] = max(dp[rest], w[i] + dp[rest & ~neighbors[i]])

    def dfs(left, right):
        if not left:
            return dp[right]
        bit = left & -left
        i = bit_to_node[bit]
        rest = left ^ bit
        skip = dfs(rest, right)
        take = w[i] + dfs(rest & ~neighbors[i], right & ~neighbors[i])
        return max(skip, take)

    right = (1 << half) - 1
    left = ((1 << n) - 1) ^ right
    return dfs(left, right)
