# problem:
# LC 305 Number of Islands II
# Report island count after each land addition to an empty grid

# clarify:
# neighbors -> four directions

# design:
# union-find: +1 per new land, -1 per union


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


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


# LC 305: the grid starts as water; the num of islands after each added cell
# T: O(mn+k*alpha(mn)), S: O(mn)
def num_islands_added(m, n, positions):
    parent = list(range(m * n))
    size = [1] * (m * n)
    land = [False] * (m * n)
    count = 0
    out = []
    for r, c in positions:
        cell = r * n + c
        # the same cell added twice changes nothing
        if not land[cell]:
            land[cell] = True
            count += 1
            for dr, dc in DIRS:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < m and 0 <= nc < n and land[nr * n + nc]:
                    if unite(parent, size, cell, nr * n + nc):
                        count -= 1
        out.append(count)
    return out


def test(label, m, n, positions, want):
    ok = num_islands_added(m, n, positions) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("bridge", 1, 3, [[0, 0], [0, 2], [0, 1]], [1, 2, 1])
    cells = [[0, 0], [0, 1], [0, 1], [1, 0], [1, 1]]
    test("repeated", 2, 2, cells, [1, 1, 1, 1, 1])


main()


# follow-up:
# 1. huge sparse grid -> allocate DSU nodes on demand
# 2. related problem -> graphs/must/number-of-islands.py
