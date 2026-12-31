# problem:
# LC 92 Reverse Linked List II (Medium)
# reverse the nodes from position left to position right (1-indexed)

# clarify:
# 1 <= left <= right <= len -> assumed (given); not checked
# left = 1 -> the head changes; the dummy node covers it
# left = right -> unchanged

# design:
# head insertion
# walk to left - 1, reverse that run


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# T: O(n), S: O(1)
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


def print_list(head, want):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    print(values, "?=", want)


def main():
    cases = [
        ([1, 2, 3, 4, 5], 2, 4, [1, 4, 3, 2, 5]),
        ([1, 2, 3], 1, 3, [3, 2, 1]),
        ([1, 2], 2, 2, [1, 2]),
    ]
    for nums, left, right, want in cases:
        head = None
        for val in reversed(nums):
            head = ListNode(val, head)
        print_list(reverse_between(head, left, right), want)


main()


# follow-up:
# 1. every k nodes -> reverse full groups and reconnect tails
# 2. related problem -> linked-list/must/reverse-list.py
