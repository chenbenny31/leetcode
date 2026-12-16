# Prefix cache for KV blocks (inference-infra practice, reconstructed; not reported).
# Requests arrive one by one as token lists. Only full blocks of block_size tokens are
# cached (a partial last block is not). A block is identified by its tokens AND every
# token before it, so [3, 4] after [1, 2] differs from [3, 4] at the start.
# For each request return how many tokens hit the cache: the leading run of blocks
# already cached (stop at the first miss). Then cache all of the request's full blocks
# as most recently used, its first block the most recent of all (so a request's tail
# is evicted before its head). Keep at most capacity blocks; evict least recently used.
# core idea: chained block hash (parent key, block tokens) + OrderedDict as an LRU.

from collections import OrderedDict


# Per request: hash each block with its parent key, count the leading hits, refresh.
# T: O(total tokens) dict and hash work, S: O(capacity).
def prefix_hits(requests, block_size, capacity):
    # cache = block key -> True, oldest first
    cache = OrderedDict()
    out = []
    for tokens in requests:
        keys = []
        parent = None
        full = len(tokens) // block_size
        for blk in range(full):
            start = blk * block_size
            chunk = tuple(tokens[start:start + block_size])
            parent = hash((parent, chunk))
            keys.append(parent)

        hit = 0
        for key in keys:
            if key not in cache:
                break
            hit += block_size
        out.append(hit)

        # refresh tail first, head last, so the head is the most recent
        for key in reversed(keys):
            cache[key] = True
            cache.move_to_end(key)
        while len(cache) > capacity:
            cache.popitem(last=False)

    return out


def test(label, requests, block_size, capacity, want):
    ok = prefix_hits(requests, block_size, capacity) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    reqs = [[1, 2, 3, 4, 5], [1, 2, 3, 4, 9, 9], [7, 7], [1, 2, 3, 4, 9, 9]]
    test("hit-then-evict-tail", reqs, 2, 3, [0, 4, 0, 4])
    test("same-block-other-prefix", [[1, 2, 3, 4], [3, 4]], 2, 3, [0, 0])


main()


# ==================== follow-up 1, 2 ====================
# Events are ("start", id, tokens) and ("finish", id). Pin every full block
# until finish. Return hit-token counts for starts or -1 on insufficient space.
# A rejected start changes nothing. On release the prefix becomes most recent.


# core idea: (parent id, block tokens) gives exact equality. Keep only unpinned
# blocks in the eviction list. Count the available victims before committing.
# T: O(total tokens + events) expected, S: O(cache tokens + active block references)
def prefix_hits_pinned(events, block_size, capacity):
    cache = {}
    refs = {}
    idle = OrderedDict()
    active = {}
    next_id = 1
    out = []
    for event in events:
        rid = event[1]
        if event[0] == "finish":
            for key in reversed(active.pop(rid)):
                refs[key] -= 1
                if refs[key] == 0:
                    idle[key] = True
            continue

        tokens = event[2]
        full = len(tokens) // block_size
        if full > capacity:
            out.append(-1)
            continue
        keys = []
        parent = 0
        hits = 0
        newly_pinned = 0
        for i in range(full):
            start = i * block_size
            key = (parent, tuple(tokens[start:start + block_size]))
            keys.append(key)
            if key in cache:
                hits += 1
                parent = cache[key]
                if refs[key] == 0:
                    newly_pinned += 1
            else:
                parent = next_id + i - hits
        missing = full - hits
        evict = max(0, len(cache) + missing - capacity)
        if evict > len(idle) - newly_pinned:
            out.append(-1)
            continue

        for key in keys:
            if key in idle:
                del idle[key]
        for _ in range(evict):
            key, _ = idle.popitem(last=False)
            del cache[key]
            del refs[key]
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
