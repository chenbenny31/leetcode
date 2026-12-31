# problem:
# LC 25 Reverse Nodes in k-Group (Hard)
# reverse the list k nodes at a time; a last group with fewer than k nodes stays as is

# clarify:
# change vals? -> no, only next pointers
# k range -> 1 <= k <= list len
# k = 1 -> unchanged
# short last group -> keeps its order

# design:
# count, then reverse group by group
# count n, then reverse n // k full groups, each hooked after prev_tail


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# T: O(n), S: O(1)
def reverse_k_group(head, k):
    n = 0
    cur = head
    while cur:
        n += 1
        cur = cur.next
    dummy = ListNode(0, head)
    # last node of the part already done
    prev_tail = dummy
    for _ in range(n // k):
        group_head = prev_tail.next
        prev = None
        cur = group_head
        for _ in range(k):
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        # prev = new group head, group_head = new group tail, cur = next group's head
        prev_tail.next = prev
        group_head.next = cur
        prev_tail = group_head
    return dummy.next


def print_list(head, want):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    print(values, "?=", want)


def main():
    cases = [
        ([1, 2, 3], 1, [1, 2, 3]),
        ([1, 2, 3], 3, [3, 2, 1]),
        ([1, 2, 3, 4, 5, 6], 3, [3, 2, 1, 6, 5, 4]),
        ([1, 2, 3, 4, 5, 6], 4, [4, 3, 2, 1, 5, 6]),
    ]
    for nums, k, want in cases:
        head = None
        for val in reversed(nums):
            head = ListNode(val, head)
        print_list(reverse_k_group(head, k), want)


main()


# ==================== follow-up 1 ====================
# reverse the short tail too -> one more reversal of the last n % k nodes

# a group is k nodes or whatever is left. T: O(n), S: O(1)
def reverse_k_group_all(head, k):
    dummy = ListNode(0, head)
    prev_tail = dummy
    while prev_tail.next:
        group_head = prev_tail.next
        prev = None
        cur = group_head
        cnt = 0
        while cur and cnt < k:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
            cnt += 1
        prev_tail.next = prev
        group_head.next = cur
        prev_tail = group_head
    return dummy.next


# ==================== follow-up 2 ====================
# recursive -> reverse the first k, group_head.next = recurse on the rest

# T: O(n), S: O(n / k) call stack
def reverse_k_group_rec(head, k):
    cur = head
    for _ in range(k):
        # fewer than k left: keep them
        if not cur:
            return head
        cur = cur.next
    prev = None
    cur = head
    for _ in range(k):
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    head.next = reverse_k_group_rec(cur, k)
    return prev

# follow-up:
# 3. swap nodes in pairs (LC 24) -> the k = 2 case
