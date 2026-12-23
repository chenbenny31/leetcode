# problem:
# LC 1091 Shortest Path in Binary Matrix (Medium)
# n x n grid of 0 / 1; return the num of cells on the shortest path of 0s from the
# top-left to the bottom-right cell, moving in 8 directions, or -1

# clarify:
# start or end cell is 1 -> -1
# 1 x 1 grid of 0 -> 1, the len counts cells, not moves
# empty grid -> assumed n >= 1
# may grid be changed -> not needed, dist is a separate table

# design:
# BFS, 8 directions
# BFS; every move costs 1, so the first discovery of a cell is its shortest


from collections import deque


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]


# T: O(n^2), S: O(n^2)
def shortest_path_binary_matrix(grid):
    n = len(grid)
    if grid[0][0] or grid[-1][-1]:
        return -1
    queue = deque([(0, 0, 1)])
    seen = {(0, 0)}
    while queue:
        r, c, dist = queue.popleft()
        if r == c == n - 1:
            return dist
        for dr, dc in DIRS:
            x = r + dr
            y = c + dc
            if 0 <= x < n and 0 <= y < n and not grid[x][y] and (x, y) not in seen:
                seen.add((x, y))
                queue.append((x, y, dist + 1))
    return -1


def test(label, grid, want):
    got = shortest_path_binary_matrix(grid)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("diagonal", [[0, 0, 0], [0, 0, 0], [0, 0, 0]], 3)
    test("single-cell", [[0]], 1)
    test("blocked-start", [[1, 0], [0, 0]], -1)
    test("walled-off", [[0, 1], [1, 1]], -1)
    test("isolated", [[0, 1, 1], [1, 1, 1], [1, 1, 0]], -1)


main()


# follow-up:
# 1. reconstruct path -> store predecessor coordinates
# 2. weighted cells -> use Dijkstra
