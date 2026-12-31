# problem:
# LC 382 Linked List Random Node (Medium)
# getRandom returns the value of a node picked uniformly at random

# clarify:
# empty list -> not allowed; head->val is read
# list len -> never needed; each call walks the whole list

# design:
# reservoir sampling
# reservoir: keep the i-th item with prob 1 / i


import random


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


# uniform over the list in one pass
# T: O(n), S: O(1)
def random_node_val(head):
    seen = 0
    picked = 0
    while head:
        seen += 1
        if random.randint(1, seen) == 1:
            picked = head.val
        head = head.next
    return picked


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("single", random_node_val(ListNode(7)), 7)
    test("member", random_node_val(ListNode(2, ListNode(4))) in (2, 4), True)


main()


# follow-up:
# 1. sample k nodes -> keep a reservoir of k candidates
# 2. very long list of unknown len, no extra space -> reservoir sampling, as above
# 3. related problem -> design/must/shuffle-an-array.py
