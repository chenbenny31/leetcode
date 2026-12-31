# problem:
# LC 304 Range Sum Query 2D - Immutable (Medium)
# sumRegion(r1, c1, r2, c2): sum of the rectangle from (r1, c1) to (r2, c2), inclusive

# clarify:
# matrix changes? -> no, so precompute once
# matrix empty -> assume at least 1x1
# corners in range and r1 <= r2, c1 <= c2 -> yes

# design:
# 2D prefix sums
# big rectangle - strip above - strip left + corner removed twice


# T: O(R*C) build, O(1) per query, S: O(R*C)
class NumMatrix:
    def __init__(self, matrix):
        m = len(matrix)
        n = len(matrix[0])
        self.sums = [[0] * (n + 1) for _ in range(m + 1)]
        for r in range(m):
            row = 0
            for c in range(n):
                row += matrix[r][c]
                self.sums[r + 1][c + 1] = self.sums[r][c + 1] + row

    def sumRegion(self, r1, c1, r2, c2):
        s = self.sums
        return s[r2 + 1][c2 + 1] - s[r1][c2 + 1] - s[r2 + 1][c1] + s[r1][c1]


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    a = NumMatrix([[2, 3], [4, 5]])
    test("whole", a.sumRegion(0, 0, 1, 1), 14)
    test("single", a.sumRegion(1, 1, 1, 1), 5)


main()


# follow-up:
# 1. point updates -> use a 2D Fenwick tree
# 2. rectangle additions -> apply four corners in a difference array
