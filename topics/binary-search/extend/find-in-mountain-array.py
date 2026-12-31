# problem:
# LC 1095 Find in Mountain Array
# Return the first index of target in a strict mountain array via get and length

# clarify:
# missing -> -1

# design:
# find peak then binary search the rising side before the falling side


# T: O(log(n)), S: O(1)
def find_in_mountain_array(target, mountain):
    n = mountain.length()
    lo = 0
    hi = n - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if mountain.get(mid) < mountain.get(mid + 1):
            lo = mid + 1
        else:
            hi = mid
    peak = lo
    for lo, hi, sign in [(0, peak, 1), (peak + 1, n - 1, -1)]:
        while lo <= hi:
            mid = (lo + hi) // 2
            value = mountain.get(mid)
            if value == target:
                return mid
            if sign * value < sign * target:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


def test(label, target, mountain, want):
    ok = find_in_mountain_array(target, mountain) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    class Mountain:

        def length(self):
            return 4

        def get(self, i):
            return [1, 3, 5, 3][i]
    test("found", 3, Mountain(), 1)
    test("missing", 2, Mountain(), -1)


main()


# follow-up:
# 1. expensive calls -> cache values by index
# 2. related problem -> binary-search/must/find-peak-element.py
