# 21 · Minimum Travel Cost with Refueling (TikTok phone, Hard) — Dijkstra
# Pay cost[r][c] on entry, including the start. Go from top left to bottom right.
# Start full. Each move burns one unit. A recharge cell refills the tank to k.
# Return min total cost or -1 if blocked or unreachable.
#
# clarify:
# movement -> assume four directions, no blocked cells on the path
# costs -> assume nonnegative, C++ long long for path costs
# empty tank -> can arrive at the goal or a charger with zero left
# grid -> nonempty, same shape for all three inputs, leave unchanged

import heapq
from collections import deque

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
INF = float("inf")


# V = m * n * (k + 1) states after capping k.
# T: O(V log V), S: O(V)
# core idea: pop cheapest first. An earlier pop with at least as much fuel dominates.
def min_cost(cost, blocked, recharge, k):
    m = len(cost)
    n = len(cost[0])
    if blocked[0][0] or blocked[m - 1][n - 1]:
        return -1

    # A simple path fits on one tank beyond this cap.
    k = min(k, m * n - 1)

    # best_fuel[r][c] = most fuel seen here at an equal or lower cost
    best_fuel = [[-1] * n for _ in range(m)]
    heap = [(cost[0][0], 0, 0, k)]
    while heap:
        total, r, c, fuel = heapq.heappop(heap)
        if fuel <= best_fuel[r][c]:
            continue
        best_fuel[r][c] = fuel
        if r == m - 1 and c == n - 1:
            return total
        if fuel == 0:
            continue

        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if not (0 <= nr < m and 0 <= nc < n):
                continue
            if blocked[nr][nc]:
                continue

            next_fuel = k if recharge[nr][nc] else fuel - 1
            if next_fuel > best_fuel[nr][nc]:
                next_cost = total + cost[nr][nc]
                heapq.heappush(heap, (next_cost, nr, nc, next_fuel))
    return -1


def test(label, cost, blocked, recharge, k, want):
    ok = min_cost(cost, blocked, recharge, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("start", [[7]], [[0]], [[0]], 0, 7)
    test("closed", [[1]], [[1]], [[0]], 2, -1)
    test("dry", [[1, 2]], [[0, 0]], [[0, 0]], 0, -1)
    test("refill", [[1, 2, 3]], [[0, 0, 0]], [[0, 1, 0]], 1, 6)
    clear = [[0, 0], [0, 0]]
    test("large", [[1, 8], [2, 1]], clear, clear, 10**9, 4)
    test("wall", clear, [[0, 1], [1, 0]], clear, 3, -1)
    clear_grid = [[0, 0, 0], [0, 0, 0]]
    test("more-fuel", [[1, 1, 1], [5, 1, 1]], clear_grid, [[0, 0, 0], [1, 0, 0]], 2, 8)


main()


# ==================== follow-up 2 ====================
# right and down only -> fill dp[row][col][fuel] in row order


# T: O(V), S: O(V)
# core idea: every predecessor has already been processed when we visit a cell.
def min_cost_forward(cost, blocked, recharge, k):
    m = len(cost)
    n = len(cost[0])
    if blocked[0][0]:
        return -1
    k = min(k, m + n - 2)
    # dp[r][c][fuel] = min paid after any refill at this cell
    dp = []
    for _ in range(m):
        dp.append([[INF] * (k + 1) for _ in range(n)])
    dp[0][0][k] = cost[0][0]

    def relax(r, c, nr, nc):
        if nr >= m or nc >= n or blocked[nr][nc]:
            return
        for fuel in range(1, k + 1):
            total = dp[r][c][fuel]
            if total == INF:
                continue
            next_fuel = k if recharge[nr][nc] else fuel - 1
            next_cost = total + cost[nr][nc]
            dp[nr][nc][next_fuel] = min(dp[nr][nc][next_fuel], next_cost)

    for r in range(m):
        for c in range(n):
            relax(r, c, r + 1, c)
            relax(r, c, r, c + 1)
    min_total = min(dp[m - 1][n - 1])
    if min_total == INF:
        return -1
    return min_total


# ==================== follow-up 3 ====================
# Return number of cells paid for, including the start, or -1.


# T: O(V), S: O(V)
# core idea: BFS discovers states in distance order. Only enqueue a fuel improvement.
def min_cost_unit(blocked, recharge, k):
    m = len(blocked)
    n = len(blocked[0])
    if blocked[0][0] or blocked[m - 1][n - 1]:
        return -1
    k = min(k, m * n - 1)
    best_fuel = [[-1] * n for _ in range(m)]
    best_fuel[0][0] = k
    q = deque([(0, 0, k, 1)])
    while q:
        r, c, fuel, cells = q.popleft()
        if r == m - 1 and c == n - 1:
            return cells
        if not fuel:
            continue
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if not (0 <= nr < m and 0 <= nc < n) or blocked[nr][nc]:
                continue
            next_fuel = k if recharge[nr][nc] else fuel - 1
            if next_fuel > best_fuel[nr][nc]:
                best_fuel[nr][nc] = next_fuel
                q.append((nr, nc, next_fuel, cells + 1))
    return -1
