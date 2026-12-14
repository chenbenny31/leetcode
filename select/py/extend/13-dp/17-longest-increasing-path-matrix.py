# LC 329 Longest Increasing Path in a Matrix (Hard) — grid DFS + memo (implicit DAG)
# return num of cells on the longest strictly increasing path; moves = 4 directions
#
# clarify:
# strictly increasing -> equal neighbors do not connect
# 4 directions, no diagonals, no wrap-around -> bounds check only
# non-empty matrix -> matrix[0] is safe
# answer counts cells, not moves -> single cell = 1
# huge grid -> the path can pass Python's recursion limit: raise it, or follow-up 2

import sys

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# core idea: edges to strictly larger neighbors = DAG; path from a cell = 1 + best
# neighbor; memo per cell, answer = max over all start cells
# T: O(m * n), S: O(m * n)
def longest_increasing_path(matrix):
    m = len(matrix)
    n = len(matrix[0])
    # a path can visit every cell; C++ needs nothing here
    sys.setrecursionlimit(max(sys.getrecursionlimit(), m * n + 1000))
    # memo[r][c] = longest increasing path starting at (r, c), 0 = not computed yet
    memo = [[0] * n for _ in range(m)]

    def dfs(r, c):
        if memo[r][c] != 0:
            return memo[r][c]
        best = 1
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if not (0 <= nr < m and 0 <= nc < n):
                continue
            # strictly larger only, so a path never comes back: no visited set
            if matrix[nr][nc] <= matrix[r][c]:
                continue
            best = max(best, 1 + dfs(nr, nc))
        memo[r][c] = best
        return best

    longest = 0
    for r in range(m):
        for c in range(n):
            longest = max(longest, dfs(r, c))
    return longest


# ==================== follow-up 2 ====================
# topological -> Kahn by out-degree, peel layer by layer; num of layers = answer

# no recursion. T: O(m * n), S: O(m * n)
def longest_increasing_path_kahn(matrix):
    m = len(matrix)
    n = len(matrix[0])
    # outdeg[r][c] = num of larger neighbors not peeled yet
    outdeg = [[0] * n for _ in range(m)]
    # the cells with no larger neighbor left: path ends
    layer = []
    for r in range(m):
        for c in range(n):
            for dr, dc in DIRS:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < m and 0 <= nc < n and matrix[nr][nc] > matrix[r][c]:
                    outdeg[r][c] += 1
            if outdeg[r][c] == 0:
                layer.append((r, c))
    layers = 0
    while layer:
        layers += 1
        nxt = []
        for r, c in layer:
            for dr, dc in DIRS:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < m and 0 <= nc < n and matrix[nr][nc] < matrix[r][c]:
                    outdeg[nr][nc] -= 1
                    if outdeg[nr][nc] == 0:
                        nxt.append((nr, nc))
        layer = nxt
    return layers


# ==================== follow-up 3 ====================
# water drop to the lowest neighbor (Google) -> same memo dfs, returns the stop cell

# dest[r][c] = where a drop from (r, c) stops. T: O(m * n), S: O(m * n)
def drop_destinations(heights):
    m = len(heights)
    n = len(heights[0])
    dest = [[None] * n for _ in range(m)]

    def dfs(r, c):
        if dest[r][c] is not None:
            return dest[r][c]
        low_r = r
        low_c = c
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < m and 0 <= nc < n and heights[nr][nc] < heights[low_r][low_c]:
                low_r = nr
                low_c = nc
        if low_r == r and low_c == c:
            dest[r][c] = (r, c)
        else:
            dest[r][c] = dfs(low_r, low_c)
        return dest[r][c]

    for r in range(m):
        for c in range(n):
            dfs(r, c)
    return dest


# ==================== follow-up 4 ====================
# uphill allowed if the cell before is higher still (Google) -> memo on (cell, entry)

# longest water path: downhill, or uphill to below the previous cell. T: O(m * n)
def longest_flow(grid):
    m = len(grid)
    n = len(grid[0])
    # memo[(r, c, entry)] = longest path from (r, c) entered by move DIRS[entry];
    # entry 4 = the path starts here
    memo = {}

    def dfs(r, c, entry):
        if (r, c, entry) in memo:
            return memo[(r, c, entry)]
        best = 1
        for d in range(4):
            nr = r + DIRS[d][0]
            nc = c + DIRS[d][1]
            if not (0 <= nr < m and 0 <= nc < n):
                continue
            down = grid[nr][nc] < grid[r][c]
            pushed = False
            if entry != 4 and grid[nr][nc] > grid[r][c]:
                before = grid[r - DIRS[entry][0]][c - DIRS[entry][1]]
                pushed = before > grid[nr][nc]
            if down or pushed:
                best = max(best, 1 + dfs(nr, nc, d))
        memo[(r, c, entry)] = best
        return best

    result = 0
    for r in range(m):
        for c in range(n):
            result = max(result, dfs(r, c, 4))
    return result


