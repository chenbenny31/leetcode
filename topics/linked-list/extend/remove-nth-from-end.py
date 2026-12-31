# problem:
# LC 19 Remove Nth Node From End of List (Medium)
# remove the n-th node from the end and return the head

# clarify:
# n -> 1..len assumed (given); not checked
# removing the head -> handled by the dummy node
# one node -> None

# design:
# two pointers n apart, start from a dummy


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# 1 <= n <= list len
# T: O(len), S: O(1)
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    lead = dummy
    for _ in range(n):
        lead = lead.next
    # trail stops on the node before the one to drop
    trail = dummy
    while lead.next:
        lead = lead.next
        trail = trail.next
    trail.next = trail.next.next
    return dummy.next


def print_list(head, want):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    print(values, "?=", want)


def main():
    cases = [
        ([1, 2, 3], 1, [1, 2]),
        ([1, 2, 3], 3, [2, 3]),
        ([1], 1, []),
    ]
    for nums, n, want in cases:
        head = None
        for val in reversed(nums):
            head = ListNode(val, head)
        print_list(remove_nth_from_end(head, n), want)


main()


# follow-up:
# 1. delete from start -> use a dummy predecessor
# 2. related problem -> linked-list/must/list-cycle-ii.py
