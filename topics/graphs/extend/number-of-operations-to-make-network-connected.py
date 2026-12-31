# problem:
# LC 1319 Number of Operations to Make Network Connected
# Minimize cable moves to connect all computers

# clarify:
# not enough cables -> -1

# design:
# < n - 1 cables = -1, else components - 1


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


# T: O(n+m*alpha(n)), S: O(n)
def make_connected(n, connections):
    if len(connections) < n - 1:
        return -1
    parent = []
    for i in range(n):
        parent.append(i)
    size = [1] * n
    components = n
    for a, b in connections:
        if unite(parent, size, a, b):
            components -= 1
    return components - 1


def test(label, n, connections, want):
    ok = make_connected(n, connections) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("short", 3, [[0, 1]], -1)
    test("connected", 3, [[0, 1], [1, 2]], 0)
    test("rewire", 4, [[1, 2], [0, 2], [0, 1]], 1)


main()


# follow-up:
# 1. recover moves -> keep redundant cables and component roots
# 2. related problem -> graphs/must/accounts-merge.py
