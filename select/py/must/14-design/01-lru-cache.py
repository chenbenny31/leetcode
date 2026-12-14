# LC 146 LRU Cache (Medium) — dict + doubly linked list with sentinels
# get(key) = value or -1; put(key, value) inserts / updates, evicts the least recently
# used key when over capacity; both O(1)
#
# clarify:
# get counts as a use -> get moves the node to the front
# put on an existing key -> update + refresh
# capacity 0 -> put is a no-op
# OrderedDict allowed? -> ask; this hand-written list is what they usually want

import threading
from collections import OrderedDict


class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
        # expire time, only for follow-up 6
        self.expire = 0


# core idea: list in recency order + dict key -> node; use = move to front, evict at tail
# T: O(1) per op, S: O(capacity)
class LRUCache:
    def __init__(self, capacity):
        # max items kept
        self.cap = capacity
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
# OrderedDict -> move_to_end(key) on a use, popitem(last=False) to evict

class OrderedLRU:
    def __init__(self, capacity):
        self.cap = capacity
        # items[key] = value; order = recency, least recent first
        self.items = OrderedDict()

    def get(self, key):
        if key not in self.items:
            return -1
        self.items.move_to_end(key)
        return self.items[key]

    def put(self, key, value):
        if self.cap == 0:
            return
        self.items[key] = value
        self.items.move_to_end(key)
        if len(self.items) > self.cap:
            self.items.popitem(last=False)


# ==================== follow-up 2 ====================
# set_capacity(new_cap) -> store it, evict from the tail while size > cap

class ResizableLRU(LRUCache):
    # a smaller capacity evicts from the tail right away
    def set_capacity(self, cap):
        self.cap = cap
        while len(self.nodes) > self.cap:
            lru = self.tail.prev
            self.remove(lru)
            del self.nodes[lru.key]


# ==================== follow-up 3 ====================
# thread-safe -> one lock around get and put (get reorders the list too)

# get takes the lock too: it moves the node, so it writes the list
class ThreadSafeLRU(LRUCache):
    def __init__(self, capacity):
        super().__init__(capacity)
        self.lock = threading.Lock()

    def get(self, key):
        with self.lock:
            return super().get(key)

    def put(self, key, value):
        with self.lock:
            super().put(key, value)


# ==================== follow-up 5 ====================
# least frequently used (LC 460) -> freq -> its own recency list, plus min_freq

# LC 460: evict the least frequently used key; ties -> the least recently used one
class LFUNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        # num of uses so far
        self.freq = 1
        self.prev = None
        self.next = None


# doubly linked list with two sentinels: front = most recent, back = least recent
class DList:
    def __init__(self):
        self.head = LFUNode(0, 0)
        self.tail = LFUNode(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def push_front(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
        self.size += 1

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1

    def pop_back(self):
        node = self.tail.prev
        self.remove(node)
        return node


# core idea: one recency list per freq + the smallest freq in use; a use moves the node
# to the front of the next freq's list; evict the back of the min freq's list
# T: O(1) per op, S: O(capacity)
class LFUCache:
    def __init__(self, capacity):
        self.cap = capacity
        # smallest freq that still has a node
        self.min_freq = 0
        # nodes[key] = its node (value, freq, place in its freq's list)
        self.nodes = {}
        # lists[f] = DList of the nodes used f times; no empty lists are kept
        self.lists = {}

    # moves node from its freq's list to the front of the freq + 1 list
    def touch(self, node):
        old = self.lists[node.freq]
        old.remove(node)
        if old.size == 0:
            del self.lists[node.freq]
            if self.min_freq == node.freq:
                self.min_freq += 1
        node.freq += 1
        if node.freq not in self.lists:
            self.lists[node.freq] = DList()
        self.lists[node.freq].push_front(node)

    def get(self, key):
        if key not in self.nodes:
            return -1
        node = self.nodes[key]
        self.touch(node)
        return node.val

    def put(self, key, value):
        if self.cap == 0:
            return
        if key in self.nodes:
            node = self.nodes[key]
            node.val = value
            self.touch(node)
            return
        if len(self.nodes) == self.cap:
            lst = self.lists[self.min_freq]
            victim = lst.pop_back()
            if lst.size == 0:
                del self.lists[self.min_freq]
            del self.nodes[victim.key]
        node = LFUNode(key, value)
        self.nodes[key] = node
        if 1 not in self.lists:
            self.lists[1] = DList()
        self.lists[1].push_front(node)
        # a new key is always the least frequent
        self.min_freq = 1


# ==================== follow-up 6 ====================
# entries expire after ttl -> expire time in the node; an expired get drops it

# the caller passes now; expired entries nobody reads leave by LRU eviction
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


def main():
    cache = LRUCache(2)
    print("miss", cache.get(1))
    cache.put(1, 1)
    cache.put(2, 2)
    print("hit-1", cache.get(1))
    cache.put(3, 3)
    print("evicted-2", cache.get(2))
    cache.put(1, 10)
    cache.put(4, 4)
    print("updated-1-kept", cache.get(1))
    print("evicted-3", cache.get(3))

    zero = LRUCache(0)
    zero.put(1, 1)
    print("zero-cap-miss", zero.get(1))


main()

# follow-up:
# 1. OrderedDict -> move_to_end(key) on a use, popitem(last=False) to evict
# 2. set_capacity(new_cap) -> store it, evict from the tail while size > cap
# 3. thread-safe -> one lock around get and put (get reorders the list too)
# 4. scale out -> N shards by hash(key) % N, each its own LRU + lock
# 5. least frequently used (LC 460) -> freq -> its own recency list, plus min_freq
# 6. entries expire after ttl -> expire time in the node; an expired get drops it
