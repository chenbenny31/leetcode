# problem:
# LC 386 Lexicographical Numbers
# List integers from 1 to n in dictionary order

# clarify:
# representation -> decimal

# design:
# DFS from 1..9 appending 0..9 while <= n (preorder)


# T: O(n), S: O(n)
def lexical_order(n):
    out = []

    def dfs(num):
        if num > n:
            return
        out.append(num)
        for digit in range(10):
            dfs(num * 10 + digit)

    for first in range(1, 10):
        dfs(first)
    return out


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("prefix", lexical_order(11)[:4], [1, 10, 11, 2])
    test("single", lexical_order(1), [1])


main()


# follow-up:
# 1. kth only -> count prefix subtree sizes
# 2. related problem -> bit-math-matrix/must/numbers-same-consecutive-differences.py
