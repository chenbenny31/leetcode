# problem:
# LC 160 Intersection of Two Linked Lists (Easy)
# return the first node two lists share, or None

# clarify:
# shared -> the same node by address, not an equal value
# no intersection, or an empty list -> None
# cycles -> none, assumed (given)
# lists -> not changed

# design:
# swap heads
# each pointer walks its list then the other; equal distance, so they meet


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# T: O(m + n), S: O(1)
def get_intersection_node(a, b):
    left = a
    right = b
    while left is not right:
        left = left.next if left else b
        right = right.next if right else a
    return left


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    tail = ListNode(8)
    test("shared", get_intersection_node(ListNode(1, tail), tail) is tail, True)
    test("distinct", get_intersection_node(ListNode(8), tail) is None, True)


main()


# follow-up:
# 1. no intersection -> both pointers reach None
# 2. cyclic lists -> compare cycle entries first
