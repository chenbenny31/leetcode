# problem:
# LC 947 Most Stones Removed with Same Row or Column (Medium)
# a stone can be removed if another stone left shares its row or column; return the
# max num of stones removable

# clarify:
# coordinates -> 0..10000, the node table has a fixed size
# two stones at one point -> assumed none
# single or isolated stone -> cannot be removed
# empty input -> 0

# design:
# union-find
# merge stone indices through a representative for each row and column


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
def remove_stones(stones):
    parent = list(range(len(stones)))
    size = [1] * len(stones)
    first = {}
    removed = 0
    for i, (r, c) in enumerate(stones):
        for key in [("row", r), ("col", c)]:
            if key in first:
                if unite(parent, size, first[key], i):
                    removed += 1
            else:
                first[key] = i
    return removed


def test(label, stones, want):
    got = remove_stones(stones)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one-group-chain", [[0, 0], [0, 1], [1, 1], [1, 2]], 3)
    test("isolated-stones", [[0, 0], [1, 1], [2, 2]], 0)
    test("two-groups", [[0, 0], [0, 1], [5, 5], [5, 6]], 2)
    test("single", [[3, 4]], 0)
    test("square", [[0, 0], [0, 1], [1, 1], [1, 0]], 3)
    test("join-chain", [[0, 0], [0, 1], [0, 2], [1, 1], [2, 3], [2, 1]], 5)


main()


# follow-up:
# 1. arbitrary coordinates -> map row and column keys separately
# 2. removal order -> remove spanning tree leaves first
