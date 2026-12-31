# problem:
# LC 1136 Parallel Courses (Medium)
# fewest semesters to take all n courses given [prev, next] prerequisites, any number
# per semester; -1 if there is a cycle

# clarify:
# labels -> 1..n
# cycle -> -1
# no relations -> 1 semester
# dup relations -> harmless, indegree and edge list count both

# design:
# Kahn BFS by layers
# BFS by layers, count the layers


from collections import deque


# one BFS layer = one semester; -1 on a cycle
# T: O(V+E), S: O(V+E)
def min_semesters(n, prereqs):
    graph = [[] for _ in range(n)]
    indeg = [0] * n
    for a, b in prereqs:
        graph[a - 1].append(b - 1)
        indeg[b - 1] += 1

    q = deque()
    for c in range(n):
        if indeg[c] == 0:
            q.append(c)
    semesters = 0
    taken = 0
    while q:
        semesters += 1
        # every course in q now can be taken this semester
        for _ in range(len(q)):
            cur = q.popleft()
            taken += 1
            for nxt in graph[cur]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:
                    q.append(nxt)
    if taken < n:
        return -1
    return semesters


def test(label, n, prereqs, want):
    got = min_semesters(n, prereqs)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-prereqs", 3, [[1, 3], [2, 3]], 2)
    test("shortcut-edge", 3, [[1, 2], [2, 3], [1, 3]], 3)
    test("cycle", 3, [[1, 2], [2, 3], [3, 2]], -1)
    test("no-relations", 2, [], 1)


main()


# follow-up:
# 1. limited courses per semester -> DP over completed masks
# 2. related problem -> graphs/must/course-schedule.py
