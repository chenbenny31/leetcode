# 02 · Edge LRU Cache by Bytes (Cloudflare, reported, Medium) — LC 146, byte budget
# a CDN edge caches objects under a byte budget. put(key, size) inserts or updates the
# object as the most recent, then evicts least recently used objects until the total
# fits. get(key) reports a hit and refreshes recency
#
# clarify:
# object bigger than the whole budget -> not cached, and nothing is evicted for it
# put on an existing key -> the size is replaced; counts as a use
# get on a missing key -> False
# one put may evict several objects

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
