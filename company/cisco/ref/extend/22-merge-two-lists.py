# 22 · Merge Two Sorted Lists (extends must/02 and must/08, Easy) — LC 21, dummy head
# copy of `select/py/06-linked-list/02-merge-two-lists.py`
# LC 21 Merge Two Sorted Lists (Easy) — dummy head + tail
# merge two ascending lists into one ascending list by relinking their nodes
#
# clarify:
# either list empty -> return the other
# equal values -> l1's node first (stable)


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
