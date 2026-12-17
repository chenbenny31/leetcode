# 13 · Prefix Cache (infra practice) — exact block keys and LRU eviction
# Count cached tokens at the start of each request, stopping at the first miss.
# Cache its full blocks, refreshing the tail first so the head is most recent.
#
# clarify:
# partial last block -> ignored
# eviction -> remove the least recently used block first
# capacity -> measured in full blocks, zero allowed
# identity -> compare exact tokens within a block and the id of its parent


class Node:
    def __init__(self, key):
        self.key = key
        self.prev = None
        self.next = None


# Only evictable blocks appear here. Oldest at the front, newest at the back.
class Recency:
    def __init__(self):
        self.nodes = {}
        self.head = Node(None)
        self.tail = Node(None)
        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, key):
        node = self.nodes[key]
        del self.nodes[key]
        node.prev.next = node.next
        node.next.prev = node.prev

    def touch(self, key):
        if key in self.nodes:
            self.remove(key)
        node = Node(key)
        self.nodes[key] = node
        node.prev = self.tail.prev
        node.next = self.tail
        node.prev.next = node
        self.tail.prev = node

    def evict(self):
        key = self.head.next.key
        self.remove(key)
        return key


# A block key compares all its tokens. In C++ use a pair with a vector and a hash.
def block_key(parent, tokens, start, block_size):
    block = []
    for i in range(start, start + block_size):
        block.append(tokens[i])
    return parent, tuple(block)


# T: O(requests + tokens), S: O(capacity * block_size)  # expected time
# core idea: give each new prefix a fresh id. A miss makes every longer prefix new.
def prefix_hits(requests, block_size, capacity):
    cache = {}  # (parent id, block tokens) -> prefix id
    lru = Recency()
    next_id = 1
    out = []
    for tokens in requests:
        # Deeper blocks cannot survive eviction because their parents are newer.
        num_blocks = min(capacity, len(tokens) // block_size)
        keys = []
        parent = 0
        hits = 0
        for i in range(num_blocks):
            start = i * block_size
            key = block_key(parent, tokens, start, block_size)
            keys.append(key)
            if key in cache:
                hits += 1
            else:
                cache[key] = next_id
                next_id += 1
            parent = cache[key]
        out.append(hits * block_size)

        # Refresh the head last so its children are evicted first.
        for i in range(len(keys) - 1, -1, -1):
            lru.touch(keys[i])
        while len(cache) > capacity:
            del cache[lru.evict()]
    return out


def test(label, requests, block_size, capacity, want):
    ok = prefix_hits(requests, block_size, capacity) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("zero-capacity", [[1], [1]], 1, 0, [0, 0])
    test("hash-collision", [[-1], [-2]], 1, 1, [0, 0])
    test("long-prefix", [[1, 2, 3], [1, 2]], 1, 1, [0, 1])
    reqs = [[1, 2, 3, 4, 5], [1, 2, 3, 4, 9, 9], [7, 7], [1, 2, 3, 4, 9, 9]]
    test("hit-then-evict-tail", reqs, 2, 3, [0, 4, 0, 4])
    test("same-block-other-prefix", [[1, 2, 3, 4], [3, 4]], 2, 3, [0, 0])


main()


# ==================== follow-up 1, 2 ====================
# Events are ("start", id, tokens) and ("finish", id). Pin every full block
# until finish. Return hit-token counts for starts or -1 on insufficient space.
# A rejected start changes nothing. On release the prefix becomes most recent.


# T: O(events + tokens), S: O(cached tokens + active request data)  # expected time
# core idea: check space before pinning hits and evicting idle blocks.
def prefix_hits_pinned(events, block_size, capacity):
    cache = {}
    refs = {}
    idle = Recency()
    active = {}  # request id -> pinned keys in prefix order
    next_id = 1
    out = []
    for event in events:
        rid = event[1]
        if event[0] == "finish":
            keys = active[rid]
            for i in range(len(keys) - 1, -1, -1):
                key = keys[i]
                refs[key] -= 1
                if refs[key] == 0:
                    idle.touch(key)
            del active[rid]
            continue

        tokens = event[2]
        num_blocks = len(tokens) // block_size
        if num_blocks > capacity:
            out.append(-1)
            continue
        keys = []
        parent = 0
        hits = 0
        # 1. Preview new ids without changing the cache.
        preview_id = next_id
        idle_hits = 0
        for i in range(num_blocks):
            start = i * block_size
            key = block_key(parent, tokens, start, block_size)
            keys.append(key)
            if key in cache:
                hits += 1
                parent = cache[key]
                if refs[key] == 0:
                    idle_hits += 1
            else:
                parent = preview_id
                preview_id += 1

        # 2. Idle hits will be pinned, so they cannot be eviction candidates.
        missing = num_blocks - hits
        to_evict = max(0, len(cache) + missing - capacity)
        available = len(idle.nodes) - idle_hits
        if to_evict > available:
            out.append(-1)
            continue

        # 3. Protect hits before evicting blocks to make room for misses.
        for key in keys:
            if key in idle.nodes:
                idle.remove(key)
        for _ in range(to_evict):
            key = idle.evict()
            del cache[key]
            del refs[key]

        # 4. Pin the entire prefix for this request.
        for key in keys:
            if key not in cache:
                cache[key] = next_id
                next_id += 1
                refs[key] = 0
            refs[key] += 1
        active[rid] = keys
        out.append(hits * block_size)
    return out

# follow-up:
# 3. many replicas -> route a request to the replica holding its prefix (file 11)
