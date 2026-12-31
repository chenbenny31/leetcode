# problem:
# LC 493 Reverse Pairs
# Count pairs i before j where nums[i] exceeds twice nums[j]

# clarify:
# comparison -> strict

# design:
# before each merge, 2nd ptr counts nums[i] > 2 * nums[j]


def merge_halves(nums, lo, mid, hi, buffer):
    left = lo
    right = mid + 1
    write = lo
    while left <= mid and right <= hi:
        # <= takes the left half on ties -> stable
        if nums[left] <= nums[right]:
            buffer[write] = nums[left]
            left += 1
        else:
            buffer[write] = nums[right]
            right += 1
        write += 1
    while left <= mid:
        buffer[write] = nums[left]
        left += 1
        write += 1
    while right <= hi:
        buffer[write] = nums[right]
        right += 1
        write += 1
    for i in range(lo, hi + 1):
        nums[i] = buffer[i]


# T: O(n*log(n)), S: O(n)
def reverse_pairs(nums):
    nums = nums[:]
    buffer = [0] * len(nums)

    def count(lo, hi):
        if lo >= hi:
            return 0
        mid = (lo + hi) // 2
        total = count(lo, mid) + count(mid + 1, hi)
        # both halves are sorted, so right only moves forward
        right = mid + 1
        for left in range(lo, mid + 1):
            while right <= hi and nums[left] > 2 * nums[right]:
                right += 1
            total += right - (mid + 1)
        merge_halves(nums, lo, mid, hi, buffer)
        return total

    return count(0, len(nums) - 1)


def test(label, nums, want):
    ok = reverse_pairs(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("pair", [3, 1], 1)
    test("strict", [2, 1], 0)
    test("multiple", [1, 3, 2, 3, 1], 2)


main()


# follow-up:
# 1. ordinary inversions -> compare against nums[j] directly
# 2. related problem -> two-pointers/must/sort-an-array.py
