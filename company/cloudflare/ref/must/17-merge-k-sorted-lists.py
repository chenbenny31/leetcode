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
    # heads[list_id] = next unmerged node of list list_id
    heads = list(lists)
    # (val, list_id) of each non-empty head; the list id breaks ties, nodes can't compare
    heap = []
    for list_id in range(len(heads)):
        if heads[list_id]:
            heapq.heappush(heap, (heads[list_id].val, list_id))
    dummy = ListNode(0)
    tail = dummy
    while heap:
        _, list_id = heapq.heappop(heap)
        tail.next = heads[list_id]
        tail = heads[list_id]
        heads[list_id] = heads[list_id].next
        if heads[list_id]:
            heapq.heappush(heap, (heads[list_id].val, list_id))
    return dummy.next


# ==================== follow-up 1 ====================
# without a heap -> merge the lists in pairs with merge_two (LC 21); log k rounds

# dummy head; take the smaller head each step, then attach what is left
def merge_two(first, second):
    dummy = ListNode(0)
    tail = dummy
    while first and second:
        if first.val <= second.val:
            tail.next = first
            first = first.next
        else:
            tail.next = second
            second = second.next
        tail = tail.next
    if first:
        tail.next = first
    else:
        tail.next = second
    return dummy.next


# each round halves the num of lists and touches every node once
# T: O(N log k), S: O(k) for the list of heads
def merge_k_pairs(lists):
    if not lists:
        return None
    heads = list(lists)
    while len(heads) > 1:
        merged = []
        for pos in range(0, len(heads), 2):
            if pos + 1 < len(heads):
                merged.append(merge_two(heads[pos], heads[pos + 1]))
            else:
                merged.append(heads[pos])
        heads = merged
    return heads[0]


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
