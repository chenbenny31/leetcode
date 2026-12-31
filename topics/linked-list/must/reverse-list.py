# problem:
# LC 206 Reverse Linked List (Easy)
# return the head of the reversed list

# clarify:
# empty list -> None
# in place -> relink the nodes, create none

# design:
# in-place pointer reversal
# walk the list and point each node back at the one before it


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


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


def print_list(head, want):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    print(values, "?=", want)


def main():
    cases = [
        ([], []),
        ([1], [1]),
        ([1, 2], [2, 1]),
        ([1, 2, 3], [3, 2, 1]),
    ]
    for nums, want in cases:
        head = None
        for val in reversed(nums):
            head = ListNode(val, head)
        print_list(reverse_list(head), want)


main()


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
# standalone: linked-list/extend/reverse-list-ii.py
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
# standalone: linked-list/extend/reverse-k-group.py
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
# standalone: linked-list/extend/palindrome-list.py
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


# follow-up:
# 5. swap nodes in pairs (LC 24) -> reverse_k_group(head, 2)
# 6. reorder list (LC 143) -> linked-list/must/reorder-list
