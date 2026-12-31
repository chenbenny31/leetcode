# problem:
# LC 141 Linked List Cycle (Easy)
# return true if the list has a cycle

# clarify:
# empty list, or one node without a loop -> false
# one node pointing to itself -> true
# dup values -> fine; nodes are compared by address
# list -> not changed

# design:
# Floyd slow / fast
# return True at the first meeting


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# T: O(n), S: O(1)
def has_cycle(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False


def test(label, nums, pos, want):
    nodes = [ListNode(x) for x in nums]
    for i in range(1, len(nodes)):
        nodes[i - 1].next = nodes[i]
    if pos >= 0:
        nodes[-1].next = nodes[pos]
    head = nodes[0] if nodes else None
    got = has_cycle(head)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("cycle-to-head", [1, 2, 3], 0, True)
    test("cycle-to-middle", [1, 2, 3, 4], 2, True)
    test("no-cycle", [1, 2, 3], -1, False)
    test("empty", [], -1, False)


main()


# follow-up:
# 1. entry node -> reset one pointer to head after meeting
# 2. related problem -> linked-list/must/list-cycle-ii.py
