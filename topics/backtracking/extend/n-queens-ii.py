# problem:
# LC 52 N Queens II
# Count placements of n queens on an n by n board

# clarify:
# attacks -> horizontal, vertical and diagonal

# design:
# sum valid placements one row at a time, blocking columns and diagonals


# T: O(n!), S: O(n)
def total_n_queens(n):
    cols = [False] * n
    diag = [False] * (2 * n - 1)
    anti = [False] * (2 * n - 1)

    def dfs(r):
        if r == n:
            return 1
        total = 0
        for c in range(n):
            if cols[c] or diag[r + c] or anti[r - c + n - 1]:
                continue
            cols[c] = True
            diag[r + c] = True
            anti[r - c + n - 1] = True
            total += dfs(r + 1)
            cols[c] = False
            diag[r + c] = False
            anti[r - c + n - 1] = False
        return total

    return dfs(0)


def test(label, n, want):
    ok = total_n_queens(n) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("four", 4, 2)
    test("two", 2, 0)


main()


# follow-up:
# 1. list boards -> store chosen column per row
# 2. related problem -> backtracking/must/n-queens.py
