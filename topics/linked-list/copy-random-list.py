# problem:
# LC 138 Copy List with Random Pointer (Medium)
# node has next + random (any node or None); return a deep copy
# no pointer of the copy may point into the original

# clarify:
# random None or self -> ok, the dict handles both
# dup vals -> key by node, not val
# original -> must end up unchanged
# O(1) extra space -> follow-up (weave)

# design:
# pass 1 copies every node, pass 2 wires next + random through the dict


class Node:
    def __init__(self, val, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random


# T: O(n), S: O(n)
def copy_random_list(head):
    # original node -> its copy; None -> None
    copy_of = {None: None}
    cur = head
    while cur:
        copy_of[cur] = Node(cur.val)
        cur = cur.next
    cur = head
    while cur:
        copy_of[cur].next = copy_of[cur.next]
        copy_of[cur].random = copy_of[cur.random]
        cur = cur.next
    return copy_of[head]


def test(label, vals, rnd):
    nodes = [Node(val) for val in vals]
    for i, node in enumerate(nodes):
        if i + 1 < len(nodes):
            node.next = nodes[i + 1]
        if rnd[i] >= 0:
            node.random = nodes[rnd[i]]

    head = nodes[0] if nodes else None
    cur = copy_random_list(head)
    copies = []
    while cur:
        copies.append(cur)
        cur = cur.next

    ok = len(copies) == len(nodes) and set(nodes).isdisjoint(copies)
    for chain in (nodes, copies):
        for i, node in enumerate(chain):
            nxt = chain[i + 1] if i + 1 < len(chain) else None
            target = chain[rnd[i]] if rnd[i] >= 0 else None
            if node.val != vals[i] or node.next is not nxt or node.random is not target:
                ok = False
    print(label, "PASS" if ok else "FAIL")


def main():
    test("random-links", [7, 13, 11], [2, -1, 0])
    test("self-random", [5], [0])
    test("dup-values", [3, 3, 3], [-1, 0, -1])
    test("empty", [], [])


main()


# ==================== follow-up 1 ====================
# O(1) extra space -> weave A -> A' -> B -> B'; X'.random = X.random.next; unweave

# T: O(n), S: O(1) besides the copy
def copy_random_list_weave(head):
    if not head:
        return None
    cur = head
    while cur:
        cur.next = Node(cur.val, cur.next)
        cur = cur.next.next
    cur = head
    while cur:
        if cur.random:
            cur.next.random = cur.random.next
        cur = cur.next.next
    # split the woven list back into original and copy
    copy_head = head.next
    cur = head
    while cur:
        twin = cur.next
        cur.next = twin.next
        if twin.next:
            twin.next = twin.next.next
        cur = cur.next
    return copy_head


# ==================== follow-up 2 ====================
# one pass -> get_copy(node) creates the copy on first use; call for cur, next, random

def get_copy(copy_of, node):
    if node is None:
        return None
    if node not in copy_of:
        copy_of[node] = Node(node.val)
    return copy_of[node]


# T: O(n), S: O(n)
def copy_random_list_one_pass(head):
    # original node -> its copy
    copy_of = {}
    cur = head
    while cur:
        node = get_copy(copy_of, cur)
        node.next = get_copy(copy_of, cur.next)
        node.random = get_copy(copy_of, cur.random)
        cur = cur.next
    return get_copy(copy_of, head)

# follow-up:
# 3. clone graph (LC 133) -> clone-graph: same original -> copy dict, DFS / BFS
# 4. copy a binary tree with random (LC 1485) -> same dict over a tree walk
