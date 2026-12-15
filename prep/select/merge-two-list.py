"""
merge two asecnd lists into one, re-link

clarify:
    empty -> return the other
    equal vals -> l1 first (stable)
"""

import heapq


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

# dummy node, append the smaller head to tail, when one run out, attch the other remain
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

    if l1:
        tail.next = l1
    else:
        tail.next = l2
    return dummy.next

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

# k lists -> min-heap of (head-val, list-idx, list-head)
def merge_k_lists(lists):
    heap = []
    for i in range(len(lists)):
        if lists[i]:
            heapq.heappush(heap, (lists[i].val, i, lists[i]))
    dummy = ListNode(0)
    tail = dummy
    while heap:
        _, i, head = heapq.heappop(heap)
        tail.next = head
        tail = tail.next
        if head.next:
            heapq.heappush(heap, (head.next.val, i, head.next))
    return dummy.next

# merge_two_recur
def merge_two_recur(l1, l2):
    if l1 is None:
        return l2
    if l2 is None:
        return l1
    if l1.val <= l2.val:
        l1.next = merge_two_recur(l1.next, l2)
        return l1
    else:
        l2.next = merge_two_recur(l1, l2.next)
        return l2

# merge two sorted array in place -> fill with back to avoid overwrite
def merge_arrays(nums1, m, nums2, n):
    first = m - 1
    second = n - 1
    for write in range(m + n - 1, -1, -1):
        if second < 0:
            break
        if first >= 0 and nums1[first] > nums2[second]:
            nums1[write] = nums1[first]
            first -= 1
        else:
            nums1[write] = nums2[second]
            second -= 1

# add two nums -> dummy + tail walk with carry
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
