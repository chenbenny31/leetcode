# problem:
# LC 1011 Capacity To Ship Packages Within D Days
# Find the minimum ship capacity to finish within days

# clarify:
# order -> keep package order

# design:
# binary search capacity and greedily pack each day


# T: O(n*log(sum+1)), S: O(1)
def ship_within_days(weights, days):
    lo = max(weights)
    hi = sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        used = 1
        load = 0
        for w in weights:
            if load + w > mid:
                used += 1
                load = 0
            load += w
        if used > days:
            lo = mid + 1
        else:
            hi = mid
    return lo


def test(label, weights, days, want):
    ok = ship_within_days(weights, days) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("split", [3, 1, 2], 2, 3)
    test("one-day", [1, 2], 1, 3)


main()


# follow-up:
# 1. exact schedule -> replay packing at the chosen capacity
# 2. related problem -> binary-search/must/koko-bananas.py
