# 04 · LRU Cache With Expiry (ByteDance AI Infra written test, xhs [4]) — LC 146 + TTL
# LRUCache(capacity). put(key, value, ttl, now) stores value until now + ttl.
# get(key, now) returns the value if it is there and now < its expiry, else -1.
# Inserting a new key into a full cache evicts the least recently used key.
#
# clarify:
# time -> passed in as an int so tests are repeatable; real code uses time.monotonic()
# capacity -> at least 1
# put on an existing key -> new value and expiry, becomes most recent
# get -> refreshes recency, not expiry; an expired key is dropped when read
# expired keys nobody reads -> still take a slot until evicted (follow-up 1)
# core idea: OrderedDict keeps recency order; expiry is checked when a key is read.

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        # entries[key] = (value, expire_at), least recently used first
        self.entries = OrderedDict()

    # T: O(1), S: O(capacity)
    def get(self, key, now):
        if key not in self.entries:
            return -1
        value, expire_at = self.entries[key]
        if now >= expire_at:
            del self.entries[key]
            return -1
        self.entries.move_to_end(key)
        return value

    # T: O(1)
    def put(self, key, value, ttl, now):
        if key in self.entries:
            del self.entries[key]
        elif len(self.entries) >= self.capacity:
            self.entries.popitem(last=False)
        self.entries[key] = (value, now + ttl)


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    cache = LRUCache(2)
    cache.put("a", 1, 10, 0)
    check("hit", cache.get("a", 5) == 1)
    check("expired-at-boundary", cache.get("a", 10) == -1)

    cache = LRUCache(2)
    cache.put("a", 1, 100, 0)
    cache.put("b", 2, 100, 0)
    cache.get("a", 1)
    cache.put("c", 3, 100, 2)
    check("evict-lru", cache.get("b", 3) == -1 and cache.get("a", 3) == 1)

    cache = LRUCache(1)
    cache.put("a", 1, 5, 0)
    cache.put("a", 2, 5, 4)
    check("update-resets-expiry", cache.get("a", 6) == 2)


main()

# follow-up:
# 1. expired keys hold slots -> heap of (expire_at, key); pop expired first when full
# 2. no OrderedDict -> dict + doubly linked list with sentinels (file 03)
# 3. many threads -> one lock around get / put; then shard by hash(key) to cut contention
# 4. budget in bytes, not count -> track total size, evict from the old end until it fits
