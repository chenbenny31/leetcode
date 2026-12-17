# 05 · Reverse the Order of k-Groups (ByteDance MLE / RS / RE round 1, 1point3acres
# 1180698, 2025 Q4) — an LC 25 variant
# Cut a singly linked list into groups of k nodes from the front; the last group may
# be shorter. Reverse the ORDER of the groups and keep the order inside each group:
# k = 2: 1-2-3-4-5-6 -> 5-6-3-4-1-2. Relink nodes, don't copy values.
#
# clarify:
# a short last group -> stays a group (assumed; LC 25 would leave it alone)
# k <= 0 -> not allowed; k = 1 -> plain list reversal


class Node:
    def __init__(self, val, nxt=None):
        self.val = val
        self.next = nxt


# T: O(n), S: O(1)
# core idea: cut off one group at a time and push it on the front of the result.
def reverse_groups(head, k):
    new_head = None
    group_head = head
    while group_head is not None:
        # 1. Find the end of this group, including a short final group.
        group_tail = group_head
        for _ in range(k - 1):
            if group_tail.next is None:
                break
            group_tail = group_tail.next

        # 2. Save the next group before changing the tail link.
        group_next = group_tail.next

        # 3. Prepend the whole group, keeping its internal links intact.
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

# follow-up:
# 1. LC 25 itself (reverse inside each group, keep group order) -> select/py/extend/06
# 2. both: reverse inside and the order -> that is just reversing the whole list
