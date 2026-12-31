# problem:
# LC 673 Number of Longest Increasing Subsequence (Medium)
# count the strictly increasing subsequences of nums that have the max len

# clarify:
# equal values -> never extend each other; all equal -> n
# same values at other positions -> separate subsequences
# empty input -> 0

# design:
# a second dp: num of ways to reach len dp[i]


# T: O(n^2), S: O(n)
def find_number_of_lis(nums):
    n = len(nums)
    dp = [1] * n
    ways = [1] * n
    best = 0
    for i in range(n):
        for j in range(i):
            if nums[j] >= nums[i]:
                continue
            if dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                ways[i] = ways[j]
            elif dp[j] + 1 == dp[i]:
                ways[i] += ways[j]
        best = max(best, dp[i])
    total = 0
    for i in range(n):
        if dp[i] == best:
            total += ways[i]
    return total


def test(label, nums, want):
    got = find_number_of_lis(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-ways", [1, 3, 5, 4, 7], 2)
    test("all-equal", [2, 2, 2], 3)
    test("decreasing", [5, 4, 3], 3)
    test("empty", [], 0)


main()


# follow-up:
# 1. faster count -> Fenwick tree storing length and count
# 2. related problem -> dp/must/longest-increasing-subsequence.py
