# LC 912 Sort an Array (Medium) — merge sort / quicksort with a 3-way partition
# return nums ascending without library sort, in O(n log n)
#
# clarify:
# in place or new array? -> return a sorted copy here
# stability needed? -> merge sort
# many dups? -> quicksort needs the 3-way partition
# guaranteed O(n log n) or average? -> guaranteed = merge sort
# extra memory? -> merge sort needs an O(n) buffer

import random


# merges the sorted halves nums[lo..mid] and nums[mid+1..hi] through buffer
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


# solution 1: merge sort; stable, guaranteed O(n log n)
# core idea: sort each half, merge the two sorted halves through a buffer
# T: O(n log n), S: O(n)
def sort_array(nums):
    nums = nums[:]
    # scratch space, same size as nums
    buffer = [0] * len(nums)

    def merge_sort(lo, hi):
        if lo >= hi:
            return
        mid = (lo + hi) // 2
        merge_sort(lo, mid)
        merge_sort(mid + 1, hi)
        merge_halves(nums, lo, mid, hi, buffer)

    merge_sort(0, len(nums) - 1)
    return nums


# solution 2: quicksort with 3-way partition; in place, not stable
# core idea: random pivot, split into < / == / > (Dutch flag), recurse on outer parts;
# the == block is final, so all-equal input stays O(n)
# T: O(n log n), S: O(log n) average; worst O(n^2) time, O(n) stack
def sort_array_quick(nums):
    nums = nums[:]

    def quick_sort(lo, hi):
        if lo >= hi:
            return
        pivot = nums[random.randint(lo, hi)]
        # [lo, smaller) < pivot, [smaller, cur) == pivot, (larger, hi] > pivot
        smaller = lo
        cur = lo
        larger = hi
        while cur <= larger:
            if nums[cur] < pivot:
                nums[cur], nums[smaller] = nums[smaller], nums[cur]
                smaller += 1
                cur += 1

            elif nums[cur] > pivot:
                # cur stays: the value swapped in is not examined yet
                nums[cur], nums[larger] = nums[larger], nums[cur]
                larger -= 1

            else:
                cur += 1
        quick_sort(lo, smaller - 1)
        quick_sort(larger + 1, hi)

    quick_sort(0, len(nums) - 1)
    return nums


# ==================== follow-up 4 ====================
# cnt inversions -> in the merge, a right value taken adds the left values waiting

# pairs i < j with nums[i] > nums[j]. T: O(n log n), S: O(n)
def count_inversions(nums):
    nums = nums[:]
    buffer = [0] * len(nums)

    def count(lo, hi):
        if lo >= hi:
            return 0
        mid = (lo + hi) // 2
        total = count(lo, mid) + count(mid + 1, hi)
        left = lo
        for right in range(mid + 1, hi + 1):
            while left <= mid and nums[left] <= nums[right]:
                left += 1
            total += mid - left + 1
        merge_halves(nums, lo, mid, hi, buffer)
        return total

    return count(0, len(nums) - 1)


# ==================== follow-up 5 ====================
# reverse pairs (LC 493) -> before each merge, 2nd ptr counts nums[i] > 2 * nums[j]

# T: O(n log n), S: O(n); C++: 2LL * nums[j]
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


# ==================== follow-up 7 ====================
# heap sort -> max-heap in place, swap top to end, sift down; O(1) space, not stable

# moves nums[root] down inside the max-heap nums[0..size)
def sift_down(nums, root, size):
    while 2 * root + 1 < size:
        child = 2 * root + 1
        if child + 1 < size and nums[child + 1] > nums[child]:
            child += 1
        if nums[root] >= nums[child]:
            return
        nums[root], nums[child] = nums[child], nums[root]
        root = child


# T: O(n log n), S: O(1); sorts in place
def heap_sort(nums):
    n = len(nums)
    for root in range(n // 2 - 1, -1, -1):
        sift_down(nums, root, n)
    for end in range(n - 1, 0, -1):
        nums[0], nums[end] = nums[end], nums[0]
        sift_down(nums, 0, end)


# ==================== follow-up 8 ====================
# values in a small range -> counting sort: counts[val - lo], walk up from lo

# T: O(n + R), S: O(R), R = max - min + 1
def counting_sort(nums):
    if not nums:
        return []
    lo = min(nums)
    hi = max(nums)
    # counts[val - lo] = num of times val appears
    counts = [0] * (hi - lo + 1)
    for val in nums:
        counts[val - lo] += 1
    out = []
    for val in range(lo, hi + 1):
        for _ in range(counts[val - lo]):
            out.append(val)
    return out


# ==================== tests ====================


def test(label, nums, want):
    ok = sort_array(nums) == want and sort_array_quick(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("reversed", [5, 4, 3, 2, 1], [1, 2, 3, 4, 5])
    test("duplicates-and-negatives", [3, -1, 3, 2, -1, 3], [-1, -1, 2, 3, 3, 3])
    test("empty", [], [])
    test("single", [7], [7])


main()

# follow-up:
# 1. why random pivot -> fixed pivot on sorted input: O(n^2) time, O(n) stack
# 2. stability -> merge sort stable (ties take left); quicksort not (long-distance swaps)
# 3. k-th largest (LC 215) -> quickselect on one side only; 10-heap/01-kth-largest
# 4. cnt inversions -> in the merge, a right value taken adds the left values waiting
# 5. reverse pairs (LC 493) -> before each merge, 2nd ptr counts nums[i] > 2 * nums[j]
# 6. sort a linked list (LC 148) -> merge sort by relinking; 06-linked-list/06-sort-list
# 7. heap sort -> max-heap in place, swap top to end, sift down; O(1) space, not stable
# 8. values in a small range -> counting sort: counts[val - lo], walk up from lo
# 9. external sort -> sort memory-sized chunks to files, k-way merge with a min-heap
