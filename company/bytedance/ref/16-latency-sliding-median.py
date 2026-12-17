# 16 · Latency Median (LC 480 adaptation, Hard) — sorted window
# Emit the median of the last k latency samples after every arrival.
#
# clarify:
# window -> positive k, include all samples during warm-up
# even size -> lower median, at sorted index (size - 1) // 2

import heapq


def lower_bound(nums, target):
    lo = 0
    hi = len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


# T: O(nk), S: O(k)
# core idea: remove one copy of the expired sample, then insert in sorted order.
def window_medians(latencies, k):
    if k < 1:
        raise ValueError("expected positive k")
    window = []
    out = []
    for i in range(len(latencies)):
        value = latencies[i]
        if i >= k:
            expired = latencies[i - k]
            pos = lower_bound(window, expired)
            window.pop(pos)

        pos = lower_bound(window, value)
        window.insert(pos, value)
        out.append(window[(len(window) - 1) // 2])
    return out


def test(label, latencies, k, want):
    print(label, "PASS" if window_medians(latencies, k) == want else "FAIL")


def main():
    test("fill-then-slide", [5, 1, 3, 9, 2], 3, [5, 1, 3, 3, 3])
    test("duplicate-leaves", [2, 2, 2, 1], 2, [2, 2, 2, 1])


main()


# ==================== follow-up 1, 2 ====================
# Keep the lower median during warm-up. Pass 99 for nearest-rank p99.
# For LC 480 call window_medians_heaps(nums, k, standard=True).
# Each sample has a unique index so equal values can expire independently.


# Expire by index, prune stale roots and rebuild after k stale entries accumulate.
# T: O(n log k), S: O(k)  # amortized
# core idea: low holds the smallest ceil(percent * size / 100) live samples.
def window_medians_heaps(latencies, k, percent=50, standard=False):
    if standard and percent != 50:
        raise ValueError("standard mode only supports the median")
    if k < 1 or not isinstance(percent, int) or not 1 <= percent <= 100:
        raise ValueError("expected positive k and integer percent in 1..100")
    low = []   # max-heap of (-value, index)
    high = []  # min-heap of (value, index)
    # Track live low members only. Physical heap sizes include expired samples.
    in_low = set()
    out = []

    def prune(heap, left):
        while heap and heap[0][1] < left:
            heapq.heappop(heap)

    def rebuild(heap, left):
        live = []
        for entry in heap:
            if entry[1] >= left:
                live.append(entry)
        heapq.heapify(live)
        return live

    for i in range(len(latencies)):
        value = latencies[i]
        left = max(0, i - k + 1)

        # 1. Expire by index so duplicate values leave independently.
        in_low.discard(i - k)
        prune(low, left)
        prune(high, left)

        # 2. Insert on the correct side of the current split.
        if low and value <= -low[0][0]:
            heapq.heappush(low, (-value, i))
            in_low.add(i)
        else:
            heapq.heappush(high, (value, i))

        # 3. Restore the target rank with at most one move.
        size = i - left + 1
        rank = (percent * size + 99) // 100
        if len(in_low) < rank:
            val, idx = heapq.heappop(high)
            heapq.heappush(low, (-val, idx))
            in_low.add(idx)
        elif len(in_low) > rank:
            neg_val, idx = heapq.heappop(low)
            in_low.remove(idx)
            heapq.heappush(high, (-neg_val, idx))
            prune(low, left)

        # A monotone stream can bury expired values forever without compaction.
        if len(low) + len(high) > 2 * k:
            low = rebuild(low, left)
            high = rebuild(high, left)

        # 4. LC 480 waits for a full window and averages the two middle values.
        if standard and size < k:
            continue
        if standard and k % 2 == 0:
            prune(high, left)
            lower = -low[0][0]
            upper = high[0][0]
            out.append((lower + upper) / 2)
        else:
            out.append(-low[0][0])
    return out

# follow-up:
# 3. many series, approximate is fine -> fixed latency buckets (histogram) per window
