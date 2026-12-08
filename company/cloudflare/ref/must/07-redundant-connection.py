# 07 · Redundant Connection (Cloudflare question bank, Medium) — LC 684, union-find
# a tree of n nodes (1..n) got one extra edge. Return the edge whose removal makes it
# a tree again; if several would do, the one that comes last in the input
#
# clarify:
# nodes -> 1..n, and there are exactly n edges
# several answers -> the last such edge in the input (LC rule)
# undirected, no repeated edges, the graph is connected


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
