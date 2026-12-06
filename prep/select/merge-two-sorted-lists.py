"""
merge two ascend lists into one

clarify:
    either empty -> return the other
    equal vals -> l1's node first
"""

class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

# use dummy node, append smaller head to tail, attach the rest if one runs out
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

# k lists -> min-heap of (val, list-idx, node) OR recur merge-two
# recur -> smaller head's next = merge(the rest), return the smaller head
