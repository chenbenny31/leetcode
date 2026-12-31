# problem:
# LC 261 Graph Valid Tree (Medium)
# do n nodes (0..n-1) and the undirected edges form a tree?

# clarify:
# edge count != n - 1 -> false at once
# self-loop or dup edge -> false
# one node, no edges -> true
# disconnected -> false, it has a wrong edge count or a cycle

# design:
# union-find
# exactly n - 1 edges and no edge inside one component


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


# T: O(n * alpha), S: O(n)
def valid_tree(n, edges):
    if len(edges) != n - 1:
        return False
    parent = []
    for i in range(n):
        parent.append(i)
    size = [1] * n
    for a, b in edges:
        if not unite(parent, size, a, b):
            return False
    return True


def test(label, n, edges, want):
    got = valid_tree(n, edges)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("path", 4, [[0, 1], [1, 2], [2, 3]], True)
    test("cycle", 4, [[0, 1], [1, 2], [2, 0]], False)
    test("disconnected", 3, [[0, 1]], False)
    test("single", 1, [], True)
    test("uneven", 3, [[1, 2], [0, 2]], True)


main()


# follow-up:
# 1. forest -> allow multiple roots but reject failed unions
# 2. related problem -> graphs/must/accounts-merge.py
