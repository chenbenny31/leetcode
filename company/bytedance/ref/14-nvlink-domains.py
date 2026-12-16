# NVLink domains with best-fit placement (inference-infra practice, reconstructed).
# n GPUs 0..n-1, all free, each its own domain at first. Process events in order:
# - ("link", a, b): a's and b's domains become one domain (free counts add up).
# - ("place", k): put an instance needing k GPUs inside ONE domain. Pick the domain
#   with the fewest free GPUs that is still >= k (best fit); ties -> the domain whose
#   smallest GPU id is smaller. Its free count drops by k. Output that smallest id,
#   or -1 if no domain fits.
# - ("release", gpu, k): an instance in gpu's domain gives back k GPUs.
# Return the outputs of the "place" events.
# core idea: union-find whose root is the smallest id, plus a free count per root.

import heapq


# place scans the roots: O(n) each; link / release are near O(1).
# T: O(events x n), S: O(n).
def run(n, events):
    # parent[g] = parent in the union-find tree; a root is the smallest id in its domain
    parent = list(range(n))
    # free[root] = free GPUs in that domain (only meaningful at roots)
    free = [1] * n
    out = []

    def find(g):
        root = g
        while parent[root] != root:
            root = parent[root]
        while parent[g] != root:
            up = parent[g]
            parent[g] = root
            g = up
        return root

    for ev in events:
        kind = ev[0]
        if kind == "link":
            ra = find(ev[1])
            rb = find(ev[2])
            if ra == rb:
                continue
            small = min(ra, rb)
            big = max(ra, rb)
            parent[big] = small
            free[small] += free[big]

        elif kind == "place":
            need = ev[1]
            best = -1
            for g in range(n):
                if parent[g] != g or free[g] < need:
                    continue
                if best == -1 or free[g] < free[best]:
                    best = g
            if best != -1:
                free[best] -= need
            out.append(best)

        elif kind == "release":
            root = find(ev[1])
            free[root] += ev[2]

    return out


def test(label, n, events, want):
    print(label, "PASS" if run(n, events) == want else "FAIL")


def main():
    events = [
        ("link", 0, 1),
        ("link", 2, 3),
        ("place", 2),
        ("place", 2),
        ("place", 1),
        ("release", 1, 2),
        ("link", 1, 2),
        ("place", 2),
    ]
    test("tie-full-release-merge", 4, events, [0, 2, -1, 0])
    best = [("link", 0, 1), ("link", 1, 2), ("link", 3, 4), ("place", 2)]
    test("best-fit", 5, best, [3])


main()


# ==================== follow-up 1 ====================
# Positive requests, valid releases. Index by free capacity, not by GPU id.
# Use lazy min-heaps to break ties within a capacity bucket.


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def unite(parent, size, a, b):
    a = find(parent, a)
    b = find(parent, b)
    if a == b:
        return False
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]
    return True


# core idea: leaf c stores c if any domain has c free GPUs, else zero.
# Descend left first to find the smallest feasible c, then take its lowest id.
# T: O((n + m) log(n + m + 1)) amortized, S: O(n + m) for m events
def run_indexed(n, events):
    parent = list(range(n))
    size = [1] * n
    first = list(range(n))
    free = [1] * n
    base = 1
    while base <= n:
        base *= 2
    tree = [0] * (2 * base)
    count = [0] * (n + 1)
    buckets = [[] for _ in range(n + 1)]

    def change(root, delta):
        cap = free[root]
        count[cap] += delta
        if delta > 0:
            heapq.heappush(buckets[cap], (first[root], root))
        pos = base + cap
        tree[pos] = cap if count[cap] else 0
        while pos > 1:
            pos //= 2
            tree[pos] = max(tree[2 * pos], tree[2 * pos + 1])

    for gpu in range(n):
        change(gpu, 1)
    out = []
    for ev in events:
        if ev[0] == "link":
            a = find(parent, ev[1])
            b = find(parent, ev[2])
            if a == b:
                continue
            change(a, -1)
            change(b, -1)
            unite(parent, size, a, b)
            root = find(parent, a)
            first[root] = min(first[a], first[b])
            free[root] = free[a] + free[b]
        elif ev[0] == "release":
            root = find(parent, ev[1])
            change(root, -1)
            free[root] += ev[2]
        else:
            need = ev[1]
            if tree[1] < need:
                out.append(-1)
                continue
            pos = 1
            while pos < base:
                pos *= 2
                if tree[pos] < need:
                    pos += 1
            cap = pos - base
            heap = buckets[cap]
            while True:
                gpu, root = heap[0]
                if parent[root] == root and free[root] == cap and first[root] == gpu:
                    break
                heapq.heappop(heap)
            out.append(gpu)
            change(root, -1)
            free[root] -= need
        change(root, 1)
    return out

# follow-up:
# 2. which GPUs exactly -> a set of free GPU ids per domain, merged small into big
# 3. instance spans two domains in one rack -> sum free per rack, then pick domains
