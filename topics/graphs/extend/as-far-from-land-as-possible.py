# problem:
# LC 1162 As Far From Land As Possible
# Return maximum distance from water to nearest land in a binary grid

# clarify:
# all land or all water -> -1, input is changed

# design:
# spread BFS from every land cell and retain the last water distance


from collections import deque


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# T: O(mn), S: O(mn)
def max_distance(grid):
    m = len(grid)
    n = len(grid[0])
    queue = deque()
    for r in range(m):
        for c in range(n):
            if grid[r][c]:
                queue.append((r, c, 0))
    best = -1
    while queue:
        r, c, dist = queue.popleft()
        for dr, dc in DIRS:
            x = r + dr
            y = c + dc
            if 0 <= x < m and 0 <= y < n and not grid[x][y]:
                grid[x][y] = 1
                best = dist + 1
                queue.append((x, y, best))
    return best


def test(label, grid, want):
    ok = max_distance(grid) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("mixed", [[1, 0], [0, 0]], 2)
    test("water", [[0]], -1)
    test("land", [[1]], -1)


main()


# follow-up:
# 1. return coordinates -> collect the last BFS layer
# 2. related problem -> graphs/must/rotting-oranges.py
