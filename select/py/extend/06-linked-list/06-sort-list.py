# LC 148 Sort List (Medium) — merge sort on a linked list
# sort a singly linked list ascending and return the head
#
# clarify:
# target -> O(n log n) time; O(1) extra space is the problem's follow-up (solution 2)
# change vals? -> no, relink the nodes
# equal vals -> keep their order (stable)
# empty / single node -> return as is


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# splice two sorted lists behind a dummy
def merge(left, right):
    dummy = ListNode(0)
    tail = dummy
    while left and right:
        if left.val <= right.val:
            tail.next = left
            left = left.next
        else:
            tail.next = right
            right = right.next
        tail = tail.next
    if left:
        tail.next = left
    else:
        tail.next = right
    return dummy.next


# solution 1: top-down merge sort; the usual answer
# core idea: slow / fast finds the middle; sort both halves, then merge
# T: O(n log n), S: O(log n) call stack
def sort_list(head):
    if not head or not head.next:
        return head
    # fast starts one ahead so slow stops at the end of the left half
    slow = head
    fast = head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    right = slow.next
    slow.next = None
    return merge(sort_list(head), sort_list(right))


# cut off the first size nodes of head; return the head of the rest
def split(head, size):
    for _ in range(size - 1):
        if not head:
            break
        head = head.next
    if not head:
        return None
    rest = head.next
    head.next = None
    return rest


# solution 2: bottom-up merge sort; when O(1) extra space is asked
# core idea: no recursion; merge runs of size 1, 2, 4, ...
# T: O(n log n), S: O(1)
def sort_list_bottom_up(head):
    n = 0
    cur = head
    while cur:
        n += 1
        cur = cur.next
    dummy = ListNode(0, head)
    size = 1
    while size < n:
        # last node of the merged part of this pass
        tail = dummy
        cur = dummy.next
        while cur:
            left = cur
            right = split(left, size)
            cur = split(right, size)
            tail.next = merge(left, right)
            while tail.next:
                tail = tail.next
        size *= 2
    return dummy.next


# ==================== follow-up 2 ====================
# insertion sort list (LC 147) -> walk from a dummy to the spot; O(n) if sorted

# T: O(n^2) worst, O(n) on a sorted list; S: O(1)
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


# ==================== tests ====================


def build(vals):
    head = None
    for val in reversed(vals):
        head = ListNode(val, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def test(label, vals, want):
    top_down = to_list(sort_list(build(vals)))
    bottom_up = to_list(sort_list_bottom_up(build(vals)))
    ok = top_down == want and bottom_up == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("dups-odd-length", [3, 1, 2, 1, 3], [1, 1, 2, 3, 3])
    test("negatives", [0, -3, 5, -1], [-3, -1, 0, 5])
    test("single", [7], [7])
    test("empty", [], [])


main()

# follow-up:
# 1. why merge sort for lists -> merge relinks in O(1) space; quicksort is O(n^2) worst
# 2. insertion sort list (LC 147) -> walk from a dummy to the spot; O(n) if sorted
