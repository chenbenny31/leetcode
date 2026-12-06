"""
return the head of reversed linked-list

clarify:
    empty list -> None
    in-place -> relink the nodes, create once
"""

class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

# walk the list, remember the next, and point cur node back, step both cur and prev
# T: O(n), S: O(1)
def reverse_list(head):
    pred = None
    cur = head
    while cur:
        succ = cur.next
        cur.next = pred
        pred = cur
        cur = succ
    return pred

def build(vals):
    head = None
    for v in reversed(vals):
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

# recur -> rev the rest, then head.next.next = head; head.next = None
# rev between left and right -> walk to left - 1 first
# k-group rev: count k nodes, rev the group, link to next one
