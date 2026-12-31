# problem:
# LC 445 Add Two Numbers II
# Sum two linked numbers in most-significant-first order

# clarify:
# carry -> prepend a node

# design:
# two stacks, build the result from the back


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# T: O(m+n), S: O(m+n)
def add_forward(l1, l2):
    first = []
    while l1:
        first.append(l1.val)
        l1 = l1.next
    second = []
    while l2:
        second.append(l2.val)
        l2 = l2.next
    head = None
    carry = 0
    while first or second or carry:
        total = carry
        if first:
            total += first.pop()
        if second:
            total += second.pop()
        carry = total // 10
        head = ListNode(total % 10, head)
    return head


def print_list(head, want):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    print(values, "?=", want)


def main():
    cases = [
        ([9], [1], [1, 0]),
        ([1, 2], [3], [1, 5]),
    ]
    for a, b, want in cases:
        left = right = None
        for val in reversed(a):
            left = ListNode(val, left)
        for val in reversed(b):
            right = ListNode(val, right)
        print_list(add_forward(left, right), want)


main()


# follow-up:
# 1. reverse order -> propagate carry in one forward pass
# 2. related problem -> bit-math-matrix/must/multiply-strings.py
