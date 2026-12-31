# problem:
# LC 74 Search a 2D Matrix (Medium)
# is target in a matrix whose rows are sorted and each starts above the previous
# row's end? O(log(m * n))

# clarify:
# empty matrix -> assumed m, n >= 1
# target outside the value range -> false

# design:
# binary search over m * n cells
# one sorted list of m * n; (mid // n, mid % n)


# LC 74: each row starts above the last value of the row before
# T: O(log(m * n)), S: O(1)
def search_matrix(matrix, target):
    m = len(matrix)
    n = len(matrix[0])
    lo = 0
    hi = m * n
    while lo < hi:
        mid = (lo + hi) // 2
        if matrix[mid // n][mid % n] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo < m * n and matrix[lo // n][lo % n] == target


def test(label, matrix, target, want):
    got = search_matrix(matrix, target)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", [[1, 3, 5], [7, 9, 11]], 9, True)
    test("last-cell", [[1, 3, 5], [7, 9, 11]], 11, True)
    test("gap-between-rows", [[1, 3, 5], [7, 9, 11]], 6, False)
    test("single-cell", [[4]], 5, False)


main()


# follow-up:
# 1. only row and column order -> walk from top right
# 2. related problem -> binary-search/must/first-last-position.py
