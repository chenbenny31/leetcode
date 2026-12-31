# problem:
# LC 2016 Maximum Difference Between Increasing Elements
# Maximize later minus earlier with a strictly positive result

# clarify:
# no pair -> -1

# design:
# track the smallest earlier value and the best positive difference


# T: O(n), S: O(1)
def maximum_difference(nums):
    smallest = nums[0]
    best = -1
    for num in nums:
        if num > smallest:
            best = max(best, num - smallest)
        smallest = min(smallest, num)
    return best


def test(label, nums, want):
    ok = maximum_difference(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("gain", [4, 1, 5], 4)
    test("descending", [3, 2], -1)


main()


# follow-up:
# 1. indices -> retain the lowest earlier position
# 2. related problem -> dp/must/best-time-stock.py
