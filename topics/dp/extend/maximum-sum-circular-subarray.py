# problem:
# LC 918 Maximum Sum Circular Subarray
# Find the largest sum of a nonempty circular subarray

# clarify:
# wrap -> use each position at most once

# design:
# max(best, total - min subarray), unless all are negative


# LC 918: a wrapping subarray = total - a subarray in the middle, so the best wrap is
# total - the min subarray. If all values are negative that min is the whole array
# (an empty wrap), so return the plain max
# T: O(n), S: O(1)
def max_subarray_circular(nums):
    cur_max = nums[0]
    best = nums[0]
    cur_min = nums[0]
    worst = nums[0]
    total = nums[0]
    for i in range(1, len(nums)):
        x = nums[i]
        cur_max = max(x, cur_max + x)
        best = max(best, cur_max)
        cur_min = min(x, cur_min + x)
        worst = min(worst, cur_min)
        total += x
    if best < 0:
        return best
    return max(best, total - worst)


def test(label, nums, want):
    ok = max_subarray_circular(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("wrap", [4, -2, 3], 7)
    test("negative", [-3, -2], -2)


main()


# follow-up:
# 1. indices -> save boundaries for both Kadane passes
# 2. related problem -> dp/must/maximum-subarray.py
