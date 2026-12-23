# problem:
# LC 61 Rotate List (Medium)
# rotate the list right by k places and return the new head

# clarify:
# k above the len -> k %= len
# k = 0 or a multiple of len -> unchanged
# empty list -> None
# k < 0 -> not handled (given k >= 0)

# design:
# close into a ring, cut
# link tail to head, then cut after node len - k % len


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# T: O(L), S: O(1)
def rotate_right(head, k):
    if not head:
        return None
    tail = head
    size = 1
    while tail.next:
        tail = tail.next
        size += 1
    tail.next = head
    for _ in range(size - k % size):
        tail = tail.next
    head = tail.next
    tail.next = None
    return head


def print_list(head, want):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    print(values, "?=", want)


def main():
    cases = [
        ([1, 2, 3, 4, 5], 2, [4, 5, 1, 2, 3]),
        ([1, 2], 4, [1, 2]),
        ([1, 2, 3], 4, [3, 1, 2]),
        ([], 3, []),
    ]
    for nums, k, want in cases:
        head = None
        for val in reversed(nums):
            head = ListNode(val, head)
        print_list(rotate_right(head, k), want)


main()


# follow-up:
# 1. rotate left -> use length minus k modulo length
# 2. many rotations -> accumulate shifts before cutting
