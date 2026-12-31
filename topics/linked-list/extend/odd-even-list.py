# problem:
# LC 328 Odd Even Linked List (Medium)
# move the nodes at odd positions ahead of those at even positions, O(1) space

# clarify:
# odd / even -> by position (1-indexed), not by value
# order inside each group -> kept
# empty or one node -> unchanged

# design:
# two chains
# build odd and even chains in one pass, then hang even after odd


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# T: O(L), S: O(1)
def odd_even_list(head):
    if not head:
        return None
    odd = head
    even = head.next
    first_even = even
    while even and even.next:
        odd.next = even.next
        odd = odd.next
        even.next = odd.next
        even = even.next
    odd.next = first_even
    return head


def print_list(head, want):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    print(values, "?=", want)


def main():
    cases = [
        ([1, 2, 3, 4, 5], [1, 3, 5, 2, 4]),
        ([1, 2, 3, 4], [1, 3, 2, 4]),
        ([1], [1]),
        ([], []),
    ]
    for nums, want in cases:
        head = None
        for val in reversed(nums):
            head = ListNode(val, head)
        print_list(odd_even_list(head), want)


main()


# follow-up:
# 1. group by value parity -> choose chain by node.val % 2
# 2. k groups -> maintain k tails by position modulo k
