"""
clarify:
    uniq -> by vals, nums could have dups
    output order in any
"""

# sort, fix the first, two pointers in the right range from both ends
# T: O(n^2), S: O(1)
def three_sum(nums):
    nums = sorted(nums)
    res = []
    for first in range(len(nums) - 2):
        if first > 0 and nums[first] == nums[first - 1]:
            continue
        left = first + 1
        right = len(nums) - 1
        while left < right:
            total = nums[first] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                res.append([nums[first], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1
    return res

def test(label, got, want):
    print(label, "PASS" if sorted(got) == sorted(want) else "FAIL")


def main():
    test("3sum-example", three_sum([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]])
    test("3sum-all-zero", three_sum([0, 0, 0, 0]), [[0, 0, 0]])
    test("3sum-none", three_sum([1, 2, 3]), [])
    test("3sum-too-short", three_sum([0, 0]), [])

main()
