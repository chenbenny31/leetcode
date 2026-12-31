# problem:
# LC 2316 Count Unreachable Pairs of Nodes in an Undirected Graph (Medium)
# n nodes and undirected edges; count the node pairs with no path between them

# clarify:
# pairs -> unordered, each counted once
# no edges -> n * (n - 1) / 2
# dup edge or self loop -> unite returns false, no effect

# design:
# union-find sizes; pair each component with the nodes not yet counted


def find(parent, x):
    while x != parent[x]:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def unite(parent, size, a, b):
    a = find(parent, a)
    b = find(parent, b)
    if a == b:
        return False
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]
    return True


# T: O((V+E) * alpha), S: O(V)
def count_pairs(n, edges):
    parent = list(range(n))
    size = [1] * n
    for a, b in edges:
        unite(parent, size, a, b)
    remaining = n
    total = 0
    for i in range(n):
        if parent[i] == i:
            remaining -= size[i]
            total += size[i] * remaining
    return total


def test(label, n, edges, want):
    got = count_pairs(n, edges)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("no-edges", 4, [], 6)
    test("connected", 3, [[0, 1], [1, 2]], 0)
    test("two-groups", 5, [[0, 1], [2, 3], [3, 4]], 6)
    test("big-n", 100000, [], 4999950000)
    test("cycle", 4, [[0, 1], [2, 0], [1, 2]], 3)


main()


# follow-up:
# 1. streaming edges -> subtract product of merged component sizes
# 2. reachable pairs -> sum size * (size - 1) // 2
