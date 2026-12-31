# problem:
# LC 210 Course Schedule II (Medium)
# return an order that finishes all n courses given prerequisites [a, b] (b before a),
# or an empty list if there is none

# clarify:
# several valid orders -> any one
# cycle -> empty list
# pair order -> [a, b] means b before a

# design:
# Kahn topological sort
# append cur when popped; [] if fewer than n taken


from collections import deque


# T: O(V+E), S: O(V+E)
def find_order(n, prereqs):
    graph = [[] for _ in range(n)]
    indeg = [0] * n
    for a, b in prereqs:
        graph[b].append(a)
        indeg[a] += 1

    q = deque()
    for c in range(n):
        if indeg[c] == 0:
            q.append(c)
    # courses in the order they were taken
    order = []
    while q:
        cur = q.popleft()
        order.append(cur)
        for nxt in graph[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    if len(order) < n:
        return []
    return order


def test(label, n, prereqs, want):
    ok = find_order(n, prereqs) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("chain", 3, [[2, 1], [1, 0]], [0, 1, 2])
    test("cycle", 2, [[0, 1], [1, 0]], [])


main()


# follow-up:
# 1. detect cycle only -> compare processed count against n
# 2. related problem -> graphs/must/course-schedule.py
