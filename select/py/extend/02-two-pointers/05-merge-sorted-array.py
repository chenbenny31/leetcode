# LC 88 Merge Sorted Array (Easy) — two pointers filling from the back
# nums1 = m sorted values + n free slots; merge sorted nums2 (n values) into it in place
#
# clarify:
# m or n = 0 -> ok
# dups across arrays -> ok
# extra space -> O(1)
# nums1 size -> exactly m + n


# core idea: fill nums1 from the back with the larger tail value; nothing unread is lost
# T: O(m + n), S: O(1)
def merge(nums1, m, nums2, n):
    # read1 / read2 = last unread slot in nums1 / nums2
    read1 = m - 1
    read2 = n - 1
    write = m + n - 1
    # stop when nums2 is used up: rest of nums1 is already in place
    while read2 >= 0:
        if read1 >= 0 and nums1[read1] > nums2[read2]:
            nums1[write] = nums1[read1]
            read1 -= 1
        else:
            nums1[write] = nums2[read2]
            read2 -= 1
        write -= 1


# ==================== follow-up 2 ====================
# descending inputs -> place the smaller tail value at the back instead

# T: O(m + n), S: O(1)
def merge_descending(nums1, m, nums2, n):
    read1 = m - 1
    read2 = n - 1
    write = m + n - 1
    while read2 >= 0:
        if read1 >= 0 and nums1[read1] < nums2[read2]:
            nums1[write] = nums1[read1]
            read1 -= 1
        else:
            nums1[write] = nums2[read2]
            read2 -= 1
        write -= 1


# ==================== follow-up 4 ====================
# squares of a sorted array (LC 977) -> ptrs at both ends, larger square to the back

# T: O(n), S: O(1) besides the output
def sorted_squares(nums):
    n = len(nums)
    out = [0] * n
    left = 0
    right = n - 1
    for write in range(n - 1, -1, -1):
        if abs(nums[left]) > abs(nums[right]):
            out[write] = nums[left] * nums[left]
            left += 1
        else:
            out[write] = nums[right] * nums[right]
            right -= 1
    return out


# ==================== tests ====================


def test(label, nums1, m, nums2, want):
    merge(nums1, m, nums2, len(nums2))
    print(label, "PASS" if nums1 == want else "FAIL")


def main():
    test("interleave", [1, 4, 0, 0], 2, [2, 3], [1, 2, 3, 4])
    test("all-smaller", [5, 6, 0], 2, [1], [1, 5, 6])
    test("empty-first", [0, 0], 0, [1, 2], [1, 2])
    test("empty-second", [3], 1, [], [3])


main()

# follow-up:
# 1. why from the back -> free slots are at the back; front fill overwrites unread nums1
# 2. descending inputs -> place the smaller tail value at the back instead
# 3. merge two sorted linked lists (LC 21) -> 06-linked-list/02-merge-two-lists
# 4. squares of a sorted array (LC 977) -> ptrs at both ends, larger square to the back
