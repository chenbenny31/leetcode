"""
clarify:
    get is a use -> make recent
    put on exist -> update + make recent
    cap = 0 -> no put
"""

class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
        self.expire = 0

# doubly-linked-list, O(1) remove in the mid, hash-map[key] -> node, recent=move-front, lru at tail
# T: O(1) per op, S: O(cap)
class LRUCache:
    def __init__(self, cap):
        self.cap = cap
        self.nodes = {}
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def push_front(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.nodes:
            return -1
        node = self.nodes[key]
        self.remove(node)
        self.push_front(node)
        return node.val

    def put(self, key, value):
        if self.cap == 0:
            return
        if key in self.nodes:
            node = self.nodes[key]
            node.val = value
            self.remove(node)
            self.push_front(node)
            return
        node = Node(key, value)
        self.nodes[key] = node
        self.push_front(node)
        if len(self.nodes) > self.cap:
            lru = self.tail.prev
            self.remove(lru)
            del self.nodes[lru.key]


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    cache = LRUCache(1)
    check("miss", cache.get(1) == -1)
    cache.put(1, 1)
    check("hit", cache.get(1) == 1)
    cache.put(2, 2)
    check("evict-over-cap", cache.get(1) == -1 and cache.get(2) == 2)

    cache = LRUCache(1)
    cache.put(1, 1)
    cache.put(1, 2)
    check("update-no-evict", cache.get(1) == 2)

    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.get(1)
    cache.put(3, 3)
    check("get-refreshes", cache.get(2) == -1 and cache.get(1) == 1)

    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)
    cache.put(3, 3)
    check("put-refreshes", cache.get(2) == -1 and cache.get(1) == 10)

    cache = LRUCache(0)
    cache.put(1, 1)
    check("zero-cap", cache.get(1) == -1)


main()
