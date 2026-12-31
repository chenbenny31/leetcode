# problem:
# LC 198 House Robber (Medium)
# nums[i] >= 0 is the money in house i; never rob two adjacent houses; return the max

# clarify:
# empty -> 0
# values >= 0 -> yes
# only the amount -> yes (which houses is a follow-up)

# design:
# 1D DP, take or skip
# best(i) = max(best(i - 1), best(i - 2) + nums[i]); only the last two matter


# T: O(n), S: O(1)
def rob(nums):
    # best total up to the previous house, and up to the one before it
    prev = 0
    prev2 = 0
    for x in nums:
        cur = max(prev, prev2 + x)
        prev2 = prev
        prev = cur
    return prev


def test(label, nums, want):
    ok = rob(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], 0)
    test("one", [5], 5)
    test("two-take-larger", [1, 2], 2)
    test("skip-middle", [2, 1, 2], 4)
    test("take-middle", [1, 5, 1], 5)
    test("skip-two", [2, 1, 1, 2], 4)


main()


# ==================== follow-up 1 ====================
# standalone: dp/extend/house-robber-ii.py
# houses in a circle (LC 213) -> skip either the first or the last house

# LC 213: the first and last houses touch, so one of them is left out
def rob_circle(nums):
    if len(nums) == 1:
        return nums[0]

    def rob_range(start, end):
        prev = 0
        prev2 = 0
        for i in range(start, end):
            cur = max(prev, prev2 + nums[i])
            prev2 = prev
            prev = cur
        return prev

    n = len(nums)
    return max(rob_range(0, n - 1), rob_range(1, n))


# ==================== follow-up 2 ====================
# which houses -> keep the whole dp list, walk back from the end

# dp[i] = best over the first i houses; house i - 1 was robbed when dp[i] differs
# from dp[i - 1]. T: O(n), S: O(n)
def rob_houses(nums):
    n = len(nums)
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        take = nums[i - 1]
        if i >= 2:
            take += dp[i - 2]
        dp[i] = max(dp[i - 1], take)
    houses = []
    i = n
    while i > 0:
        if dp[i] == dp[i - 1]:
            i -= 1
        else:
            houses.append(i - 1)
            i -= 2
    houses.reverse()
    return houses


# ==================== follow-up 3 ====================
# standalone: dp/extend/house-robber-iii.py
# binary tree (LC 337) -> each node returns (best if robbed, best if skipped)

class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# LC 337: never rob a node and its child; each node returns (best if robbed, best if
# skipped) for its subtree. T: O(n), S: O(h)
def rob_tree(root):
    def dfs(node):
        if node is None:
            return (0, 0)
        left_take, left_skip = dfs(node.left)
        right_take, right_skip = dfs(node.right)
        take = node.val + left_skip + right_skip
        skip = max(left_take, left_skip) + max(right_take, right_skip)
        return (take, skip)

    return max(dfs(root))


# ==================== follow-up 4 ====================
# standalone: dp/extend/delete-and-earn.py
# delete and earn (LC 740) -> total per value, then rob over the values

# LC 740: taking x earns every copy of x and deletes all x - 1 and x + 1, so values
# act like houses in a row: total[v] = v * (count of v), then rob over v
# T: O(n + max value), S: O(max value)
def delete_and_earn(nums):
    if not nums:
        return 0
    total = [0] * (max(nums) + 1)
    for x in nums:
        total[x] += x

    # best total up to the previous house, and up to the one before it
    prev = 0
    prev2 = 0
    for x in total:
        cur = max(prev, prev2 + x)
        prev2 = prev
        prev = cur
    return prev


# follow-up:
# 5. climbing stairs (LC 70) / min cost (LC 746) -> same two-variable recurrence
