# 02 · Linked List Basics (Cisco live rounds, Easy) — reverse, delete, cycle
# (1) reverse a singly linked list, iterative and recursive (LC 206)
# (2) delete the first node holding a value, return the (maybe new) head
# (3) delete a node given only a reference to it; it is never the tail (LC 237)
# (4) does the list have a cycle (LC 141)
#
# clarify:
# head may be None -> return it as is
# value not found -> list unchanged
# recursion -> one stack frame per node, so iterative is the default
# in C the unlinked node must also be freed; Python's GC does that here
# core idea: rewire next pointers in one pass; fast / slow pointers find a cycle.


class Node:
    def __init__(self, val, nxt=None):
        self.val = val
        self.next = nxt


# Point each node back at prev; prev ends as the new head. T: O(n), S: O(1).
def reverse_iter(head):
    prev = None
    cur = head
    while cur is not None:
        # save before overwriting cur.next
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


# Reverse the rest, then hang head after its old next. T: O(n), S: O(n) call stack.
def reverse_rec(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_rec(head.next)
    head.next.next = head
    head.next = None
    return new_head


# The head has no prev node, so handle it first; then stop at the node before the
# match. T: O(n), S: O(1).
def delete_value(head, val):
    if head is None:
        return head
    if head.val == val:
        return head.next
    prev = head
    while prev.next is not None and prev.next.val != val:
        prev = prev.next
    if prev.next is not None:
        prev.next = prev.next.next
    return head


# Can't reach the prev node: copy the next node here, unlink that one. T: O(1).
def delete_given_node(node):
    node.val = node.next.val
    node.next = node.next.next


# Fast moves 2, slow moves 1; inside a cycle fast catches slow. T: O(n), S: O(1).
def has_cycle(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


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


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    lst = reverse_iter(build([1, 2, 3]))
    iter_ok = to_list(lst) == [3, 2, 1]
    lst = reverse_rec(lst)
    check("reverse-both-ways", iter_ok and to_list(lst) == [1, 2, 3])

    lst = delete_value(delete_value(lst, 1), 9)
    check("delete-head-and-missing", to_list(lst) == [2, 3])
    delete_given_node(lst)
    check("delete-given-node", to_list(lst) == [3])

    no_cycle = not has_cycle(lst)
    lst.next = lst
    check("cycle", no_cycle and has_cycle(lst))


main()

# follow-up:
# 1. delete every node with val (LC 203) -> dummy head, don't stop at the first match
# 2. reverse left..right (LC 92) -> stop before left, head-insert each next node
# 3. cycle start (LC 142) -> after they meet, restart one at head, step both by 1
# 4. middle node -> slow / fast; slow is the middle when fast hits the end
# 5. doubly linked list -> fix next and prev; delete given the node needs no copy
