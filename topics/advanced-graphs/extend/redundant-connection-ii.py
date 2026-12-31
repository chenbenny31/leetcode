# problem:
# LC 685 Redundant Connection II (Hard)
# a rooted tree plus one extra directed edge; return the edge to remove to get a rooted
# tree back

# clarify:
# several valid edges -> the one that comes last in edges
# edge [u, v] -> u is the parent of v
# nodes -> labeled 1..n, with n edges (given)
# input edges -> not changed

# design:
# two parents + union-find
# skip the second parent, then a remaining cycle rules out the first parent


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


# T: O(n * alpha(n)), S: O(n)
def find_redundant_directed_connection(edges):
    n = len(edges)
    incoming = {}
    skip = -1
    for i, (a, b) in enumerate(edges):
        if b in incoming:
            skip = i
            break
        incoming[b] = i
    parent = list(range(n + 1))
    size = [1] * (n + 1)
    for i, (a, b) in enumerate(edges):
        if i != skip and not unite(parent, size, a, b):
            if skip == -1:
                return [a, b]
            return edges[incoming[edges[skip][1]]]
    return edges[skip]


def test(label, edges, want):
    got = find_redundant_directed_connection(edges)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("cycle-only", [[1, 2], [2, 3], [3, 1]], [3, 1])
    test("two-parents-no-cycle", [[1, 3], [2, 3], [1, 2]], [2, 3])
    test("two-parents-on-cycle", [[2, 1], [3, 1], [4, 2], [1, 4]], [2, 1])
    test("cycle-off-root", [[1, 2], [2, 3], [3, 4], [4, 2]], [4, 2])


main()


# follow-up:
# 1. undirected graph -> return the first failed union
# 2. verify result -> traverse from the remaining zero-indegree root
