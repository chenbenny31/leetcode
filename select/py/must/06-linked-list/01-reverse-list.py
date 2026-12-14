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


# ==================== follow-up 1 ====================
# recursive -> reverse the rest, then head.next.next = head; head.next = None

# T: O(n), S: O(n) call stack
def reverse_list_rec(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_list_rec(head.next)
    # head.next is now the tail of the reversed rest: hang head after it
    head.next.next = head
    head.next = None
    return new_head


# ==================== follow-up 2 ====================
# reverse between left and right (LC 92) -> walk to left - 1, reverse that run

# LC 92: positions left..right, 1-indexed; T: O(n), S: O(1)
def reverse_between(head, left, right):
    dummy = ListNode(0, head)
    # before = the node just before position left
    before = dummy
    for _ in range(left - 1):
        before = before.next
    # reverse right - left + 1 nodes, starting at before.next
    prev = None
    cur = before.next
    for _ in range(right - left + 1):
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    # before.next was the first node of the run and is now its last
    before.next.next = cur
    before.next = prev
    return dummy.next


# ==================== follow-up 3 ====================
# k-group (LC 25) -> count k nodes, reverse the group, link it to the next one

# LC 25: reverse each full group of k nodes; a shorter last group stays as it is
# T: O(n), S: O(1)
def reverse_k_group(head, k):
    dummy = ListNode(0, head)
    # group_prev = last node of the part already done
    group_prev = dummy
    while True:
        # kth = the k-th node after group_prev; fewer than k left -> done
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if kth is None:
                return dummy.next
        group_next = kth.next
        # reverse the group; its first node ends up pointing at group_next
        prev = group_next
        cur = group_prev.next
        while cur is not group_next:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        first = group_prev.next
        group_prev.next = kth
        group_prev = first


# ==================== follow-up 4 ====================
# palindrome list (LC 234) -> mid by slow / fast, reverse the 2nd half, compare

# LC 234: T: O(n), S: O(1); the 2nd half stays reversed, restore it if that matters
def is_palindrome_list(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    # slow = first node of the 2nd half (the middle one when the len is odd)
    second = reverse_list(slow)
    first = head
    while second:
        if first.val != second.val:
            return False
        first = first.next
        second = second.next
    return True


# ==================== tests ====================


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
# 4. palindrome list (LC 234) -> mid by slow / fast, reverse the 2nd half, compare
# 5. swap nodes in pairs (LC 24) -> reverse_k_group(head, 2)
# 6. reorder list (LC 143) -> cpp/optional/06-linked-list/04
