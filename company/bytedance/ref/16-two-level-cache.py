# 16 · Two-Level Cache (ByteDance AI Infra, xhs [4]) — penetration and breakdown
# TwoLevelCache(load, l1_capacity) supports get(key), put(key, value), delete(key).
# L1 is a small per-process LRU; L2 is a bigger shared cache (a dict here, Redis in
# real life). On a miss in both, call load(key) (the database), which returns None
# when the key does not exist. Handle:
#   penetration: many requests for a key that isn't in the DB -> remember "missing"
#   breakdown:   many threads miss the same hot key at once -> only one calls load
#
# clarify:
# get of a missing key -> None
# put / delete -> change both levels; writing the DB itself is the caller's job
# TTL on entries -> left out; follow-up 1
# core idea: cache a MISSING marker for absent keys; one lock per key, then re-check L2,
# so concurrent misses wait for one load.

import threading
import time
from collections import OrderedDict

# stored for keys the DB doesn't have, so repeated lookups never reach the DB
MISSING = object()


class TwoLevelCache:
    def __init__(self, load, l1_capacity):
        self.load = load
        self.l1_capacity = l1_capacity
        # l1[key] = value or MISSING, least recently used first
        self.l1 = OrderedDict()
        # l2[key] = value or MISSING (stands in for a shared cache)
        self.l2 = {}
        # guards l1, l2 and key_locks; never held during a DB call
        self.lock = threading.Lock()
        # key_locks[key] = lock held by the one thread loading key from the DB
        self.key_locks = {}

    # T: O(1) on a hit, one DB call on a miss
    def get(self, key):
        with self.lock:
            found, stored = self.lookup(key)
            if found:
                return self.unwrap(stored)
            if key not in self.key_locks:
                self.key_locks[key] = threading.Lock()
            key_lock = self.key_locks[key]

        with key_lock:
            # another thread may have loaded it while we waited for key_lock
            with self.lock:
                found, stored = self.lookup(key)
                if found:
                    return self.unwrap(stored)
            value = self.load(key)
            if value is None:
                stored = MISSING
            else:
                stored = value
            with self.lock:
                self.l2[key] = stored
                self.put_l1(key, stored)
            return value

    def put(self, key, value):
        with self.lock:
            self.l2[key] = value
            self.put_l1(key, value)

    def delete(self, key):
        with self.lock:
            self.l1.pop(key, None)
            self.l2.pop(key, None)

    # Caller holds self.lock. Returns (found, stored); an L2 hit is copied into L1.
    def lookup(self, key):
        if key in self.l1:
            self.l1.move_to_end(key)
            return True, self.l1[key]
        if key in self.l2:
            stored = self.l2[key]
            self.put_l1(key, stored)
            return True, stored
        return False, None

    def put_l1(self, key, stored):
        self.l1[key] = stored
        self.l1.move_to_end(key)
        if len(self.l1) > self.l1_capacity:
            self.l1.popitem(last=False)

    def unwrap(self, stored):
        if stored is MISSING:
            return None
        return stored


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    db = {"alice": 1, "bob": 2}
    # calls[key] = how many times the DB was asked for key
    calls = {}
    calls_lock = threading.Lock()

    def load(key):
        with calls_lock:
            calls[key] = calls.get(key, 0) + 1
        time.sleep(0.01)
        return db.get(key)

    cache = TwoLevelCache(load, 1)
    first = cache.get("alice")
    second = cache.get("alice")
    check("loads-once", first == 1 and second == 1 and calls["alice"] == 1)

    cache.get("ghost")
    cache.get("ghost")
    check("penetration", cache.get("ghost") is None and calls["ghost"] == 1)

    cache.get("bob")
    check("l1-evicted-l2-hit", "alice" not in cache.l1 and cache.get("alice") == 1
          and calls["alice"] == 1)

    cache.delete("alice")
    check("delete-reloads", cache.get("alice") == 1 and calls["alice"] == 2)

    db["hot"] = 9
    workers = []
    for _ in range(20):
        workers.append(threading.Thread(target=cache.get, args=("hot",)))
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    check("breakdown-one-load", calls["hot"] == 1)


main()

# follow-up:
# 1. TTL -> store (value, expire_at); MISSING gets a short TTL so new rows show up soon
# 2. avalanche (many keys expire together) -> add random jitter to each TTL
# 3. key_locks grows forever -> drop the lock after the load, or a fixed pool by hash
# 4. update order -> write DB, then delete the cache entry (cache-aside), not the reverse
# 5. huge key space of fake ids -> Bloom filter of real keys in front of the cache
