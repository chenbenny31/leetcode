# LC 2050 Parallel Courses III (Hard) — topological order + longest path (DAG)
# courses 1..n, relations [prev, next] = prev must finish before next starts, course i
# takes time[i - 1] months; any num run at once; return the min months to finish all
#
# clarify:
# cycle in relations -> no, the input is a DAG
# no relations -> the longest single course
# limit on parallel courses -> none
# sum range -> C++ int is enough for LC limits

from collections import deque


# core idea: Kahn's order; a course starts when its last prereq finishes
# T: O(V + E), S: O(V + E)
def minimum_time(n, relations, time):
    # graph[u] = courses that wait for u (0-based)
    graph = []
    for _ in range(n):
        graph.append([])
    # indeg[v] = prereqs of v not finished yet
    indeg = [0] * n
    for prev_course, next_course in relations:
        graph[prev_course - 1].append(next_course - 1)
        indeg[next_course - 1] += 1
    # start[v] = latest finish among v's prereqs
    start = [0] * n
    q = deque()
    for v in range(n):
        if indeg[v] == 0:
            q.append(v)
    total = 0
    while q:
        cur = q.popleft()
        finish = start[cur] + time[cur]
        total = max(total, finish)
        for nxt in graph[cur]:
            start[nxt] = max(start[nxt], finish)
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    return total


# ==================== follow-up 1 ====================
# every course takes 1 unit (LC 1136) -> Kahn level by level, count levels

# -1 if a cycle leaves courses untaken. T: O(V + E), S: O(V + E)
def minimum_semesters(n, relations):
    graph = []
    for _ in range(n):
        graph.append([])
    indeg = [0] * n
    for prev_course, next_course in relations:
        graph[prev_course - 1].append(next_course - 1)
        indeg[next_course - 1] += 1
    q = deque()
    for v in range(n):
        if indeg[v] == 0:
            q.append(v)
    levels = 0
    taken = 0
    while q:
        levels += 1
        for _ in range(len(q)):
            cur = q.popleft()
            taken += 1
            for nxt in graph[cur]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:
                    q.append(nxt)
    if taken < n:
        return -1
    return levels


# ==================== follow-up 2 ====================
# critical courses -> parent[v] = the prereq that set start[v]; walk back

# one longest chain, course nums 1..n in order. T: O(V + E), S: O(V + E)
def critical_path(n, relations, time):
    graph = []
    for _ in range(n):
        graph.append([])
    indeg = [0] * n
    for prev_course, next_course in relations:
        graph[prev_course - 1].append(next_course - 1)
        indeg[next_course - 1] += 1
    start = [0] * n
    # parent[v] = prereq that finishes last, -1 = none
    parent = [-1] * n
    q = deque()
    for v in range(n):
        if indeg[v] == 0:
            q.append(v)
    total = 0
    last = -1
    while q:
        cur = q.popleft()
        finish = start[cur] + time[cur]
        if finish > total:
            total = finish
            last = cur
        for nxt in graph[cur]:
            if finish > start[nxt]:
                start[nxt] = finish
                parent[nxt] = cur
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    path = []
    while last != -1:
        path.append(last + 1)
        last = parent[last]
    path.reverse()
    return path


# ==================== follow-up 3 ====================
# DFS instead of Kahn -> memo finish[v] = time[v] + max finish of its prereqs

# T: O(V + E), S: O(V + E); say sys.setrecursionlimit for a long chain
def minimum_time_dfs(n, relations, time):
    # prereqs[v] = courses that must finish before v
    prereqs = []
    for _ in range(n):
        prereqs.append([])
    for prev_course, next_course in relations:
        prereqs[next_course - 1].append(prev_course - 1)
    # memo[v] = month v finishes, 0 = not computed (every time is >= 1)
    memo = [0] * n

    def dfs(v):
        if memo[v]:
            return memo[v]
        start = 0
        for u in prereqs[v]:
            start = max(start, dfs(u))
        memo[v] = start + time[v]
        return memo[v]

    total = 0
    for v in range(n):
        total = max(total, dfs(v))
    return total


# ==================== tests ====================


def test(label, n, relations, time, want):
    ok = minimum_time(n, relations, time) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("diamond", 4, [[1, 2], [1, 3], [2, 4], [3, 4]], [1, 5, 2, 1], 7)
    test("chain", 3, [[1, 2], [2, 3]], [1, 2, 3], 6)
    test("independent", 2, [], [5, 1], 5)


main()

# follow-up:
# 1. every course takes 1 unit (LC 1136) -> Kahn level by level, count levels
# 2. critical courses -> parent[v] = the prereq that set start[v]; walk back
# 3. DFS instead of Kahn -> memo finish[v] = time[v] + max finish of its prereqs
