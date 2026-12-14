# LC 207 Course Schedule (Medium) — Kahn's topological sort
# n courses 0..n-1; prereq [a, b] means take b before a. Can every course be finished?
#
# clarify:
# duplicate pairs -> counted twice in indeg and listed twice in graph, still correct
# self prereq [a, a] -> a cycle, so false
# no prereqs -> true

from collections import deque


# core idea: Kahn: start from the courses with no prereqs; taking one lowers the count of
# the courses that need it; a course never reaching 0 is on a cycle
# T: O(V + E), S: O(V + E)
def can_finish(n, prereqs):
    # graph[b] = courses that need b first
    graph = [[] for _ in range(n)]
    # indeg[a] = prereqs of a not taken yet
    indeg = [0] * n
    for a, b in prereqs:
        graph[b].append(a)
        indeg[a] += 1

    # courses whose prereqs are all taken
    q = deque()
    for c in range(n):
        if indeg[c] == 0:
            q.append(c)
    taken = 0
    while q:
        cur = q.popleft()
        taken += 1
        for nxt in graph[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    return taken == n


# ==================== follow-up 1 ====================
# return an order (LC 210) -> append cur when popped; [] if fewer than n taken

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


# ==================== follow-up 2 ====================
# DFS instead -> three colors; reaching a gray node means a cycle

# recursion goes as deep as the longest chain: about 1000 levels in Python
# T: O(V + E), S: O(V + E)
def can_finish_dfs(n, prereqs):
    graph = [[] for _ in range(n)]
    for a, b in prereqs:
        graph[b].append(a)
    # color[c]: 0 = not visited, 1 = on the cur path, 2 = done, no cycle below it
    color = [0] * n

    def has_cycle(cur):
        color[cur] = 1
        for nxt in graph[cur]:
            # back to a course on the cur path: a cycle
            if color[nxt] == 1:
                return True
            if color[nxt] == 0 and has_cycle(nxt):
                return True
        color[cur] = 2
        return False

    for c in range(n):
        if color[c] == 0 and has_cycle(c):
            return False
    return True


# ==================== follow-up 3 ====================
# min semesters (LC 1136) -> BFS by layers, count the layers

# one BFS layer = one semester; -1 on a cycle
def min_semesters(n, prereqs):
    graph = [[] for _ in range(n)]
    indeg = [0] * n
    for a, b in prereqs:
        graph[b].append(a)
        indeg[a] += 1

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


# ==================== follow-up 4 ====================
# min total time (LC 2050) -> along the topological order, finish = max of prereqs

# time[c] = months course c takes; any num of courses run at once (the input is a DAG)
def min_total_time(n, prereqs, time):
    if n == 0:
        return 0
    graph = [[] for _ in range(n)]
    indeg = [0] * n
    for a, b in prereqs:
        graph[b].append(a)
        indeg[a] += 1

    # finish[c] = earliest time c can end; before c is popped, its earliest start
    finish = [0] * n
    q = deque()
    for c in range(n):
        if indeg[c] == 0:
            finish[c] = time[c]
            q.append(c)
    while q:
        cur = q.popleft()
        for nxt in graph[cur]:
            # nxt starts after its last prereq ends
            finish[nxt] = max(finish[nxt], finish[cur])
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                finish[nxt] += time[nxt]
                q.append(nxt)
    return max(finish)


# ==================== follow-up 5 ====================
# name one cycle -> three-color DFS keeps the path; cut at the repeated course

# the courses of one cycle in prereq -> course order; [] if there is none
# T: O(V + E), S: O(V + E)
def find_cycle(n, prereqs):
    graph = [[] for _ in range(n)]
    for a, b in prereqs:
        graph[b].append(a)
    color = [0] * n
    # courses on the cur DFS path
    path = []

    def dfs(cur):
        color[cur] = 1
        path.append(cur)
        for nxt in graph[cur]:
            if color[nxt] == 1:
                # the cycle runs from nxt's place on the path to cur
                start = len(path) - 1
                while path[start] != nxt:
                    start -= 1
                return path[start:]
            if color[nxt] == 0:
                cycle = dfs(nxt)
                if cycle:
                    return cycle
        color[cur] = 2
        path.pop()
        return []

    for c in range(n):
        if color[c] == 0:
            cycle = dfs(c)
            if cycle:
                return cycle
    return []


# ==================== tests ====================


def test(label, n, prereqs, want):
    ok = can_finish(n, prereqs) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("no-prereqs", 1, [], True)
    test("chain", 2, [[1, 0]], True)
    test("two-cycle", 2, [[1, 0], [0, 1]], False)
    test("self-loop", 1, [[0, 0]], False)
    test("diamond", 4, [[1, 0], [2, 0], [3, 1], [3, 2]], True)
    test("duplicate-pair", 2, [[1, 0], [1, 0]], True)
    test("cycle-after-start", 3, [[1, 0], [2, 1], [1, 2]], False)


main()

# follow-up:
# 1. return an order (LC 210) -> append cur when popped; [] if fewer than n taken
# 2. DFS instead -> three colors; reaching a gray node means a cycle
# 3. min semesters (LC 1136) -> BFS by layers, count the layers
# 4. min total time (LC 2050) -> along the topological order, finish = max of prereqs
# 5. name one cycle -> three-color DFS keeps the path; cut at the repeated course
# 6. smallest order first -> a min-heap instead of the queue
