# problem:
# LC 24 Swap Nodes in Pairs
# Swap adjacent linked nodes without changing values

# clarify:
# odd length -> leave the final node

# design:
# reconnect each pair after a dummy predecessor


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# T: O(n), S: O(1)
def swap_pairs(head):
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next and prev.next.next:
        first = prev.next
        second = first.next
        first.next = second.next
        second.next = first
        prev.next = second
        prev = first
    return dummy.next


def print_list(head, want):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    print(values, "?=", want)


def main():
    cases = [
        ([1, 2, 3], [2, 1, 3]),
        ([], []),
    ]
    for nums, want in cases:
        head = None
        for val in reversed(nums):
            head = ListNode(val, head)
        print_list(swap_pairs(head), want)


main()


# follow-up:
# 1. groups of k -> reverse each complete block
# 2. related problem -> linked-list/extend/reverse-k-group.py
