# problem:
# LC 221 Maximal Square (Medium)
# return the area of the largest square of '1's in a '0'/'1' matrix

# clarify:
# cells -> chars '0' / '1', not ints
# empty matrix -> not expected (LC: m, n >= 1), matrix[0] is read
# no '1' -> 0
# return value -> the area, not the side

# design:
# 2D DP on square side
# dp = 1 + min(top, left, top-left) on a '1' cell


# area of the biggest all-'1' square
# T: O(m * n), S: O(n)
def maximal_square(matrix):
    m = len(matrix)
    n = len(matrix[0])
    # side[col + 1] = side of the biggest square ending at (row, col)
    side = [0] * (n + 1)
    best = 0
    for row in range(m):
        # top-left value, saved before it is overwritten
        diag = 0
        for col in range(1, n + 1):
            top = side[col]
            if matrix[row][col - 1] == "1":
                side[col] = 1 + min(top, side[col - 1], diag)
                best = max(best, side[col])
            else:
                side[col] = 0
            diag = top
    return best * best


def test(label, matrix, want):
    got = maximal_square(matrix)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("corner-square", [['1', '1', '0'], ['1', '1', '1'], ['1', '1', '1']], 4)
    test("diagonal", [['1', '0'], ['0', '1']], 1)
    test("all-zero", [['0']], 0)


main()


# follow-up:
# 1. rectangle -> scan a histogram per row
# 2. related problem -> dp/must/unique-paths.py
