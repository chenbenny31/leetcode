# problem:
# LC 684 Redundant Connection (Medium)
# a tree on nodes 1..n plus one extra edge; return the extra edge, the last such edge
# in the input if several qualify

# clarify:
# labels -> 1..n with n = number of edges
# several removable edges -> the one last in the input
# no cycle -> [] (not an LC input)
# dup edge -> the second copy is returned

# design:
# union-find
# union edges in order; first edge inside one root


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


# nodes 1..n
# T: O(n * alpha), S: O(n)
def find_redundant_connection(edges):
    n = len(edges)
    parent = []
    for i in range(n + 1):
        parent.append(i)
    size = [1] * (n + 1)
    for a, b in edges:
        if not unite(parent, size, a, b):
            return [a, b]
    return []


def test(label, edges, want):
    got = find_redundant_connection(edges)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("triangle", [[1, 2], [2, 3], [1, 3]], [1, 3])
    test("late-cycle", [[1, 2], [2, 3], [3, 4], [4, 1], [1, 5]], [4, 1])
    test("two-nodes", [[1, 2], [1, 2]], [1, 2])
    test("late-cycle", [[2, 3], [1, 2], [1, 3]], [1, 3])


main()


# follow-up:
# 1. directed edges -> handle the two-parent case first
# 2. related problem -> graphs/must/accounts-merge.py
