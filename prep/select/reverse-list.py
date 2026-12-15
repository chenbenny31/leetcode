"""
return the head of rev list

clarify:
    empty list -> None
    in-place -> relink
"""

class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

# walk the list, point each node back at prev, then step prev -> cur
def reverse_list(head):
    pred = None
    cur = head
    while cur:
        succ = cur.next
        cur.next = pred
        pred = cur
        cur = succ
    return pred

# list of values -> linked list
def build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def test(label, values, want):
    ok = to_list(reverse_list(build(values))) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], [])
    test("one", [1], [1])
    test("two", [1, 2], [2, 1])
    test("three", [1, 2, 3], [3, 2, 1])


main()

# recursive
def reverse_list_recur(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_list_recur(head.next)
    head.next.next = head # head.next point to head
    head.next = None  # head becomes new tail
    return new_head

# reverse between, walk to left - 1
def reverse_between(head, left, right):
    dummy = ListNode(0, head)
    before = dummy
    for _ in range(left - 1):
        before = before.next

    pred = None
    cur = before.next
    for _ in range(right - left + 1):
        succ = cur.next
        cur.next = pred
        pred = cur
        cur = succ
    before.next.next = cur  # before.next is now last node in rev part
    before.next = pred  # pred is the new_head of rev part
    return dummy.next

# k-groups, rev, shorter last group stays
def reverse_k_group(head, k):
    dummy = ListNode(0, head)
    group_pred = dummy  # last node of rev part
    while True:
        group_head = group_pred
        for _ in range(k):
            group_head = group_head.next
            if group_head is None:
                return dummy.next
        
        group_succ = group_head.next
        pred = group_succ
        cur = group_pred.next
        while cur is not group_succ:
            succ = cur.next
            cur.next = pred
            pred = cur
            cur = succ
        group_tail = group_pred.next  # old head become new tail
        group_pred.next = group_head  # group_head is the new group_head
        group_pred = group_tail

# palin list -> mid by slow/fast, rev the 2nd half, comp by first/second
def is_palin_list(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    second = reverse_list(slow)  # slow is head of 2nd half, mid node when odd len
    first = head
    while second:
        if first.val != second.val:
            return False
        first = first.next
        second = second.next
    return True
