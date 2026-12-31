# problem:
# LC 73 Set Matrix Zeroes (Medium)
# set the whole row and column of every 0 to 0, in place

# clarify:
# zeros written by the algorithm -> must not spread further
# empty matrix -> assumed m, n >= 1
# extra space -> O(m + n) here, O(1) in the second function

# design:
# row and column flags
# first row / column as marks + two flags for themselves


# in place
# T: O(m * n), S: O(1)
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


def test(label, matrix, want):
    set_zeroes(matrix)
    got = matrix
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", [[1, 1, 1], [1, 0, 1], [1, 1, 1]], [[1, 0, 1], [0, 0, 0], [1, 0, 1]])
    test("corner", [[0, 1], [1, 1]], [[0, 0], [0, 1]])
    test("no-zero", [[1, 2], [3, 4]], [[1, 2], [3, 4]])


main()


# follow-up:
# 1. constant extra space -> store zero flags in the first row and column
# 2. O(1) extra space -> row 0 and col 0 as flags, two bools for themselves
# 3. related problem -> bit-math-matrix/must/spiral-matrix.py
