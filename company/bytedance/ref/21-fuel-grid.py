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


# core idea: pop cheapest first. An earlier pop with at least as much fuel dominates.
# T: O(V log(V + 1)), S: O(V) for V = rows * cols * (min(k, rows * cols - 1) + 1)
def min_cost(cost, blocked, recharge, k):
    rows = len(cost)
    cols = len(cost[0])
    if blocked[0][0] or blocked[-1][-1]:
        return -1

    # A simple path fits on one tank beyond this cap.
    k = min(k, rows * cols - 1)
    # best[r][c] = max remaining fuel among states settled here
    best = [[-1] * cols for _ in range(rows)]
    heap = [(cost[0][0], 0, 0, k)]
    while heap:
        total, r, c, fuel = heapq.heappop(heap)
        if fuel <= best[r][c]:
            continue
        best[r][c] = fuel
        if r == rows - 1 and c == cols - 1:
            return total
        if fuel == 0:
            continue

        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if blocked[nr][nc]:
                continue
            left = fuel - 1
            if recharge[nr][nc]:
                left = k
            if left > best[nr][nc]:
                heapq.heappush(heap, (total + cost[nr][nc], nr, nc, left))
    return -1


# ==================== follow-up 2 ====================
# right and down only -> fill dp[row][col][fuel] in row order


# core idea: every predecessor has already been processed when we visit a cell.
# T: O(rows * cols * (k + 1)), S: O(rows * cols * (k + 1))
def min_cost_forward(cost, blocked, recharge, k):
    rows = len(cost)
    cols = len(cost[0])
    if blocked[0][0]:
        return -1
    k = min(k, rows + cols - 2)
    # dp[r][c][fuel] = min paid after any refill at this cell
    dp = []
    for _ in range(rows):
        dp.append([[INF] * (k + 1) for _ in range(cols)])
    dp[0][0][k] = cost[0][0]
    for r in range(rows):
        for c in range(cols):
            for fuel in range(1, k + 1):
                total = dp[r][c][fuel]
                if total == INF:
                    continue
                for dr, dc in [(1, 0), (0, 1)]:
                    nr = r + dr
                    nc = c + dc
                    if nr >= rows or nc >= cols or blocked[nr][nc]:
                        continue
                    left = fuel - 1
                    if recharge[nr][nc]:
                        left = k
                    cur = dp[nr][nc][left]
                    dp[nr][nc][left] = min(cur, total + cost[nr][nc])
    best = min(dp[-1][-1])
    if best == INF:
        return -1
    return best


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


# ==================== follow-up 3 ====================
# Return number of cells paid for, including the start, or -1.


# core idea: BFS discovers states in distance order. Only enqueue a fuel improvement.
# T: O(rows * cols * (k + 1)), S: O(rows * cols * (k + 1))
def min_cost_unit(blocked, recharge, k):
    rows = len(blocked)
    cols = len(blocked[0])
    if blocked[0][0] or blocked[-1][-1]:
        return -1
    k = min(k, rows * cols - 1)
    best = [[-1] * cols for _ in range(rows)]
    best[0][0] = k
    q = deque([(0, 0, k, 1)])
    while q:
        r, c, fuel, paid = q.popleft()
        if r == rows - 1 and c == cols - 1:
            return paid
        if not fuel:
            continue
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if not (0 <= nr < rows and 0 <= nc < cols) or blocked[nr][nc]:
                continue
            left = k if recharge[nr][nc] else fuel - 1
            if left > best[nr][nc]:
                best[nr][nc] = left
                q.append((nr, nc, left, paid + 1))
    return -1

# follow-up:
# 1. large k -> cap at rows * cols - 1, drop dominated pops, heap can still grow
# 2. right and down only -> fill dp[row][col][fuel] in row order
