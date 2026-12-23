# problem:
# LC 542 01 Matrix (Medium)
# for every cell of a binary matrix, the 4-directional distance to the nearest 0

# clarify:
# distance -> 4-directional steps
# no 0 at all -> every cell stays -1 (LC: at least one 0)
# input -> unchanged, a new matrix is returned

# design:
# multi-source BFS
# BFS from every 0 at once; the first visit is the shortest distance


from collections import deque


DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


# T: O(R*C), S: O(R*C)
def update_matrix(matrix):
    m = len(matrix)
    n = len(matrix[0])
    dist = [[-1] * n for _ in range(m)]
    queue = deque()
    for r in range(m):
        for c in range(n):
            if matrix[r][c] == 0:
                dist[r][c] = 0
                queue.append((r, c))
    while queue:
        r, c = queue.popleft()
        for dr, dc in DIRS:
            x = r + dr
            y = c + dc
            if 0 <= x < m and 0 <= y < n and dist[x][y] == -1:
                dist[x][y] = dist[r][c] + 1
                queue.append((x, y))
    return dist


def test(label, matrix, want):
    got = update_matrix(matrix)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("row", [[0, 1, 1, 1]], [[0, 1, 2, 3]])
    test("pit", [[0, 0, 0], [0, 1, 0], [1, 1, 1]], [[0, 0, 0], [0, 1, 0], [1, 2, 1]])
    test("all-zero", [[0]], [[0]])


main()


# follow-up:
# 1. weighted moves -> multi-source Dijkstra
# 2. nearest zero position -> propagate source coordinates
