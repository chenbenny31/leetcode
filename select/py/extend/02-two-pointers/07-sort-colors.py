# LC 75 Sort Colors (Medium) — Dutch national flag, 3-way partition
# nums holds only 0s, 1s, 2s; sort in place
#
# clarify:
# one pass? -> yes; two-pass counting = follow-up
# library sort -> not allowed
# extra space -> O(1)
# values -> only 0, 1, 2


# core idea: [0, zero_end) = 0s, [zero_end, cur) = 1s, [cur, two_start] unseen, rest = 2s;
# swap nums[cur] into its region
# T: O(n), S: O(1)
def sort_colors(nums):
    zero_end = 0
    cur = 0
    two_start = len(nums) - 1
    while cur <= two_start:
        if nums[cur] == 0:
            # nums[zero_end] is a known 1 (or cur itself) -> cur can advance
            nums[zero_end], nums[cur] = nums[cur], nums[zero_end]
            zero_end += 1
            cur += 1

        elif nums[cur] == 2:
            # value from two_start is unseen -> cur stays
            nums[cur], nums[two_start] = nums[two_start], nums[cur]
            two_start -= 1

        else:
            cur += 1


# ==================== follow-up 1 ====================
# two passes allowed -> count 0s, 1s, 2s, then overwrite; O(n)

# T: O(n), S: O(1)
def sort_colors_counting(nums):
    counts = [0] * 3
    for val in nums:
        counts[val] += 1
    write = 0
    for color in range(3):
        for _ in range(counts[color]):
            nums[write] = color
            write += 1


# ==================== follow-up 2 ====================
# k colors 1..k (LintCode 143) -> counting sort O(n + k), or 3-way split on a mid color

# recursive split: partition around the mid color, recurse on both color halves
# T: O(n log k), S: O(log k)
def sort_k_colors(nums, k):

    def split(lo, hi, color_lo, color_hi):
        # one color, or at most one slot: already sorted
        if color_lo >= color_hi or lo >= hi:
            return
        mid = (color_lo + color_hi) // 2
        small = lo
        cur = lo
        large = hi
        while cur <= large:
            if nums[cur] < mid:
                nums[small], nums[cur] = nums[cur], nums[small]
                small += 1
                cur += 1
            elif nums[cur] > mid:
                nums[cur], nums[large] = nums[large], nums[cur]
                large -= 1
            else:
                cur += 1
        split(lo, small - 1, color_lo, mid - 1)
        split(large + 1, hi, mid + 1, color_hi)

    split(0, len(nums) - 1, 1, k)


# ==================== tests ====================


def test(label, nums, want):
    sort_colors(nums)
    print(label, "PASS" if nums == want else "FAIL")


def main():
    test("reversed", [2, 1, 0], [0, 1, 2])
    test("mixed", [1, 2, 0, 2, 1, 0], [0, 0, 1, 1, 2, 2])
    test("swap-in-two", [2, 2, 0], [0, 2, 2])
    test("single", [1], [1])


main()

# follow-up:
# 1. two passes allowed -> count 0s, 1s, 2s, then overwrite; O(n)
# 2. k colors 1..k (LintCode 143) -> counting sort O(n + k), or 3-way split on a mid color
