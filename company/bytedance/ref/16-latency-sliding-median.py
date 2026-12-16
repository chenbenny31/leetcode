# Sliding-window latency median (LC 480 in monitoring words). latencies arrive one by
# one (ints, ms). After each sample, output the median of the last k samples, or of
# all samples while fewer than k have arrived. For an even count use the lower median
# (index (size - 1) // 2 of the sorted window), so the output stays an int.
# core idea: keep the window sorted with bisect; drop the sample that leaves the window.

import bisect
import heapq


# insort / pop are O(k) list shifts. T: O(n k), S: O(k).
def window_medians(latencies, k):
    # window = the last k samples, sorted
    window = []
    out = []
    for pos in range(len(latencies)):
        bisect.insort(window, latencies[pos])
        if pos >= k:
            gone = latencies[pos - k]
            window.pop(bisect.bisect_left(window, gone))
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


# core idea: low holds the smallest ceil(percent * size / 100) live samples.
# Expire by index, prune stale roots and rebuild after k stale entries accumulate.
# T: O(n log(k + 1)) amortized, S: O(k) excluding output
def window_medians_heaps(latencies, k, percent=50, *, standard=False):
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

    for i, value in enumerate(latencies):
        left = max(0, i - k + 1)
        in_low.discard(i - k)
        prune(low, left)
        prune(high, left)

        # When low is empty, insert into high before choosing the new minimum.
        # A single arrival and expiry require at most one move.
        if low and value <= -low[0][0]:
            heapq.heappush(low, (-value, i))
            in_low.add(i)
        else:
            heapq.heappush(high, (value, i))

        size = i - left + 1
        target = (percent * size + 99) // 100
        if len(in_low) < target:
            x, idx = heapq.heappop(high)
            heapq.heappush(low, (-x, idx))
            in_low.add(idx)
        elif len(in_low) > target:
            neg, idx = heapq.heappop(low)
            in_low.remove(idx)
            heapq.heappush(high, (-neg, idx))
            prune(low, left)

        # A monotone stream can bury expired values forever without compaction.
        if len(low) + len(high) > 2 * k:
            low = rebuild(low, left)
            high = rebuild(high, left)
        # LC 480 waits for a full window and averages the two central values.
        if standard and size < k:
            continue
        if standard and k % 2 == 0:
            prune(high, left)
            out.append((-low[0][0] + high[0][0]) / 2)
        else:
            out.append(-low[0][0])
    return out

# follow-up:
# 3. many series, approximate is fine -> fixed latency buckets (histogram) per window
