# problem:
# LC 240 Search a 2D Matrix II
# Find target in a matrix with nondecreasing rows and columns

# clarify:
# row ranges -> can overlap

# design:
# start top right, discard a column if too large or a row if too small


# T: O(m+n), S: O(1)
def search_matrix(matrix, target):
    if not matrix:
        return False
    r = 0
    c = len(matrix[0]) - 1
    while r < len(matrix) and c >= 0:
        if matrix[r][c] == target:
            return True
        if matrix[r][c] > target:
            c -= 1
        else:
            r += 1
    return False


def test(label, matrix, target, want):
    ok = search_matrix(matrix, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    a = [[1, 4], [2, 6]]
    test("found", a, 2, True)
    test("missing", a, 3, False)
    test("empty", [], 1, False)


main()


# follow-up:
# 1. count occurrences -> subtract staircase counts for two thresholds
# 2. related problem -> binary-search/extend/search-2d-matrix.py
