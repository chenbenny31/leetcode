# problem:
# LC 59 Spiral Matrix II
# Fill an n by n matrix clockwise from the top left with 1 through n squared

# clarify:
# first move -> right

# design:
# shrink four boundaries after writing each spiral layer


# n x n filled with 1..n*n in spiral order
# T: O(n^2), S: O(n^2)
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


def test(label, n, want):
    ok = generate_matrix(n) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("even", 2, [[1, 2], [4, 3]])
    test("single", 1, [[1]])
    test("odd", 3, [[1, 2, 3], [8, 9, 4], [7, 6, 5]])


main()


# follow-up:
# 1. rectangles -> track independent row and column bounds
# 2. related problem -> bit-math-matrix/must/spiral-matrix.py
