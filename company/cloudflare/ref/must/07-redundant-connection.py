# 07 · Redundant Connection (Cloudflare question bank, Medium) — LC 684, union-find
# a tree of n nodes (1..n) got one extra edge. Return the edge whose removal makes it
# a tree again; if several would do, the one that comes last in the input
#
# clarify:
# nodes -> 1..n, and there are exactly n edges
# several answers -> the last such edge in the input (LC rule)
# undirected, no repeated edges, the graph is connected

from collections import defaultdict


# root of node's set; halves the path on the way up
def find(parent, node):
    while parent[node] != node:
        parent[node] = parent[parent[node]]
        node = parent[node]
    return node


# joins the sets of a and b; False if they were already one set
def unite(parent, size, a, b):
    root_a = find(parent, a)
    root_b = find(parent, b)
    if root_a == root_b:
        return False
    # hang the smaller tree under the larger one
    if size[root_a] < size[root_b]:
        root_a, root_b = root_b, root_a
    parent[root_b] = root_a
    size[root_a] += size[root_b]
    return True


# core idea: add edges in order; the first edge whose two ends are already connected
# closes the cycle, and it is the last edge of that cycle in the input
# T: O(n * alpha(n)), S: O(n)
def find_redundant_connection(edges):
    n = len(edges)
    # parent[node] = node's parent in its set's tree; a root is its own parent
    parent = list(range(n + 1))
    # size[root] = num of nodes in that root's set
    size = [1] * (n + 1)
    for u, v in edges:
        if not unite(parent, size, u, v):
            return [u, v]
    return []


# ==================== follow-up 1 ====================
# without union-find -> before adding (u, v), DFS for a path u..v; O(n^2)

# True if dst can be reached from src
def connected(graph, src, dst):
    seen = {src}
    stack = [src]
    while stack:
        node = stack.pop()
        if node == dst:
            return True
        for neighbor in graph[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    return False


# T: O(n^2), S: O(n)
def find_redundant_dfs(edges):
    # graph[u] = neighbors of u among the edges added so far
    graph = defaultdict(list)
    for u, v in edges:
        # a path u..v already exists, so this edge closes the cycle
        if connected(graph, u, v):
            return [u, v]
        graph[u].append(v)
        graph[v].append(u)
    return []


# ==================== tests ====================


def test(label, edges, want):
    print(label, "PASS" if find_redundant_connection(edges) == want else "FAIL")


def main():
    test("triangle", [[1, 2], [1, 3], [2, 3]], [2, 3])
    test("cycle-edge-given-early", [[1, 2], [2, 3], [3, 1], [3, 4]], [3, 1])
    test("cycle-not-at-node-1", [[1, 2], [2, 3], [3, 4], [2, 4]], [2, 4])
    test("tail-after-cycle", [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]], [1, 4])
    test("two-components-joined-late", [[1, 2], [3, 4], [2, 3], [1, 4]], [1, 4])


main()
