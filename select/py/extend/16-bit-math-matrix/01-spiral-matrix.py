# LC 54 Spiral Matrix (Medium) — four shrinking bounds
# return all elements of an m x n matrix in clockwise spiral order from the top-left
#
# clarify:
# empty matrix -> not here (non-empty); else return []
# non-square (one row / one column) -> guard the last two sides
# direction -> clockwise from the top-left


# core idea: keep the bounds of the unvisited rectangle; peel one ring per lap, shrink a
# bound after each side
# T: O(m * n), S: O(1) + output
def spiral_order(matrix):
    top = 0
    bottom = len(matrix) - 1
    left = 0
    right = len(matrix[0]) - 1
    result = []
    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            result.append(matrix[top][c])
        top += 1

        for r in range(top, bottom + 1):
            result.append(matrix[r][right])
        right -= 1

        # a single remaining row was already read left to right
        if top <= bottom:
            for c in range(right, left - 1, -1):
                result.append(matrix[bottom][c])
            bottom -= 1

        # a single remaining column was already read top to bottom
        if left <= right:
            for r in range(bottom, top - 1, -1):
                result.append(matrix[r][left])
            left += 1
    return result


# ==================== follow-up 1 ====================
# spiral matrix II (LC 59) -> same four bounds, write an increasing value

# n x n filled with 1..n*n in spiral order
def generate_matrix(n):
    matrix = [[0] * n for _ in range(n)]
    top = 0
    bottom = n - 1
    left = 0
    right = n - 1
    val = 1
    # square: every side of a ring exists, no guards needed
    while val <= n * n:
        for c in range(left, right + 1):
            matrix[top][c] = val
            val += 1
        top += 1
        for r in range(top, bottom + 1):
            matrix[r][right] = val
            val += 1
        right -= 1
        for c in range(right, left - 1, -1):
            matrix[bottom][c] = val
            val += 1
        bottom -= 1
        for r in range(bottom, top - 1, -1):
            matrix[r][left] = val
            val += 1
        left += 1
    return matrix


# ==================== follow-up 2 ====================
# direction-array version -> deltas + visited grid, turn right when blocked

# right, down, left, up
TURNS = [(0, 1), (1, 0), (0, -1), (-1, 0)]


# T: O(m * n), S: O(m * n)
def spiral_order_dirs(matrix):
    m = len(matrix)
    n = len(matrix[0])
    visited = [[False] * n for _ in range(m)]
    result = []
    r = 0
    c = 0
    d = 0
    for _ in range(m * n):
        result.append(matrix[r][c])
        visited[r][c] = True
        nr = r + TURNS[d][0]
        nc = c + TURNS[d][1]
        if not (0 <= nr < m and 0 <= nc < n) or visited[nr][nc]:
            d = (d + 1) % 4
            nr = r + TURNS[d][0]
            nc = c + TURNS[d][1]
        r = nr
        c = nc
    return result


# ==================== follow-up 3 ====================
# set matrix zeroes (LC 73) -> first row / column as marks + two flags for themselves

# in place. T: O(m * n), S: O(1)
def set_zeroes(matrix):
    m = len(matrix)
    n = len(matrix[0])
    first_row = False
    first_col = False
    for c in range(n):
        if matrix[0][c] == 0:
            first_row = True
    for r in range(m):
        if matrix[r][0] == 0:
            first_col = True
    for r in range(1, m):
        for c in range(1, n):
            if matrix[r][c] == 0:
                matrix[r][0] = 0
                matrix[0][c] = 0
    for r in range(1, m):
        for c in range(1, n):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0
    # the marks are read, the first row and column can be cleared
    if first_row:
        for c in range(n):
            matrix[0][c] = 0
    if first_col:
        for r in range(m):
            matrix[r][0] = 0


# ==================== follow-up 4 ====================
# game of life (LC 289) -> old state in bit 0, new in bit 1, then shift right

# in place. T: O(m * n), S: O(1)
def game_of_life(board):
    m = len(board)
    n = len(board[0])
    for r in range(m):
        for c in range(n):
            live = 0
            for nr in range(max(r - 1, 0), min(r + 2, m)):
                for nc in range(max(c - 1, 0), min(c + 2, n)):
                    live += board[nr][nc] & 1
            live -= board[r][c] & 1
            if live == 3 or (live == 2 and board[r][c] & 1):
                board[r][c] |= 2
    for r in range(m):
        for c in range(n):
            board[r][c] >>= 1


# ==================== follow-up 5 ====================
# spiral outward from a cell (LC 885) -> arm lens 1,1,2,2,...; keep in-bounds cells

# T: O(max(m, n)^2), S: O(1) + output
def spiral_from(rows, cols, start_row, start_col):
    result = [[start_row, start_col]]
    r = start_row
    c = start_col
    d = 0
    length = 1
    while len(result) < rows * cols:
        # two arms share one len
        for _ in range(2):
            for _ in range(length):
                r += TURNS[d][0]
                c += TURNS[d][1]
                if 0 <= r < rows and 0 <= c < cols:
                    result.append([r, c])
            d = (d + 1) % 4
        length += 1
    return result


# ==================== tests ====================


def test(label, matrix, want):
    ok = spiral_order(matrix) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one-row", [[1, 2, 3]], [1, 2, 3])
    test("one-col", [[1], [2], [3]], [1, 2, 3])
    test("tall", [[1, 2], [3, 4], [5, 6], [7, 8]], [1, 2, 4, 6, 8, 7, 5, 3])
    test("wide-center-row", [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
         [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7])


main()

# follow-up:
# 1. spiral matrix II (LC 59) -> same four bounds, write an increasing value
# 2. direction-array version -> deltas + visited grid, turn right when blocked
# 3. set matrix zeroes (LC 73) -> first row / column as marks + two flags for themselves
# 4. game of life (LC 289) -> old state in bit 0, new in bit 1, then shift right
# 5. spiral outward from a cell (LC 885) -> arm lens 1,1,2,2,...; keep in-bounds cells
