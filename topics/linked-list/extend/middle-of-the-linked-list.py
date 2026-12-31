# problem:
# LC 876 Middle of the Linked List
# Return the middle node of a singly linked list

# clarify:
# even length -> second middle

# design:
# slow is at mid when fast hits the end


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# even len -> the second of the two middle nodes
# T: O(n), S: O(1)
def middle_node(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def print_list(head, want):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    print(values, "?=", want)


def main():
    cases = [
        ([1, 2], [2]),
        ([1, 2, 3], [2, 3]),
        ([1, 2, 3, 4], [3, 4]),
    ]
    for nums, want in cases:
        head = None
        for val in reversed(nums):
            head = ListNode(val, head)
        print_list(middle_node(head), want)


main()


# follow-up:
# 1. first middle -> start fast one step ahead
# 2. related problem -> linked-list/must/list-cycle-ii.py
