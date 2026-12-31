# problem:
# LC 77 Combinations
# List all choices of k distinct integers from 1 through n

# clarify:
# order -> ascending inside each combination

# design:
# record only when len(path) == k


# LC 77: every size-k subset of 1..n
# T: O(k * C(n,k)), S: O(k) plus output
def combine(n, k):
    out = []
    path = []

    def dfs(start):
        if len(path) == k:
            out.append(path[:])
            return
        # stop where too few numbers are left to reach size k
        for x in range(start, n - (k - len(path)) + 2):
            path.append(x)
            dfs(x + 1)
            path.pop()

    dfs(1)
    return out


def test(label, n, k, want):
    ok = combine(n, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("pairs", 3, 2, [[1, 2], [1, 3], [2, 3]])
    test("single", 1, 1, [[1]])


main()


# follow-up:
# 1. with replacement -> recurse from the chosen index
# 2. related problem -> backtracking/must/subsets.py
