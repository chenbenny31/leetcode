"""
return the idx [i, j] (i < j) of nums add up to target

clarify:
    exact one answer, return [] if none
    same elem -> i != j
    neg val -> allowed
"""

# core idea: for each num look up need=target-num in visited
# T: O(n), S: O(n)
def two_sum(nums, target):
    visited = {}
    for i in range(len(nums)):
        need = target - nums[i]
        if need in visited:
            return [visited[need], i]
        visited[nums[i]] = i
    return []

def test(label, nums, target, want):
    ok = two_sum(nums, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("first-pair", [1, 2], 3, [0, 1])
    test("later-pair", [5, 1, 2], 3, [1, 2])
    test("equal-values", [3, 3], 6, [0, 1])
    test("not-itself", [3, 1], 6, [])
    test("negative", [-1, 4], 3, [0, 1])
    test("no-pair", [1, 2], 9, [])

main()

# sorted-input -> two pointer from both side, one direction step
# all pairs without dup -> sort + two-pointers skip dup vals
# count pairs -> visited[val] = cnt

def count_pairs(nums, target):
    freq = {}  # freq[val] = cnt
    total = 0
    for num in nums:
        total += freq.get(target - val, 0)
        freq[val] = freq.get(val, 0) + 1
    return total
