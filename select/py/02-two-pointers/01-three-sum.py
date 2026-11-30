# LC 15 3Sum (Medium) — sort, fix one, two pointers
# return every unique triplet [a, b, c] of values at different idxs with a + b + c == 0
#
# clarify:
# unique -> by values: [-1, 0, 1] once even if values repeat
# order -> each triplet ascending; triplets in any order (the test sorts)
# fewer than 3 nums -> []


# core idea: sort; fix nums[i] and find pairs summing to -nums[i] with two pointers;
# skip equal values for i and after each found pair, so no triplet repeats
# T: O(n^2), S: O(n) for the sorted copy
def three_sum(nums):
    nums = sorted(nums)
    n = len(nums)
    out = []
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        lo = i + 1
        hi = n - 1
        while lo < hi:
            total = nums[i] + nums[lo] + nums[hi]
            if total < 0:
                lo += 1
            elif total > 0:
                hi -= 1
            else:
                out.append([nums[i], nums[lo], nums[hi]])
                lo += 1
                hi -= 1
                while lo < hi and nums[lo] == nums[lo - 1]:
                    lo += 1
    return out


def test(label, nums, want):
    ok = sorted(three_sum(nums)) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("too-short", [0, 0], [])
    test("one", [-1, 0, 1], [[-1, 0, 1]])
    test("none", [1, 2, 3], [])
    test("zeros", [0, 0, 0, 0], [[0, 0, 0]])
    test("dup-in-triplet", [-1, -1, 2], [[-1, -1, 2]])
    test("dup-fixed-skipped", [-1, -1, 0, 1], [[-1, 0, 1]])
    test("two-triplets", [-2, 0, 1, 1, 2], [[-2, 0, 2], [-2, 1, 1]])


main()

# follow-up:
# 1. closest sum to target (LC 16) -> same loop, keep the best abs(total - target)
# 2. 4sum (LC 18) -> one more fixed loop, O(n^3)
# 3. count triplets with sum < target (LC 259) -> when total < target, add hi - lo
