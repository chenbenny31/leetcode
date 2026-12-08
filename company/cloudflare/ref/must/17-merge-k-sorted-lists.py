# 17 · Merge k Sorted Lists (Cloudflare phone screen 2025-12, Hard) — LC 23
# merge k ascending linked lists into one ascending list, reusing the nodes; return
# its head. In the report this one was explained only, not coded: say the approach
# and its T / S
#
# clarify:
# empty lists / k = 0 -> skip them / return None
# duplicates -> kept

import heapq


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# core idea: a min-heap of each list's current head; pop the smallest, push its next
# T: O(N log k), S: O(k)
def merge_k_lists(lists):
    # heads[idx] = next unmerged node of list idx
    heads = list(lists)
    # (val, list idx) of each non-empty head; the idx breaks ties, nodes can't compare
    heap = []
    for idx in range(len(heads)):
        if heads[idx]:
            heapq.heappush(heap, (heads[idx].val, idx))
    dummy = ListNode(0)
    tail = dummy
    while heap:
        _, idx = heapq.heappop(heap)
        tail.next = heads[idx]
        tail = heads[idx]
        heads[idx] = heads[idx].next
        if heads[idx]:
            heapq.heappush(heap, (heads[idx].val, idx))
    return dummy.next


# one linked list per row
def build_lists(rows):
    heads = []
    for row in rows:
        dummy = ListNode(0)
        tail = dummy
        for v in row:
            tail.next = ListNode(v)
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
