# problem:
# LC 143 Reorder List (Medium)
# reorder L0 -> L1 -> ... -> Ln into L0 -> Ln -> L1 -> Ln-1 -> ... in place

# clarify:
# change vals? -> no, relink the nodes only
# return -> nothing, the head node stays first
# empty / one or two nodes -> unchanged
# odd len -> the middle node ends up last

# design:
# middle, reverse the second half, merge
# find the middle, reverse the second half, then merge the halves alternately


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# T: O(n), S: O(1)
def reorder_list(head):
    if not head:
        return
    slow = head
    fast = head
    # slow stops at the end of the first half (the first half keeps the extra node)
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    prev = None
    cur = slow.next
    # cut the halves apart before reversing the second one
    slow.next = None
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    first = head
    second = prev
    # the second half is never longer than the first
    while second:
        first_next = first.next
        second_next = second.next
        first.next = second
        second.next = first_next
        first = first_next
        second = second_next


def print_list(head, want):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    print(values, "?=", want)


def main():
    cases = [
        ([1], [1]),
        ([1, 2], [1, 2]),
        ([1, 2, 3], [1, 3, 2]),
        ([1, 2, 3, 4, 5, 6], [1, 6, 2, 5, 3, 4]),
        ([], []),
    ]
    for nums, want in cases:
        head = None
        for val in reversed(nums):
            head = ListNode(val, head)
        reorder_list(head)
        print_list(head, want)


main()


# ==================== follow-up 1 ====================
# O(n) space -> nodes into a list, link left and right inward, the last node's next = None

# T: O(n), S: O(n)
def reorder_list_array(head):
    if not head:
        return
    nodes = []
    cur = head
    while cur:
        nodes.append(cur)
        cur = cur.next
    left = 0
    right = len(nodes) - 1
    while left < right:
        nodes[left].next = nodes[right]
        left += 1
        if left == right:
            break
        nodes[right].next = nodes[left]
        right -= 1
    nodes[left].next = None


# ==================== follow-up 2 ====================
# standalone: linked-list/extend/palindrome-list.py
# palindrome list (LC 234) -> same middle + reverse, then compare the halves

# leaves the second half reversed; reverse it again to restore. T: O(n), S: O(1)
def is_palindrome_list(head):
    if not head:
        return True
    slow = head
    fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    prev = None
    cur = slow.next
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    first = head
    second = prev
    while second:
        if first.val != second.val:
            return False
        first = first.next
        second = second.next
    return True
