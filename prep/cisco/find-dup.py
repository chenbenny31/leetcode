"""
nums has n + 1 int in [1, n], one val repeats could be multi times
return the dup without modifying nums, in O(1) space
"""

# Floyd's cycle detection, cycle entry is dup
# T: O(n), S: O91)
def find_duplicate(nums):
    slow = nums[0]
    fast = nums[nums[0]]
    while slow != fast:
        slow = nums[slow]
        fast = nums[nums[fast]]

    slow = 0
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow

# T: O(nlogn), S: O(1)
def find_duplicate_binary(nums):
    lo = 1
    hi = len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        count = 0
        for num in nums:
            if num <= mid:
                count += 1

        if count > mid:
            hi = mid
        else:
            lo = mid + 1
    return lo

def test(label, nums, want):
    original = nums[:]
    got = find_duplicate(nums)
    print(label, "PASS" if got == want and nums == original else "FAIL")


def main():
    test("smallest-array", [1, 1], 1)
    test("duplicate-at-end", [1, 2, 3, 3], 3)
    test("duplicate-at-start", [2, 2, 1], 2)
    test("all-same", [3, 3, 3, 3], 3)


main()
