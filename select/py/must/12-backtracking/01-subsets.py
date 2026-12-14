# LC 78 Subsets (Medium) — backtracking, record every node
# nums has distinct values; return all subsets (the power set), in any order
#
# clarify:
# distinct values -> yes (duplicates are LC 90)
# the empty set -> included
# order -> any, so the test sorts


# every path is one subset; extend it only with nums[start:]
def backtrack(nums, start, path, out):
    out.append(path[:])
    for i in range(start, len(nums)):
        path.append(nums[i])
        backtrack(nums, i + 1, path, out)
        path.pop()


# core idea: each node of the recursion is a subset; a child only adds a later idx, so
# no subset comes up twice
# T: O(n * 2^n), S: O(n) besides the output
def subsets(nums):
    out = []
    backtrack(nums, 0, [], out)
    return out


# ==================== follow-up 1 ====================
# duplicates (LC 90) -> sort; skip nums[i] == nums[i - 1] when i > start

# LC 90: nums may repeat; sort, and use each value once per level
def subsets_with_dup(nums):
    nums = sorted(nums)
    out = []
    # nums picked so far on the cur branch
    path = []

    def dfs(start):
        out.append(path[:])
        for i in range(start, len(nums)):
            # the same value at the same level gives the same subsets again
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            dfs(i + 1)
            path.pop()

    dfs(0)
    return out


# ==================== follow-up 2 ====================
# bitmask -> for mask in range(1 << n), take nums[i] when bit i is set

# bit i of mask says whether nums[i] is in the subset; T: O(n * 2^n)
def subsets_bitmask(nums):
    n = len(nums)
    out = []
    for mask in range(1 << n):
        subset = []
        for i in range(n):
            if (mask >> i) & 1:
                subset.append(nums[i])
        out.append(subset)
    return out


# ==================== follow-up 3 ====================
# size k only (LC 77) -> record only when len(path) == k

# LC 77: every size-k subset of 1..n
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


# ==================== follow-up 4 ====================
# generate parentheses (LC 22) -> "(" while open < n, ")" while close < open

# LC 22: every valid str of n pairs
def generate_parentheses(n):
    out = []
    path = []

    def dfs(opened, closed):
        if len(path) == 2 * n:
            out.append("".join(path))
            return
        if opened < n:
            path.append("(")
            dfs(opened + 1, closed)
            path.pop()
        if closed < opened:
            path.append(")")
            dfs(opened, closed + 1)
            path.pop()

    dfs(0, 0)
    return out


# ==================== tests ====================


def main():
    print("empty", subsets([]))
    print("one", subsets([1]))
    print("three", subsets([1, 2, 3]))


main()

# follow-up:
# 1. duplicates (LC 90) -> sort; skip nums[i] == nums[i - 1] when i > start
# 2. bitmask -> for mask in range(1 << n), take nums[i] when bit i is set
# 3. size k only (LC 77) -> record only when len(path) == k
# 4. generate parentheses (LC 22) -> "(" while open < n, ")" while close < open
# 5. phone letter combos (LC 17) -> one choice per digit; record at the full len
# 6. palindrome partitioning (LC 131) -> cpp/optional/12-backtracking/06
