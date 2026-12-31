# problem:
# LC 46 Permutations (Medium)
# nums has distinct values; return all orderings, in any order

# clarify:
# distinct values -> yes (duplicates are LC 47)
# empty -> one empty ordering
# order -> any, so the test sorts

# design:
# backtracking with a used list
# choose -> recurse -> unchoose; used[i] marks the nums already in the path


# fill the next position with every unused num
def backtrack(nums, used, path, out):
    if len(path) == len(nums):
        out.append(path[:])
        return
    for i in range(len(nums)):
        if used[i]:
            continue
        used[i] = True
        path.append(nums[i])
        backtrack(nums, used, path, out)
        path.pop()
        used[i] = False


# T: O(n * n!), S: O(n) besides the output
def permute(nums):
    out = []
    used = [False] * len(nums)
    backtrack(nums, used, [], out)
    return out


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("empty", permute([]), [[]])
    test("single", permute([1]), [[1]])
    test("pair", sorted(permute([1, 2])), [[1, 2], [2, 1]])
    test("count", len(permute([1, 2, 3])), 6)


main()


# ==================== follow-up 1 ====================
# standalone: backtracking/extend/permutations-ii.py
# duplicates (LC 47) -> sort; skip i if nums[i] == nums[i - 1] and not used[i - 1]

# LC 47: nums may repeat
def permute_unique(nums):
    nums = sorted(nums)
    out = []
    path = []
    used = [False] * len(nums)

    def dfs():
        if len(path) == len(nums):
            out.append(path[:])
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            # equal values go in idx order only: if the copy at i - 1 is not in the
            # path yet, this branch repeats one already taken
            if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                continue
            used[i] = True
            path.append(nums[i])
            dfs()
            path.pop()
            used[i] = False

    dfs()
    return out


# ==================== follow-up 2 ====================
# standalone: two-pointers/extend/next-permutation.py
# next permutation (LC 31) -> find the drop from the right, swap, reverse the tail

# LC 31: in place; the last permutation wraps to the first. T: O(n), S: O(1)
def next_permutation(nums):
    # the rightmost i with nums[i] < nums[i + 1]; right of i nothing increases
    i = len(nums) - 2
    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1
    if i >= 0:
        # the rightmost value larger than nums[i] is the smallest such value
        j = len(nums) - 1
        while nums[j] <= nums[i]:
            j -= 1
        nums[i], nums[j] = nums[j], nums[i]
    # the tail is in decreasing order; reversing it makes it the smallest
    left = i + 1
    right = len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1


# ==================== follow-up 3 ====================
# standalone: backtracking/extend/permutation-sequence.py
# k-th permutation (LC 60) -> pick each digit by k // (n - 1)!

# LC 60: the k-th (1-indexed) permutation of 1..n as a str; T: O(n^2), S: O(n)
def get_permutation(n, k):
    # digits still unused, in order
    digits = []
    for d in range(1, n + 1):
        digits.append(str(d))
    # fact = (n - 1)! = num of permutations that share one first digit
    fact = 1
    for i in range(2, n):
        fact *= i
    # 0-indexed from here
    k -= 1
    out = []
    for left in range(n - 1, -1, -1):
        out.append(digits.pop(k // fact))
        k = k % fact
        if left > 0:
            fact //= left
    return "".join(out)


# ==================== follow-up 4 ====================
# no used list -> swap each later num into position start, recurse, swap back

# T: O(n * n!), S: O(n) besides the output; the output order is not sorted
def permute_swap(nums):
    nums = nums[:]
    out = []

    def dfs(start):
        if start == len(nums):
            out.append(nums[:])
            return
        for i in range(start, len(nums)):
            nums[start], nums[i] = nums[i], nums[start]
            dfs(start + 1)
            nums[start], nums[i] = nums[i], nums[start]

    dfs(0)
    return out
