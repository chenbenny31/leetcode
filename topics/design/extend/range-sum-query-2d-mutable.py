# problem:
# LC 308 Range Sum Query 2D Mutable
# Support point replacements and inclusive submatrix sums

# clarify:
# indices -> zero-based

# design:
# BIT of BITs: two nested loops, 4-corner inclusion-exclusion


# T: O(log(m+1)*log(n+1)), S: O(mn)
class NumMatrix:
    def __init__(self, matrix):
        m = len(matrix)
        n = len(matrix[0])
        self.vals = [[0] * n for _ in range(m)]
        self.tree = [[0] * (n + 1) for _ in range(m + 1)]
        for r in range(m):
            for c in range(n):
                self.update(r, c, matrix[r][c])

    def update(self, row, col, val):
        delta = val - self.vals[row][col]
        self.vals[row][col] = val
        i = row + 1
        while i < len(self.tree):
            j = col + 1
            while j < len(self.tree[0]):
                self.tree[i][j] += delta
                j += j & -j
            i += i & -i

    # sum of the first m x n block
    def prefix(self, m, n):
        total = 0
        i = m
        while i > 0:
            j = n
            while j > 0:
                total += self.tree[i][j]
                j -= j & -j
            i -= i & -i
        return total

    def sumRegion(self, row1, col1, row2, col2):
        total = self.prefix(row2 + 1, col2 + 1) - self.prefix(row1, col2 + 1)
        return total - self.prefix(row2 + 1, col1) + self.prefix(row1, col1)


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    a = NumMatrix([[1, 2]])
    test("initial", a.sumRegion(0, 0, 0, 1), 3)
    a.update(0, 0, 5)
    test("updated", a.sumRegion(0, 0, 0, 1), 7)


main()


# follow-up:
# 1. immutable matrix -> precompute 2D prefix sums
# 2. related problem -> design/must/range-sum-query-mutable.py
