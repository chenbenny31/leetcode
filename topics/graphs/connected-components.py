# problem:
# LC 323 Number of Connected Components in an Undirected Graph (Medium)
# count the components of n nodes (0..n-1) given the undirected edges

# clarify:
# no edges -> n components
# dup edges, self-loops -> unite returns false, count unchanged
# labels -> 0..n-1

# design:
# DSU
# each successful union reduces the component count by one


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


# T: O((V + E) * alpha(V)), S: O(V)
def count_components(n, edges):
    parent = list(range(n))
    size = [1] * n
    count = n
    for a, b in edges:
        if unite(parent, size, a, b):
            count -= 1
    return count


def test(label, n, edges, want):
    got = count_components(n, edges)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-groups", 5, [[0, 1], [1, 2], [3, 4]], 2)
    test("no-edges", 3, [], 3)
    test("cycle-merges-once", 3, [[0, 1], [1, 2], [2, 0]], 1)
    test("larger-second", 3, [[1, 2], [0, 2]], 1)


main()


# follow-up:
# 1. incremental edges -> retain DSU and decrement on successful merges
# 2. component sizes -> read sizes at representative nodes
