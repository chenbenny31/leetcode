# LC 21 Merge Two Sorted Lists (Easy) — dummy head + tail
# merge two ascending lists into one ascending list by relinking their nodes
#
# clarify:
# either list empty -> return the other
# equal values -> l1's node first (stable)

import heapq


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# core idea: a dummy node; append the smaller head to the tail; when one list runs out,
# attach the rest of the other
# T: O(m + n), S: O(1)
def merge_two_lists(l1, l2):
    dummy = ListNode(0)
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    # the rest of the other list is already sorted
    if l1:
        tail.next = l1
    else:
        tail.next = l2
    return dummy.next


# ==================== follow-up 1 ====================
# k lists (LC 23) -> min-heap of (val, list idx, node)

# LC 23: T: O(N log k), S: O(k)
def merge_k_lists(lists):
    # (val, list idx, node); the idx breaks ties, so two nodes are never compared
    heap = []
    for i in range(len(lists)):
        if lists[i]:
            heapq.heappush(heap, (lists[i].val, i, lists[i]))
    dummy = ListNode(0)
    tail = dummy
    while heap:
        _, i, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next


# ==================== follow-up 2 ====================
# recursive -> the smaller head's next = merge(the rest); return the smaller head

# T: O(m + n), S: O(m + n) call stack
def merge_two_rec(l1, l2):
    if l1 is None:
        return l2
    if l2 is None:
        return l1
    if l1.val <= l2.val:
        l1.next = merge_two_rec(l1.next, l2)
        return l1
    l2.next = merge_two_rec(l1, l2.next)
    return l2


# ==================== follow-up 3 ====================
# two sorted arrays in place (LC 88) -> fill from the back

# LC 88: nums1 holds m values, then n free slots; fill from the back so no value of
# nums1 is overwritten before it is read. T: O(m + n), S: O(1)
def merge_arrays(nums1, m, nums2, n):
    i = m - 1
    j = n - 1
    for k in range(m + n - 1, -1, -1):
        # nums2 used up: the rest of nums1 is already in place
        if j < 0:
            break
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1


# ==================== follow-up 4 ====================
# add two numbers (LC 2) -> the same dummy + tail walk with a carry

# LC 2: each list is a number, lowest digit first. T: O(m + n), S: O(1) besides output
def add_two_numbers(l1, l2):
    dummy = ListNode(0)
    tail = dummy
    carry = 0
    while l1 or l2 or carry:
        total = carry
        if l1:
            total += l1.val
            l1 = l1.next
        if l2:
            total += l2.val
            l2 = l2.next
        carry = total // 10
        tail.next = ListNode(total % 10)
        tail = tail.next
    return dummy.next


# ==================== tests ====================


def build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def test(label, a, b, want):
    ok = to_list(merge_two_lists(build(a), build(b))) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("both-empty", [], [], [])
    test("first-empty", [], [1], [1])
    test("second-empty", [1], [], [1])
    test("interleave", [1, 3], [2], [1, 2, 3])
    test("equal-values", [1], [1], [1, 1])
    test("one-runs-out", [1, 2], [3, 4], [1, 2, 3, 4])


main()

# follow-up:
# 1. k lists (LC 23) -> min-heap of (val, list idx, node)
# 2. recursive -> the smaller head's next = merge(the rest); return the smaller head
# 3. two sorted arrays in place (LC 88) -> fill from the back
# 4. add two numbers (LC 2) -> the same dummy + tail walk with a carry
# 5. sort a list (LC 148) -> split at mid, sort halves, merge; cpp/optional
