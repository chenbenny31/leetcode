# problem:
# LC 2290 Minimum Obstacle Removal to Reach Corner
# Find minimum obstacles removed from top left to bottom right

# clarify:
# movement -> four directions

# design:
# 0-1 BFS on cells, cost 1 to enter an obstacle


from collections import deque


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# T: O(mn), S: O(mn)
def minimum_obstacles(grid):
    m = len(grid)
    n = len(grid[0])
    dist = []
    for _ in range(m):
        dist.append([float("inf")] * n)
    dist[0][0] = 0
    q = deque([(0, 0)])
    while q:
        r, c = q.popleft()
        for dr, dc in DIRS:
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= m or nc < 0 or nc >= n:
                continue
            total = dist[r][c] + grid[nr][nc]
            if total < dist[nr][nc]:
                dist[nr][nc] = total
                if grid[nr][nc] == 0:
                    q.appendleft((nr, nc))
                else:
                    q.append((nr, nc))
    return dist[m - 1][n - 1]


def test(label, grid, want):
    ok = minimum_obstacles(grid) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("blocked", [[0, 1], [1, 0]], 1)
    test("single", [[0]], 0)


main()


# follow-up:
# 1. general costs -> Dijkstra instead of 0-1 BFS
# 2. related problem -> advanced-graphs/must/grid-obstacles-elimination.py
