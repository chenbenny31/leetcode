"""
cut a singly linked list into groups of k nodes from front, rev each group, keep inside order

clarify:
    shorter last group -> stays
    k >= 1
"""

class Node:
    def __init__(self, val, nxt=None):
        self.val = val
        self.next = nxt

# cut off one group at a time, push it onto the front of result
def reverse_groups(head, k):
    new_head = None
    group_head = head
    while group_head is not None:
        # find the end of group, handle shorter
        group_tail = group_head
        for _ in range(k - 1):
            if group_tail.next is None:
                break
            group_tail = group_tail.next

        # save the next group before mutate
        group_next = group_tail.next

        # prepend the whole group
        group_tail.next = new_head
        new_head = group_head
        group_head = group_next
    return new_head

def build(vals):
    head = None
    for pos in range(len(vals) - 1, -1, -1):
        head = Node(vals[pos], head)
    return head


def to_list(head):
    out = []
    while head is not None:
        out.append(head.val)
        head = head.next
    return out


def test(label, vals, k, want):
    print(label, "PASS" if to_list(reverse_groups(build(vals), k)) == want else "FAIL")


def main():
    test("even-groups", [1, 2, 3, 4, 5, 6], 2, [5, 6, 3, 4, 1, 2])
    test("short-last-group", [1, 2, 3, 4, 5], 2, [5, 3, 4, 1, 2])
    test("k1-full-reverse", [1, 2, 3], 1, [3, 2, 1])
    test("k-over-n", [1, 2, 3], 5, [1, 2, 3])


main()
