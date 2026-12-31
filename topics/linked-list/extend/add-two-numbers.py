# problem:
# LC 2 Add Two Numbers (Medium)
# two non-negative ints as digit lists, least significant first; return the sum likewise

# clarify:
# different lens -> the shorter list counts as zeros
# final carry -> one extra node
# huge nums -> fine, added digit by digit
# result -> new nodes; inputs unchanged

# design:
# digit walk with carry
# append each digit to a dummy-headed result, carrying into the next column


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# LC 2: each list is a number, lowest digit first
# T: O(m + n), S: O(1) besides output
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


def print_list(head, want):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    print(values, "?=", want)


def main():
    cases = [
        ([3, 4], [5, 6, 7], [8, 0, 8]),
        ([9, 9], [1], [0, 0, 1]),
        ([0], [0], [0]),
    ]
    for a, b, want in cases:
        left = right = None
        for val in reversed(a):
            left = ListNode(val, left)
        for val in reversed(b):
            right = ListNode(val, right)
        print_list(add_two_numbers(left, right), want)


main()


# follow-up:
# 1. forward digits -> use one stack per input
# 2. related problem -> linked-list/must/merge-two-lists.py