# ==================== follow-up 5 ====================
# longest path in a general DAG -> same dfs + memo over an adjacency list, O(V + E)

# nodes 0..n-1, edge [u, v] = u -> v; returns num of nodes on the path
def longest_path_dag(n, edges):
    # graph[u] = nodes one edge after u
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
    memo = [0] * n

    def dfs(cur):
        if memo[cur] != 0:
            return memo[cur]
        best = 1
        for nxt in graph[cur]:
            best = max(best, 1 + dfs(nxt))
        memo[cur] = best
        return best

    longest = 0
    for node in range(n):
        longest = max(longest, dfs(node))
    return longest


# ==================== follow-up 6 ====================
# cnt increasing paths (LC 2328) -> memo holds cnts: 1 + cnts of the larger neighbors

# T: O(m * n), S: O(m * n)
def count_increasing_paths(grid):
    mod = 1_000_000_007
    m = len(grid)
    n = len(grid[0])
    # memo[r][c] = num of increasing paths starting at (r, c)
    memo = [[0] * n for _ in range(m)]

    def dfs(r, c):
        if memo[r][c] != 0:
            return memo[r][c]
        total = 1
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] > grid[r][c]:
                total = (total + dfs(nr, nc)) % mod
        memo[r][c] = total
        return total

    result = 0
    for r in range(m):
        for c in range(n):
            result = (result + dfs(r, c)) % mod
    return result


# ==================== follow-up 7 ====================
# paths out of the boundary (LC 576) -> cells repeat, memo on (r, c, moves left)

# T: O(m * n * max_move), S: O(m * n * max_move)
def find_paths(m, n, max_move, start_row, start_col):
    mod = 1_000_000_007
    memo = {}

    def dfs(r, c, left):
        if not (0 <= r < m and 0 <= c < n):
            return 1
        if left == 0:
            return 0
        if (r, c, left) in memo:
            return memo[(r, c, left)]
        total = 0
        for dr, dc in DIRS:
            total = (total + dfs(r + dr, c + dc, left - 1)) % mod
        memo[(r, c, left)] = total
        return total

    return dfs(start_row, start_col, max_move)


# ==================== follow-up 8 ====================
# return the path itself -> keep the best next cell per cell, walk from the best start

# the values along one longest path. T: O(m * n), S: O(m * n)
def longest_path_cells(matrix):
    m = len(matrix)
    n = len(matrix[0])
    memo = [[0] * n for _ in range(m)]
    # step[r][c] = the next cell on the best path from (r, c), None at its end
    step = [[None] * n for _ in range(m)]

    def dfs(r, c):
        if memo[r][c] != 0:
            return memo[r][c]
        best = 1
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if not (0 <= nr < m and 0 <= nc < n) or matrix[nr][nc] <= matrix[r][c]:
                continue
            length = 1 + dfs(nr, nc)
            if length > best:
                best = length
                step[r][c] = (nr, nc)
        memo[r][c] = best
        return best

    longest = 0
    start = None
    for r in range(m):
        for c in range(n):
            if dfs(r, c) > longest:
                longest = memo[r][c]
                start = (r, c)
    path = []
    cur = start
    while cur is not None:
        r, c = cur
        path.append(matrix[r][c])
        cur = step[r][c]
    return path


# ==================== tests ====================


def test(label, matrix, want):
    ok = longest_increasing_path(matrix) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("snake", [[1, 2, 3], [6, 5, 4]], 6)
    test("peak-in-center", [[1, 2, 1], [2, 3, 2], [1, 2, 1]], 3)
    test("all-equal", [[7, 7], [7, 7]], 1)
    test("single-cell", [[5]], 1)


main()

# follow-up:
# 1. why no visited set -> every move goes strictly larger, a path cannot return
# 2. topological -> Kahn by out-degree, peel layer by layer; num of layers = answer
# 3. water drop to the lowest neighbor (Google) -> same memo dfs, returns the stop cell
# 4. uphill allowed if the cell before is higher still (Google) -> memo on (cell, entry)
# 5. longest path in a general DAG -> same dfs + memo over an adjacency list, O(V + E)
# 6. cnt increasing paths (LC 2328) -> memo holds cnts: 1 + cnts of the larger neighbors
# 7. paths out of the boundary (LC 576) -> cells repeat, memo on (r, c, moves left)
# 8. return the path itself -> keep the best next cell per cell, walk from the best start
