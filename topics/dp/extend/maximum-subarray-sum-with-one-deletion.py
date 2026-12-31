# problem:
# LC 1186 Maximum Subarray Sum With One Deletion
# Maximize contiguous sum after deleting at most one element

# clarify:
# remaining subarray -> nonempty

# design:
# track best sums ending here with zero and one deletions


# T: O(n), S: O(1)
def maximum_sum(arr):
    keep = arr[0]
    drop = -float("inf")
    best = keep
    for i in range(1, len(arr)):
        drop = max(drop + arr[i], keep)
        keep = max(arr[i], keep + arr[i])
        best = max(best, keep, drop)
    return best


def test(label, arr, want):
    ok = maximum_sum(arr) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("delete", [1, -4, 3], 4)
    test("negative", [-5, -2], -2)


main()


# follow-up:
# 1. up to k deletions -> roll k plus one states
# 2. related problem -> dp/must/maximum-subarray.py
