# 18 · LRU Cache (Cloudflare onsite coding 2024, Medium) — LC 146
# dict + doubly linked list with sentinels
# get(key) = value or -1; put(key, value) inserts / updates, evicts the least recently
# used key when over capacity; both O(1)
#
# clarify:
# get counts as a use -> get moves the node to the front
# put on an existing key -> update + refresh
# capacity 0 -> put is a no-op
# OrderedDict allowed? -> ask; this hand-written list is what they usually want



class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
        # expire time, used only by the TTL follow-up
        self.expire = 0


# core idea: list in recency order + dict key -> node; use = move to front, evict at tail
# T: O(1) per op, S: O(capacity)
class LRUCache:
    def __init__(self, cap):
        # max items kept
        self.cap = cap
        # key -> its node in the list
        self.nodes = {}
        # sentinels: head.next = most recently used, tail.prev = least recently used
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    # unlink only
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
            # the node stores its key so the dict entry can be deleted
            del self.nodes[lru.key]


# ==================== follow-up 1 ====================
# entries expire after ttl seconds (a CDN cache) -> expire time in the node; an expired
# get removes the node and misses; expired but unread entries leave by LRU eviction

class TTLCache(LRUCache):
    def __init__(self, cap, ttl):
        super().__init__(cap)
        self.ttl = ttl

    def get(self, key, now):
        if key in self.nodes and self.nodes[key].expire <= now:
            self.remove(self.nodes[key])
            del self.nodes[key]
        return super().get(key)

    def put(self, key, value, now):
        super().put(key, value)
        if key in self.nodes:
            self.nodes[key].expire = now + self.ttl


# ==================== tests ====================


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
