# LC 206 Reverse Linked List (Easy) — in-place pointer reversal
# return the head of the reversed list
#
# clarify:
# empty list -> None
# in place -> relink the nodes, create none


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# core idea: walk the list and point each node back at the one before it
# T: O(n), S: O(1)
def reverse_list(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


# list of values -> linked list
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


def test(label, values, want):
    ok = to_list(reverse_list(build(values))) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], [])
    test("one", [1], [1])
    test("two", [1, 2], [2, 1])
    test("three", [1, 2, 3], [3, 2, 1])


main()

# follow-up:
# 1. recursive -> reverse the rest, then head.next.next = head; head.next = None
# 2. reverse between left and right (LC 92) -> walk to left - 1, reverse that run
# 3. k-group (LC 25) -> count k nodes, reverse the group, link it to the next one
