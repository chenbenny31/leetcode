# 02 · Edge LRU Cache by Bytes (extends must/18, Medium) — LC 146, byte budget
# not a reported problem: reports say "a modified LRU" / "memory-layered LRU" without
# the details; the byte budget is our guess at the modification
# a CDN edge caches objects under a byte budget. put(key, size) inserts or updates the
# object as the most recent, then evicts least recently used objects until the total
# fits. get(key) reports a hit and refreshes recency
#
# clarify:
# object bigger than the whole budget -> not cached, and nothing is evicted for it
# put on an existing key -> the size is replaced; counts as a use
# get on a missing key -> False
# one put may evict several objects

import threading
from collections import OrderedDict


# core idea: OrderedDict keeps keys by recency (last = most recent); evict from the front
# T: O(1) amortized per op, S: O(objects)
class EdgeCache:
    def __init__(self, capacity):
        # byte budget
        self.capacity = capacity
        # bytes of all cached objects
        self.used = 0
        # sizes[key] = bytes of that object; order = recency, least recent first
        self.sizes = OrderedDict()

    def get(self, key):
        if key not in self.sizes:
            return False
        self.sizes.move_to_end(key)
        return True

    def put(self, key, size):
        # an update drops the old copy first, so its bytes are not counted twice
        if key in self.sizes:
            self.used -= self.sizes[key]
            del self.sizes[key]
        # never evict others for an object that can't fit anyway
        if size > self.capacity:
            return
        self.sizes[key] = size
        self.used += size
        while self.used > self.capacity:
            _, old_size = self.sizes.popitem(last=False)
            self.used -= old_size


# ==================== follow-up 1 ====================
# plain LRU by item count (LC 146) -> evict while len(sizes) > capacity; store values

class CountLRU:
    def __init__(self, capacity):
        # max num of items
        self.capacity = capacity
        # values[key] = value; order = recency, least recent first
        self.values = OrderedDict()

    def get(self, key):
        if key not in self.values:
            return -1
        self.values.move_to_end(key)
        return self.values[key]

    def put(self, key, value):
        if self.capacity == 0:
            return
        self.values[key] = value
        self.values.move_to_end(key)
        while len(self.values) > self.capacity:
            self.values.popitem(last=False)


# ==================== follow-up 2 ====================
# no OrderedDict -> dict + doubly linked list: select/py/14-design/01-lru-cache

class Node:
    def __init__(self, key, size):
        self.key = key
        self.size = size
        self.prev = None
        self.next = None


# the byte budget on a hand-written list: head side = most recent
class ListEdgeCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.used = 0
        # nodes[key] = its node in the list
        self.nodes = {}
        # sentinels: head.next = most recently used, tail.prev = least recently used
        self.head = Node(None, 0)
        self.tail = Node(None, 0)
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
            return False
        node = self.nodes[key]
        self.remove(node)
        self.push_front(node)
        return True

    def put(self, key, size):
        if key in self.nodes:
            old = self.nodes.pop(key)
            self.remove(old)
            self.used -= old.size
        if size > self.capacity:
            return
        node = Node(key, size)
        self.nodes[key] = node
        self.push_front(node)
        self.used += size
        while self.used > self.capacity:
            lru = self.tail.prev
            self.remove(lru)
            del self.nodes[lru.key]
            self.used -= lru.size


# ==================== follow-up 3 ====================
# TTL per object -> store (size, expiry); get treats an expired one as a miss

# an expired object counts as a miss and is dropped when read; one never read again
# leaves by LRU. Evicting expired ones first would need a heap by expiry time
class TtlEdgeCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.used = 0
        # items[key] = [size, time it expires]; order = recency, least recent first
        self.items = OrderedDict()

    def drop(self, key):
        self.used -= self.items[key][0]
        del self.items[key]

    def get(self, key, now):
        if key not in self.items:
            return False
        if now >= self.items[key][1]:
            self.drop(key)
            return False
        self.items.move_to_end(key)
        return True

    def put(self, key, size, now, ttl):
        if key in self.items:
            self.drop(key)
        if size > self.capacity:
            return
        self.items[key] = [size, now + ttl]
        self.used += size
        while self.used > self.capacity:
            old = self.items.popitem(last=False)[1]
            self.used -= old[0]


# ==================== follow-up 4 ====================
# one-hit wonders flush the cache -> admit on the 2nd request, or a segmented LRU

# admit an object on its 2nd request, so a one-time scan does not flush the cache
class TwoHitEdgeCache(EdgeCache):
    def __init__(self, capacity):
        super().__init__(capacity)
        # keys asked for once and not cached; a real edge bounds this (Bloom filter)
        self.seen_once = set()

    # True on a hit; on a miss the object is cached only if it was asked for before
    def request(self, key, size):
        if self.get(key):
            return True
        if key in self.seen_once:
            self.seen_once.discard(key)
            self.put(key, size)
        else:
            self.seen_once.add(key)
        return False


# ==================== follow-up 5 ====================
# several threads -> one threading.Lock; get also writes (it moves the key)

class ThreadSafeEdgeCache(EdgeCache):
    def __init__(self, capacity):
        super().__init__(capacity)
        self.lock = threading.Lock()

    def get(self, key):
        with self.lock:
            return super().get(key)

    def put(self, key, size):
        with self.lock:
            super().put(key, size)


# ==================== tests ====================


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    miss = EdgeCache(100)
    check("miss", not miss.get("/a.css"))

    lru = EdgeCache(100)
    lru.put("/a.css", 40)
    lru.put("/b.js", 40)
    lru.get("/a.css")
    lru.put("/c.png", 40)
    refreshed = lru.get("/a.css") and not lru.get("/b.js")
    check("get-refreshes", refreshed and lru.get("/c.png"))

    big = EdgeCache(100)
    big.put("/a.css", 30)
    big.put("/b.js", 30)
    big.put("/c.png", 30)
    big.put("/hero.mp4", 80)
    gone = not big.get("/a.css") and not big.get("/b.js") and not big.get("/c.png")
    check("evicts-several", gone and big.get("/hero.mp4"))

    upd = EdgeCache(100)
    upd.put("/a.css", 40)
    upd.put("/b.js", 40)
    upd.put("/a.css", 70)
    check("update-resizes", upd.get("/a.css") and not upd.get("/b.js"))

    huge = EdgeCache(100)
    huge.put("/a.css", 40)
    huge.put("/iso.img", 500)
    check("oversized-skipped", huge.get("/a.css") and not huge.get("/iso.img"))

    exact = EdgeCache(100)
    exact.put("/a.css", 60)
    exact.put("/b.js", 40)
    check("exactly-full", exact.get("/a.css") and exact.get("/b.js"))


main()

# follow-up:
# 1. plain LRU by item count (LC 146) -> evict while len(sizes) > capacity; store values
# 2. no OrderedDict -> dict + doubly linked list: select/py/14-design/01-lru-cache
# 3. TTL per object -> store (size, expiry); get treats an expired one as a miss
# 4. one-hit wonders flush the cache -> admit on the 2nd request, or a segmented LRU
# 5. several threads -> one threading.Lock; get also writes (it moves the key)
