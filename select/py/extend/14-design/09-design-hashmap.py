# LC 706 Design HashMap (Easy) — separate chaining
# no built-in hash tables; put(key, value) inserts / updates, get(key) = -1 if absent,
# remove(key); keys are non-negative ints
#
# clarify:
# key range -> non-negative int, key % B is a valid slot
# expected num of keys -> picks the bucket cnt (1009 here)
# resizing needed? -> no; follow-up
# remove of a missing key -> no-op

import threading


# core idea: a fixed prime num of buckets, each a small list of [key, value], linear scan
# T: O(1) average per op, S: O(n + B), n keys, B buckets
class MyHashMap:
    def __init__(self):
        # buckets[slot] = [key, value] pairs whose key hashes to slot
        self.buckets = [[] for _ in range(1009)]

    def bucket_of(self, key):
        return self.buckets[key % len(self.buckets)]

    def put(self, key, value):
        bucket = self.bucket_of(key)
        for entry in bucket:
            # existing key: update, do not append a dup
            if entry[0] == key:
                entry[1] = value
                return
        bucket.append([key, value])

    def get(self, key):
        for entry in self.bucket_of(key):
            if entry[0] == key:
                return entry[1]
        return -1

    def remove(self, key):
        bucket = self.bucket_of(key)
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                # order inside a bucket does not matter: overwrite with the back
                bucket[i] = bucket[-1]
                bucket.pop()
                return


# ==================== follow-up 1 ====================
# grow on load -> track the key cnt; past 0.75 * B double B and reinsert all

# O(1) amortized per put
class GrowingHashMap(MyHashMap):
    def __init__(self):
        super().__init__()
        self.buckets = [[] for _ in range(8)]
        # num of keys stored
        self.cnt = 0

    def put(self, key, value):
        is_new = True
        for entry in self.bucket_of(key):
            if entry[0] == key:
                is_new = False
        super().put(key, value)
        if is_new:
            self.cnt += 1
        if self.cnt * 4 > len(self.buckets) * 3:
            old = self.buckets
            self.buckets = [[] for _ in range(len(old) * 2)]
            for bucket in old:
                for entry in bucket:
                    self.bucket_of(entry[0]).append(entry)

    def remove(self, key):
        before = len(self.bucket_of(key))
        super().remove(key)
        if len(self.bucket_of(key)) < before:
            self.cnt -= 1


# ==================== follow-up 2 ====================
# open addressing -> linear probing: cache-friendly, needs tombstones and load < ~0.7

EMPTY = -1
# a removed slot: a lookup walks past it, a put may reuse it
DELETED = -2


class ProbingHashMap:
    def __init__(self):
        self.keys = [EMPTY] * 8
        self.vals = [0] * 8
        # slots that are not EMPTY, tombstones included
        self.used = 0

    # slot holding key, or -1
    def find(self, key):
        slot = key % len(self.keys)
        # load < 0.7, so an EMPTY slot always ends the walk
        while self.keys[slot] != EMPTY:
            if self.keys[slot] == key:
                return slot
            slot = (slot + 1) % len(self.keys)
        return -1

    def put(self, key, value):
        slot = self.find(key)
        if slot >= 0:
            self.vals[slot] = value
            return
        slot = key % len(self.keys)
        while self.keys[slot] >= 0:
            slot = (slot + 1) % len(self.keys)
        if self.keys[slot] == EMPTY:
            self.used += 1
        self.keys[slot] = key
        self.vals[slot] = value
        if self.used * 10 >= len(self.keys) * 7:
            self.rebuild()

    # doubles the table and drops the tombstones
    def rebuild(self):
        old_keys = self.keys
        old_vals = self.vals
        self.keys = [EMPTY] * (len(old_keys) * 2)
        self.vals = [0] * (len(old_keys) * 2)
        self.used = 0
        for i in range(len(old_keys)):
            if old_keys[i] >= 0:
                self.put(old_keys[i], old_vals[i])

    def get(self, key):
        slot = self.find(key)
        if slot < 0:
            return -1
        return self.vals[slot]

    def remove(self, key):
        slot = self.find(key)
        if slot >= 0:
            self.keys[slot] = DELETED


# ==================== follow-up 4 ====================
# thread-safe -> one lock per stripe of buckets, so different stripes run together

class StripedHashMap(MyHashMap):
    def __init__(self):
        super().__init__()
        # locks[s] guards every bucket whose slot % 16 is s
        self.locks = []
        for _ in range(16):
            self.locks.append(threading.Lock())

    def lock_of(self, key):
        return self.locks[key % len(self.buckets) % len(self.locks)]

    def put(self, key, value):
        with self.lock_of(key):
            super().put(key, value)

    def get(self, key):
        with self.lock_of(key):
            return super().get(key)

    def remove(self, key):
        with self.lock_of(key):
            super().remove(key)


# ==================== tests ====================


def main():
    table = MyHashMap()
    table.put(1, 1)
    table.put(1, 7)
    print("update-7", table.get(1))
    table.put(1010, 5)
    print("same-bucket-5", table.get(1010))
    table.remove(1)
    print("remove-minus-1", table.get(1))
    print("neighbor-kept-5", table.get(1010))


main()

# follow-up:
# 1. grow on load -> track the key cnt; past 0.75 * B double B and reinsert all
# 2. open addressing -> linear probing: cache-friendly, needs tombstones and load < ~0.7
# 3. negative / non-int keys -> hash(key) % B; C++: hash to unsigned first
# 4. thread-safe -> one lock per stripe of buckets, so different stripes run together
