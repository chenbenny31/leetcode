# LC 981 Time Based Key-Value Store (Medium) — per-key history + binary search
# set(key, value, timestamp) with strictly increasing timestamps
# get(key, timestamp) = value at the largest timestamp <= the given one, or "" if none
#
# clarify:
# timestamps increasing per key or globally? -> either keeps each history sorted
# get before the first set -> ""
# missing key -> ""
# same timestamp set twice -> the later one wins (last entry <= timestamp)

import threading


# first position whose time is > timestamp
def upper_bound(entries, timestamp):
    lo = 0
    hi = len(entries)
    while lo < hi:
        mid = (lo + hi) // 2
        if entries[mid][0] <= timestamp:
            lo = mid + 1
        else:
            hi = mid
    return lo


# core idea: appends keep each key's history sorted; get = binary search for the last
# time <= timestamp
# T: O(1) set, O(log k) get, S: O(total sets), k = versions of the key
class TimeMap:
    def __init__(self):
        # store[key] = (timestamp, value) pairs in increasing timestamp order
        self.store = {}

    def set(self, key, value, timestamp):
        if key not in self.store:
            self.store[key] = []
        self.store[key].append((timestamp, value))

    def get(self, key, timestamp):
        if key not in self.store:
            return ""
        entries = self.store[key]
        pos = upper_bound(entries, timestamp)
        if pos == 0:
            return ""
        return entries[pos - 1][1]


# ==================== follow-up 1 ====================
# timestamps out of order -> insert at upper_bound; C++: ordered map per key, O(log k)

class UnorderedTimeMap(TimeMap):
    # the insert shifts the later entries: O(k) here
    def set(self, key, value, timestamp):
        if key not in self.store:
            self.store[key] = []
        entries = self.store[key]
        entries.insert(upper_bound(entries, timestamp), (timestamp, value))


# ==================== follow-up 2 ====================
# thread-safe -> one lock; a reader / writer lock lets gets run together

class ThreadSafeTimeMap(TimeMap):
    def __init__(self):
        super().__init__()
        self.lock = threading.Lock()

    def set(self, key, value, timestamp):
        with self.lock:
            super().set(key, value, timestamp)

    def get(self, key, timestamp):
        with self.lock:
            return super().get(key, timestamp)


# ==================== follow-up 3 ====================
# all values set in [start, end] -> two binary searches, copy what is between

class RangeTimeMap(TimeMap):
    def get_range(self, key, start, end):
        if key not in self.store:
            return []
        entries = self.store[key]
        # int times: the first time >= start is the first time > start - 1
        first = upper_bound(entries, start - 1)
        last = upper_bound(entries, end)
        out = []
        for pos in range(first, last):
            out.append(entries[pos][1])
        return out


# ==================== tests ====================


def main():
    store = TimeMap()
    store.set("price", "10", 5)
    store.set("price", "12", 9)
    print("before-first-empty", repr(store.get("price", 4)))
    print("between-10", store.get("price", 8))
    print("after-last-12", store.get("price", 100))
    print("missing-key-empty", repr(store.get("stock", 7)))


main()

# follow-up:
# 1. timestamps out of order -> insert at upper_bound; C++: ordered map per key, O(log k)
# 2. thread-safe -> one lock; a reader / writer lock lets gets run together
# 3. all values set in [start, end] -> two binary searches, copy what is between
