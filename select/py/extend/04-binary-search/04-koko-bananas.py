# LC 875 Koko Eating Bananas (Medium) — binary search on the answer
# each hour eat up to k bananas from one pile; return min int k to finish within h hours
#
# clarify:
# h < num of piles -> no speed works; assume h >= piles (follow-up)
# small pile -> still takes the whole hour
# sizes -> total hours can exceed int (C++: long long)
# k -> integer >= 1


# hours needed at speed k; O(n)
def hours_needed(piles, k):
    hours = 0
    for pile in piles:
        # ceil(pile / k) for pile >= 1, without pile + k - 1 overflowing int in C++
        hours += (pile - 1) // k + 1
    return hours


# core idea: hours never grow as k grows -> find first feasible k in [lo, hi);
# speeds below lo are too slow, speeds from hi (max pile) on are feasible
# T: O(n log(max pile)), S: O(1)
def min_eating_speed(piles, h):
    lo = 1
    hi = max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if hours_needed(piles, mid) > h:
            # mid and every slower speed are too slow
            lo = mid + 1
        else:
            # mid is a candidate; answer is mid or slower
            hi = mid
    return lo


# ==================== follow-up 3 ====================
# max the min gap (LC 1552) -> LAST feasible: lo = mid (mid rounded up) / hi = mid - 1

# place m balls at sorted positions so the closest pair is as far apart as possible
# T: O(n log n + n log R), S: O(1) besides the sort
def max_min_gap(positions, m):
    positions = sorted(positions)
    lo = 1
    hi = positions[-1] - positions[0]
    while lo < hi:
        # round up, or lo = mid would loop forever on hi = lo + 1
        mid = (lo + hi + 1) // 2
        placed = 1
        last = positions[0]
        for pos in positions:
            if pos - last >= mid:
                placed += 1
                last = pos
        if placed >= m:
            lo = mid
        else:
            hi = mid - 1
    return lo


# ==================== follow-up 4 ====================
# cutting ribbons (LC 1891) -> last feasible len in [0, max]; lo = 0 means "none"

# longest len that yields at least k pieces. T: O(n log(max)), S: O(1)
def max_ribbon_len(ribbons, k):
    lo = 0
    hi = max(ribbons)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        pieces = 0
        for ribbon in ribbons:
            pieces += ribbon // mid
        if pieces >= k:
            lo = mid
        else:
            hi = mid - 1
    return lo


# ==================== follow-up 6 ====================
# real-valued answer -> no + 1 / - 1; halve ~100 times with lo = mid / hi = mid

# LC 774: add k stations so the largest gap is smallest. T: O(100 n), S: O(1)
def min_max_station_gap(stations, k):
    lo = 0.0
    hi = float(stations[-1] - stations[0])
    for _ in range(100):
        mid = (lo + hi) / 2
        if mid == 0:
            break
        # stations to add so that no gap is above mid
        added = 0
        for i in range(1, len(stations)):
            gap = stations[i] - stations[i - 1]
            added += int(gap / mid)
        if added > k:
            lo = mid
        else:
            hi = mid
    return hi


# ==================== tests ====================


def test(label, piles, h, want):
    ok = min_eating_speed(piles, h) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("tight", [4, 9], 3, 5)
    test("one-hour-per-pile", [4, 9], 2, 9)
    test("plenty-of-time", [4, 9], 100, 1)
    test("single-pile", [7], 3, 3)


main()

# follow-up:
# 1. how to recognize -> "min val such that check(val) passes", check monotonic in val
# 2. ship in D days (LC 1011), split array (LC 410) -> 05-split-array-largest-sum
# 3. max the min gap (LC 1552) -> LAST feasible: lo = mid (mid rounded up) / hi = mid - 1
# 4. cutting ribbons (LC 1891) -> last feasible len in [0, max]; lo = 0 means "none"
# 5. h < num of piles -> return -1 before the search
# 6. real-valued answer -> no + 1 / - 1; halve ~100 times with lo = mid / hi = mid
# 7. minimax path -> binary search the limit, BFS check; 09-advanced-graphs/04
