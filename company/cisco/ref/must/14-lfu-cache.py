# 14 · LFU Cache (Cisco ThousandEyes phone 2026-05, Hard) — LC 460, read only
# get returns a value or -1. Put inserts or updates and evicts LFU when full.
# Break frequency ties by least recent use. Both get and updating put count as uses.
#
# clarify:
# new keys start at frequency 1
# capacity 0 -> put is a no-op

from collections import OrderedDict, defaultdict


# core idea: keep keys ordered by recency within each freq, plus the smallest freq
# T: O(1) expected per op, S: O(capacity)
class LFUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.min_freq = 0
        # entries[key] = (value, frequency).
        self.entries = {}
        # buckets[frequency] holds keys oldest first.
        self.buckets = defaultdict(OrderedDict)

    def touch(self, key, value, frequency):
        bucket = self.buckets[frequency]
        del bucket[key]
        if not bucket:
            del self.buckets[frequency]
            if frequency == self.min_freq:
                self.min_freq += 1

        frequency += 1
        self.entries[key] = (value, frequency)
        self.buckets[frequency][key] = None

    def get(self, key):
        if key not in self.entries:
            return -1
        value, frequency = self.entries[key]
        self.touch(key, value, frequency)
        return value

    def put(self, key, value):
        if self.capacity == 0:
            return
        if key in self.entries:
            _, frequency = self.entries[key]
            self.touch(key, value, frequency)
            return

        if len(self.entries) == self.capacity:
            bucket = self.buckets[self.min_freq]
            victim, _ = bucket.popitem(last=False)
            del self.entries[victim]
            if not bucket:
                del self.buckets[self.min_freq]
        self.entries[key] = (value, 1)
        self.buckets[1][key] = None
        self.min_freq = 1


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    cache = LFUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(3, 3)
    test("tie-evicts-lru", cache.get(1), -1)
    test("hit-promotes", cache.get(2), 2)
    cache.put(4, 4)
    test("evict-least-freq", cache.get(3), -1)
    cache.put(2, 20)
    test("update", cache.get(2), 20)

    cache = LFUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)
    cache.put(3, 3)
    test("update-counts-as-use", cache.get(2), -1)

    cache = LFUCache(1)
    cache.put(1, 1)
    cache.get(1)
    cache.put(2, 2)
    test("evict-after-min-freq-rises", cache.get(1), -1)
    test("new-key", cache.get(2), 2)

    cache = LFUCache(0)
    cache.put(1, 1)
    test("zero-capacity", cache.get(1), -1)


main()

# follow-up:
# 1. no OrderedDict -> one doubly linked list per frequency
# 2. LRU (LC 146) -> use one global recency list
