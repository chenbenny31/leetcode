# LC 1584 Min Cost to Connect All Points (Medium) — MST, Prim O(n^2)
# points[i] = [x, y]; connecting two points costs their Manhattan distance; return the
# min total cost to connect all points
#
# clarify:
# single point -> 0
# dup points -> cost 0 between them
# coordinates -> may be negative
# ranges -> n <= 1000, |x|, |y| <= 1e6; C++ int can overflow past ~1000 edges of 4e6

import heapq


# core idea: keep adding the point cheapest to attach; the graph is complete, so the
# array version beats a heap
# T: O(n^2), S: O(n)
def min_cost_connect_points(points):
    n = len(points)
    # best[i] = cheapest edge from i into the tree so far
    best = [float("inf")] * n
    # in_tree[i] = point i already attached
    in_tree = [False] * n
    best[0] = 0
    total = 0
    for _ in range(n):
        cur = -1
        for i in range(n):
            if not in_tree[i] and (cur == -1 or best[i] < best[cur]):
                cur = i
        in_tree[cur] = True
        total += best[cur]
        for i in range(n):
            if in_tree[i]:
                continue
            dx = abs(points[cur][0] - points[i][0])
            dy = abs(points[cur][1] - points[i][1])
            best[i] = min(best[i], dx + dy)
    return total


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


# ==================== follow-up 1 ====================
# Kruskal -> sort all edges, add one if its ends are in two sets, stop at n - 1 edges

# T: O(n^2 log n), S: O(n^2)
def min_cost_kruskal(points):
    n = len(points)
    # (cost, i, j) for every pair
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            cost = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
            edges.append((cost, i, j))
    edges.sort()
    parent = []
    for i in range(n):
        parent.append(i)
    size = [1] * n
    total = 0
    used = 0
    for cost, i, j in edges:
        if used == n - 1:
            break
        if unite(parent, size, i, j):
            total += cost
            used += 1
    return total


# ==================== follow-up 2 ====================
# sparse graph -> Prim with a min-heap of (cost, node), O(E log V)

# undirected edges [a, b, cost], nodes 0..n-1; -1 if not connected. S: O(V + E)
def min_spanning_cost(n, edges):
    graph = []
    for _ in range(n):
        graph.append([])
    for a, b, cost in edges:
        graph[a].append((b, cost))
        graph[b].append((a, cost))
    in_tree = [False] * n
    heap = [(0, 0)]
    total = 0
    cnt = 0
    while heap and cnt < n:
        cost, cur = heapq.heappop(heap)
        if in_tree[cur]:
            continue
        in_tree[cur] = True
        total += cost
        cnt += 1
        for nxt, edge_cost in graph[cur]:
            if not in_tree[nxt]:
                heapq.heappush(heap, (edge_cost, nxt))
    if cnt < n:
        return -1
    return total


# ==================== tests ====================


def test(label, points, want):
    ok = min_cost_connect_points(points) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("line", [[0, 0], [1, 0], [3, 0]], 3)
    test("square", [[0, 0], [0, 2], [2, 0], [2, 2]], 6)
    test("negative-coords", [[-1, -1], [1, 1], [0, 0]], 4)
    test("single", [[5, 5]], 0)


main()

# follow-up:
# 1. Kruskal -> sort all edges, add one if its ends are in two sets, stop at n - 1 edges
# 2. sparse graph -> Prim with a min-heap of (cost, node), O(E log V)
