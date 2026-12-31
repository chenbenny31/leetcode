# problem:
# LC 1101 The Earliest Moment When Everyone Become Friends
# Find the first timestamp when all people are connected

# clarify:
# logs -> timestamp and two zero-based IDs

# design:
# sort logs by time, union until one group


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


# logs = [time, a, b], people 0..n-1; -1 if never
# T: O(m*log(m)+n), S: O(m+n)
def earliest_all_friends(logs, n):
    parent = []
    for i in range(n):
        parent.append(i)
    size = [1] * n
    groups = n
    for time, a, b in sorted(logs):
        if unite(parent, size, a, b):
            groups -= 1
            if groups == 1:
                return time
    return -1


def test(label, logs, n, want):
    ok = earliest_all_friends(logs, n) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("unsorted", [[5, 0, 1], [2, 1, 2]], 3, 5)
    test("empty", [], 2, -1)
    logs = [[1, 1, 2], [2, 0, 2], [3, 0, 1], [4, 3, 1]]
    test("multiple", logs, 4, 4)


main()


# follow-up:
# 1. online logs -> process in timestamp order with persistent DSU state
# 2. related problem -> graphs/must/accounts-merge.py
