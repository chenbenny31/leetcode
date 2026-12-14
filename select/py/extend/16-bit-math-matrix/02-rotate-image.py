# LC 48 Rotate Image (Medium) — transpose + reverse rows
# rotate an n x n matrix 90 degrees clockwise, in place
#
# clarify:
# square only -> in-place swap works; m x n -> follow-up
# O(1) extra space required -> no copy
# direction -> clockwise
# n = 1 -> unchanged


# core idea: transpose across the main diagonal, then reverse every row
# T: O(n^2), S: O(1)
def rotate(matrix):
    n = len(matrix)
    for r in range(n):
        # c starts past the diagonal so each pair swaps once
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for row in matrix:
        row.reverse()


# ==================== follow-up 1 ====================
# m x n, not square -> new n x m matrix: row r becomes column m - 1 - r

# T: O(m * n), S: O(m * n)
def rotate_copy(matrix):
    m = len(matrix)
    n = len(matrix[0])
    out = [[0] * m for _ in range(n)]
    for r in range(m):
        for c in range(n):
            out[c][m - 1 - r] = matrix[r][c]
    return out


# ==================== follow-up 2 ====================
# is the matrix symmetric -> must be square; compare cells above the diagonal

# T: O(n^2), S: O(1)
def is_symmetric(matrix):
    n = len(matrix)
    if len(matrix[0]) != n:
        return False
    for r in range(n):
        for c in range(r + 1, n):
            if matrix[r][c] != matrix[c][r]:
                return False
    return True


# ==================== follow-up 3 ====================
# counterclockwise -> transpose, then reverse the row order

def rotate_ccw(matrix):
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    matrix.reverse()


# ==================== follow-up 4 ====================
# one pass -> ring by ring, cycle 4 cells with a temp; (r, c) takes (n - 1 - c, r)

def rotate_rings(matrix):
    n = len(matrix)
    for r in range(n // 2):
        for c in range(r, n - 1 - r):
            temp = matrix[r][c]
            matrix[r][c] = matrix[n - 1 - c][r]
            matrix[n - 1 - c][r] = matrix[n - 1 - r][n - 1 - c]
            matrix[n - 1 - r][n - 1 - c] = matrix[c][n - 1 - r]
            matrix[c][n - 1 - r] = temp


# ==================== follow-up 5 ====================
# 180 degrees -> reverse the row order, then every row

def rotate_180(matrix):
    matrix.reverse()
    for row in matrix:
        row.reverse()


# ==================== tests ====================


def test(label, matrix, want):
    rotate(matrix)
    ok = matrix == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one", [[7]], [[7]])
    test("two", [[1, 2], [3, 4]], [[3, 1], [4, 2]])
    test("three", [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]])


main()

# follow-up:
# 1. m x n, not square -> new n x m matrix: row r becomes column m - 1 - r
# 2. is the matrix symmetric -> must be square; compare cells above the diagonal
# 3. counterclockwise -> transpose, then reverse the row order
# 4. one pass -> ring by ring, cycle 4 cells with a temp; (r, c) takes (n - 1 - c, r)
# 5. 180 degrees -> reverse the row order, then every row
