# 07 · Redundant Connection (Cloudflare question bank, Medium) — LC 684, union-find
# a tree of n nodes (1..n) got one extra edge. Return the edge whose removal makes it
# a tree again; if several would do, the one that comes last in the input
#
# clarify:
# nodes -> 1..n, and there are exactly n edges
# several answers -> the last such edge in the input (LC rule)
# undirected, no repeated edges, the graph is connected

from collections import defaultdict


# root of x's set; halves the path on the way up
def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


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
    # parent[x] = x's parent in its set's tree; a root is its own parent
    parent = list(range(n + 1))
    # size[root] = num of nodes in that root's set
    size = [1] * (n + 1)
    for u, v in edges:
        if not unite(parent, size, u, v):
            return [u, v]
    return []


# ==================== follow-up 1 ====================
# DFS instead -> before adding (u, v), search for a path u..v; O(n^2) overall

# is there a path src -> dst in the edges added so far
def connected(graph, src, dst):
    seen = {src}
    stack = [src]
    while stack:
        cur = stack.pop()
        if cur == dst:
            return True
        for nxt in graph[cur]:
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return False


# T: O(n^2) - one search per edge, S: O(n)
def find_redundant_dfs(edges):
    # graph[u] = neighbors of u among the edges added so far
    graph = defaultdict(list)
    for u, v in edges:
        # u and v already connected -> this edge closes the cycle
        if u in graph and v in graph and connected(graph, u, v):
            return [u, v]
        graph[u].append(v)
        graph[v].append(u)
    return []


# ==================== follow-up 2 ====================
# directed version (LC 685) -> a node with two parents, or a cycle; three cases

# LC 685: a rooted tree plus one directed edge u -> v. Either some node has two
# parents, or the extra edge points back at an ancestor and closes a cycle
# T: O(n * alpha(n)), S: O(n)
def find_redundant_directed(edges):
    n = len(edges)
    # parent_of[v] = u of the first edge u -> v
    parent_of = {}
    # the two edges into the node with two parents, None if no such node
    first = None
    second = None
    for u, v in edges:
        if v in parent_of:
            first = [parent_of[v], v]
            second = [u, v]
        else:
            parent_of[v] = u

    parent = list(range(n + 1))
    size = [1] * (n + 1)
    for u, v in edges:
        # build the tree without the later edge into the two-parent node
        if [u, v] == second:
            continue
        if not unite(parent, size, u, v):
            # still a cycle: the earlier edge into that node is the bad one, or with
            # no two-parent node, the edge that closed the cycle
            if first is not None:
                return first
            return [u, v]
    # no cycle once the later edge is left out: it is the one to remove
    return second


# ==================== follow-up 3 ====================
# num of connected components -> start at n, subtract 1 on every successful unite

# nodes 0..n-1; every successful unite merges two components into one
def count_components(n, edges):
    parent = list(range(n))
    size = [1] * n
    count = n
    for u, v in edges:
        if unite(parent, size, u, v):
            count -= 1
    return count


# ==================== follow-up 4 ====================
# is the graph a valid tree (LC 261) -> n - 1 edges and no unite returns False

# a tree = n - 1 edges and no cycle (then it is also connected)
def valid_tree(n, edges):
    if len(edges) != n - 1:
        return False
    parent = list(range(n))
    size = [1] * n
    for u, v in edges:
        if not unite(parent, size, u, v):
            return False
    return True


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

# follow-up:
# 1. DFS instead -> before adding (u, v), search for a path u..v; O(n^2) overall
# 2. directed version (LC 685) -> a node with two parents, or a cycle; three cases
# 3. num of connected components -> start at n, subtract 1 on every successful unite
# 4. is the graph a valid tree (LC 261) -> n - 1 edges and no unite returns False
# 5. network view -> the extra link forms a loop; STP blocks one port to break it
