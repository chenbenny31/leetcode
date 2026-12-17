# 14 · NVLink Domains (infra practice) — union-find and best fit
# Start with n independent, free GPUs. Link domains, place jobs, or release GPUs.
# Return the selected domain id for each placement, or -1 if no domain fits.
#
# clarify:
# ("link", a, b) -> merge domains and add their free counts
# ("place", k) -> smallest free count >= k, lowest domain id on ties
# ("release", gpu, k) -> restore k GPUs in the current domain of gpu
# domain id -> smallest member, independent of the union-find root
# release -> valid even if the domain has merged since placement

import heapq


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


def best_fit(parent, free, first, need):
    best = -1
    for root in range(len(parent)):
        if parent[root] != root or free[root] < need:
            continue
        if best == -1 or (free[root], first[root]) < (free[best], first[best]):
            best = root
    return best


# T: O(n) per placement, near O(1) per link or release, S: O(n)
# core idea: store the minimum id and free count at each root.
def run(n, events):
    parent = list(range(n))
    size = [1] * n
    first = list(range(n))  # smallest GPU id in each domain
    free = [1] * n
    out = []
    for event in events:
        if event[0] == "link":
            a = find(parent, event[1])
            b = find(parent, event[2])
            if unite(parent, size, a, b):
                root = find(parent, a)
                first[root] = min(first[a], first[b])
                free[root] = free[a] + free[b]
            continue

        if event[0] == "release":
            root = find(parent, event[1])
            free[root] += event[2]
            continue

        need = event[1]
        root = best_fit(parent, free, first, need)
        if root == -1:
            out.append(-1)
            continue
        free[root] -= need
        out.append(first[root])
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


# Descend left first to find the smallest feasible c, then take its lowest id.
# Build the index in O(n log n).
# T: O(log(n + m)), S: O(n + m)  # amortized per event, m events
# core idea: leaf c stores c if any domain has c free GPUs, else zero.
def run_indexed(n, events):
    parent = list(range(n))
    size = [1] * n
    first = list(range(n))  # smallest GPU id in each domain
    free = [1] * n

    # Each leaf represents a free capacity. Each bucket breaks ties by GPU id.
    base = 1
    while base <= n:
        base *= 2
    tree = [0] * (2 * base)
    count = [0] * (n + 1)
    buckets = [[] for _ in range(n + 1)]

    # Remove the old capacity before a change, then index the new capacity.
    def update_index(root, delta):
        cap = free[root]
        count[cap] += delta
        if delta > 0:
            heapq.heappush(buckets[cap], (first[root], root))
        pos = base + cap
        tree[pos] = cap if count[cap] else 0
        while pos > 1:
            pos //= 2
            tree[pos] = max(tree[2 * pos], tree[2 * pos + 1])

    def find_fit(need):
        if tree[1] < need:
            return -1
        pos = 1
        while pos < base:
            pos *= 2
            if tree[pos] < need:
                pos += 1

        # Ignore entries left behind by a merge or capacity change.
        cap = pos - base
        heap = buckets[cap]
        while heap:
            gpu, root = heap[0]
            if parent[root] == root and free[root] == cap and first[root] == gpu:
                return root
            heapq.heappop(heap)
        return -1

    for gpu in range(n):
        update_index(gpu, 1)

    out = []
    for event in events:
        if event[0] == "link":
            a = find(parent, event[1])
            b = find(parent, event[2])
            if a == b:
                continue
            update_index(a, -1)
            update_index(b, -1)
            unite(parent, size, a, b)
            root = find(parent, a)
            first[root] = min(first[a], first[b])
            free[root] = free[a] + free[b]
        elif event[0] == "release":
            root = find(parent, event[1])
            update_index(root, -1)
            free[root] += event[2]
        else:
            need = event[1]
            root = find_fit(need)
            if root == -1:
                out.append(-1)
                continue
            out.append(first[root])
            update_index(root, -1)
            free[root] -= need
        update_index(root, 1)
    return out

# follow-up:
# 2. which GPUs exactly -> a set of free GPU ids per domain, merged small into big
# 3. instance spans two domains in one rack -> sum free per rack, then pick domains
