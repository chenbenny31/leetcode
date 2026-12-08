"""
clarify:
    empty list, k=0 -> skip, return None
    dup -> keep
"""

import heapq

class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

# min-heap of each list's cur head, pop the min, push its nxt
# T: O(nlog k), S: O(k)
def merge_k_lists(lists):
    heads = list(lists)
    heap = []  # (head-val, list-id), min-heap
    for list_id in range(len(heads)):
        if heads[list_id]:
            heapq.heappush(heap, (heads[list_id].val, list_id))
    dummy = ListNode(0)
    tail = dummy
    while heap:
        _, list_id = heapq.heappop(heap)
        tail.next = heads[list_id]
        tail = tail.next
        heads[list_id] = heads[list_id].next
        if heads[list_id]:
            heapq.heappush(heap, (heads[list_id].val, list_id))
    return dummy.next

# one linked list per row
def build_lists(rows):
    heads = []
    for row in rows:
        dummy = ListNode(0)
        tail = dummy
        for val in row:
            tail.next = ListNode(val)
            tail = tail.next
        heads.append(dummy.next)
    return heads


def to_values(head):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values


def test(label, rows, want):
    got = to_values(merge_k_lists(build_lists(rows)))
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("three-lists", [[1, 4], [2, 3], [0, 5]], [0, 1, 2, 3, 4, 5])
    test("dups", [[1, 1], [1]], [1, 1, 1])
    test("empty-list", [[1], []], [1])
    test("single-list", [[2, 6, 9]], [2, 6, 9])
    test("no-lists", [], [])


main()
