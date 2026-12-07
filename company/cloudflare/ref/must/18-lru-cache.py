# 18 · LRU Cache (Cloudflare onsite coding 2024, Medium) — LC 146
# dict + doubly linked list with sentinels; the byte-budget version is must/02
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


# ==================== follow-up 4 ====================
# scale out -> N shards by hash(key) % N, each its own LRU + lock

# N independent LRUs, each with its own lock, so threads on different shards don't
# wait; recency is per shard, so the eviction is LRU only within a shard
class ShardedLRU:
    def __init__(self, capacity, num_shards):
        # shards[i] holds the keys with hash(key) % num_shards == i
        self.shards = []
        self.locks = []
        for _ in range(num_shards):
            self.shards.append(LRUCache(capacity // num_shards))
            self.locks.append(threading.Lock())

    def get(self, key):
        i = hash(key) % len(self.shards)
        with self.locks[i]:
            return self.shards[i].get(key)

    def put(self, key, value):
        i = hash(key) % len(self.shards)
        with self.locks[i]:
            self.shards[i].put(key, value)


# ==================== follow-up 5 ====================
# least frequently used (LC 460) -> freq -> OrderedDict of keys, plus min_freq

# LC 460: evict the least frequently used key; ties -> the least recently used one
# T: O(1) per op, S: O(capacity)
class LFUCache:
    def __init__(self, capacity):
        self.cap = capacity
        # smallest freq that still has a key
        self.min_freq = 0
        # vals[key] = value; freqs[key] = num of uses
        self.vals = {}
        self.freqs = {}
        # freq_keys[f] = keys used f times, least recently used first
        self.freq_keys = {}

    # moves key from its freq to freq + 1, as the most recent there
    def touch(self, key):
        freq = self.freqs[key]
        del self.freq_keys[freq][key]
        if not self.freq_keys[freq]:
            del self.freq_keys[freq]
            if self.min_freq == freq:
                self.min_freq += 1
        self.freqs[key] = freq + 1
        if freq + 1 not in self.freq_keys:
            self.freq_keys[freq + 1] = OrderedDict()
        self.freq_keys[freq + 1][key] = True

    def get(self, key):
        if key not in self.vals:
            return -1
        self.touch(key)
        return self.vals[key]

    def put(self, key, value):
        if self.cap == 0:
            return
        if key in self.vals:
            self.vals[key] = value
            self.touch(key)
            return
        if len(self.vals) == self.cap:
            victim = self.freq_keys[self.min_freq].popitem(last=False)[0]
            if not self.freq_keys[self.min_freq]:
                del self.freq_keys[self.min_freq]
            del self.vals[victim]
            del self.freqs[victim]
        self.vals[key] = value
        self.freqs[key] = 1
        if 1 not in self.freq_keys:
            self.freq_keys[1] = OrderedDict()
        self.freq_keys[1][key] = True
        # a new key is always the least frequent
        self.min_freq = 1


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

# follow-up:
# 1. OrderedDict -> move_to_end(key) on a use, popitem(last=False) to evict
# 2. set_capacity(new_cap) -> store it, evict from the tail while size > cap
# 3. thread-safe -> one lock around get and put (get reorders the list too)
# 4. scale out -> N shards by hash(key) % N, each its own LRU + lock
# 5. least frequently used (LC 460) -> freq -> OrderedDict of keys, plus min_freq
