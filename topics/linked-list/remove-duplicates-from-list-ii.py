# problem:
# LC 82 Remove Duplicates from Sorted List II (Medium)
# delete every value that occurs more than once from a sorted list

# clarify:
# dup values -> all copies go, not all but one
# input -> sorted (given), so equal values are adjacent
# empty list, or every value repeated -> None

# design:
# skip runs
# prev stays on the last kept node; a node equal to its next starts a run


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# T: O(L), S: O(1)
def delete_duplicates(head):
    dummy = ListNode(0, head)
    prev = dummy
    while head:
        end = head
        while end.next and end.next.val == head.val:
            end = end.next
        if end is head:
            prev = head
        else:
            prev.next = end.next
        head = end.next
    return dummy.next


def print_list(head, want):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    print(values, "?=", want)


def main():
    cases = [
        ([1, 1, 2, 3, 3], [2]),
        ([1, 2, 2], [1]),
        ([4, 4, 4], []),
        ([1, 2, 3], [1, 2, 3]),
    ]
    for nums, want in cases:
        head = None
        for val in reversed(nums):
            head = ListNode(val, head)
        print_list(delete_duplicates(head), want)


main()


# follow-up:
# 1. keep one -> link the first node of each run
# 2. unsorted values -> count first, filter on the second pass
