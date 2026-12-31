# problem:
# LC 852 Peak Index in a Mountain Array
# Find the peak index in a strict mountain array

# clarify:
# peak -> unique interior position

# design:
# binary search the first falling slope


# T: O(log(n)), S: O(1)
def peak_index(arr):
    lo = 0
    hi = len(arr) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] < arr[mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return lo


def test(label, arr, want):
    ok = peak_index(arr) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", [1, 4, 2], 1)
    test("later", [1, 2, 4, 3], 2)


main()


# follow-up:
# 1. plateau -> define which equal peak to return
# 2. related problem -> binary-search/must/find-peak-element.py
