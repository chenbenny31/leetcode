# LC 189 Rotate Array (Medium) — three reversals
# rotate nums to the right by k steps in place
#
# clarify:
# n >= 1
# k >= 0 and may exceed n -> take k % n
# in place -> the caller's list changes; O(1) extra is the improved version


# solution 1: straightforward copy; say it first
# core idea: element i moves to (i + k) % n in a copy
# T: O(n), S: O(n)
def rotate_copy(nums, k):
    n = len(nums)
    # result[(i + k) % n] = nums[i]
    result = [0] * n
    for i in range(n):
        result[(i + k) % n] = nums[i]
    for i in range(n):
        nums[i] = result[i]


# reverses nums[lo..hi) in place (C++: std::reverse)
def reverse_range(nums, lo, hi):
    left = lo
    right = hi - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1


# solution 2: three reversals; when O(1) extra space is asked
# core idea: reverse all, then reverse the first k and the rest
# T: O(n), S: O(1)
def rotate(nums, k):
    n = len(nums)
    # rotating by n is a no-op
    k %= n
    reverse_range(nums, 0, n)
    reverse_range(nums, 0, k)
    reverse_range(nums, k, n)


# ==================== follow-up 1 ====================
# rotate left by k -> reverse the first k, then the rest, then all

# T: O(n), S: O(1)
def rotate_left(nums, k):
    n = len(nums)
    k %= n
    reverse_range(nums, 0, k)
    reverse_range(nums, k, n)
    reverse_range(nums, 0, n)


# ==================== follow-up 2 ====================
# one write per value -> follow the cycles i -> (i + k) % n until n values are placed

# T: O(n), S: O(1)
def rotate_cycles(nums, k):
    n = len(nums)
    k %= n
    moved = 0
    start = 0
    while moved < n:
        cur = start
        # the value taken out of the slot before cur
        carried = nums[start]
        while True:
            nxt = (cur + k) % n
            held = nums[nxt]
            nums[nxt] = carried
            carried = held
            cur = nxt
            moved += 1
            if cur == start:
                break
        start += 1


# ==================== tests ====================


def test(label, nums, k, want):
    copied = nums[:]
    reversed_nums = nums[:]
    rotate_copy(copied, k)
    rotate(reversed_nums, k)
    ok = copied == want and reversed_nums == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("basic", [1, 2, 3, 4], 1, [4, 1, 2, 3])
    test("big-k", [1, 2, 3], 4, [3, 1, 2])
    test("zero", [1, 2], 0, [1, 2])


main()

# follow-up:
# 1. rotate left by k -> reverse the first k, then the rest, then all
# 2. one write per value -> follow the cycles i -> (i + k) % n until n values are placed
