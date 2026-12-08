"""
clarify:
    nodes -> 1..n, exact n edges
    multi-ans -> last edge from input
    un-dir, no repeated edges, connected graph
"""

def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def unite(parent, size, a, b):
    root_a = find(parent, a)
    root_b = find(parent, b)
    if root_a == root_b:
        return False
    if size[root_a] < size[root_b]:
        root_a, root_b = root_b, root_a
    parent[root_b] = root_a
    size[root_a] += size[root_b]
    return True

# add edges in order, first edge's two ends are connected
# T: O(n * alpha(n)), S: O(n)
def find_redundant_connection(edges):
    n = len(edges)
    parent = list(range(n + 1))  # 1..n
    size = [1] * (n + 1)
    for u, v in edges:
        if not unite(parent, size, u, v):
            return [u, v]
    return []

def test(label, edges, want):
    print(label, "PASS" if find_redundant_connection(edges) == want else "FAIL")


def main():
    test("triangle", [[1, 2], [1, 3], [2, 3]], [2, 3])
    test("cycle-edge-given-early", [[1, 2], [2, 3], [3, 1], [3, 4]], [3, 1])
    test("cycle-not-at-node-1", [[1, 2], [2, 3], [3, 4], [2, 4]], [2, 4])
    test("tail-after-cycle", [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]], [1, 4])
    test("two-components-joined-late", [[1, 2], [3, 4], [2, 3], [1, 4]], [1, 4])


main()

