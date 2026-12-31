# problem:
# LC 147 Insertion Sort List
# Sort a singly linked list by insertion

# clarify:
# order -> ascending

# design:
# walk from a dummy to the spot; O(n) if sorted


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# T: O(n^2), S: O(1)
def insertion_sort_list(head):
    # dummy.next .. last is the sorted part
    dummy = ListNode(0, head)
    last = head
    while last and last.next:
        node = last.next
        if node.val >= last.val:
            last = node
            continue
        last.next = node.next
        prev = dummy
        while prev.next.val <= node.val:
            prev = prev.next
        node.next = prev.next
        prev.next = node
    return dummy.next


def print_list(head, want):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    print(values, "?=", want)


def main():
    cases = [
        ([2, 1, 2], [1, 2, 2]),
        ([], []),
        ([1, 2], [1, 2]),
        ([1, 3, 2], [1, 2, 3]),
    ]
    for nums, want in cases:
        head = None
        for val in reversed(nums):
            head = ListNode(val, head)
        print_list(insertion_sort_list(head), want)


main()


# follow-up:
# 1. large lists -> bottom-up merge sort
# 2. related problem -> linked-list/must/sort-list.py
