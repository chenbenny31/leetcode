# problem:
# LC 769 Max Chunks to Make Sorted
# Maximize chunks that sort independently into a sorted array

# clarify:
# input -> permutation of 0 through n minus one

# design:
# cut where the running max == i


# nums is a permutation of 0..n-1
# T: O(n), S: O(1)
def max_chunks_to_sorted(nums):
    chunks = 0
    far = 0
    for i in range(len(nums)):
        far = max(far, nums[i])
        if far == i:
            chunks += 1
    return chunks


def test(label, nums, want):
    ok = max_chunks_to_sorted(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("split", [1, 0, 2], 2)
    test("reversed", [2, 1, 0], 1)


main()


# follow-up:
# 1. duplicates -> compare prefix maxima with suffix minima
# 2. related problem -> intervals-greedy/must/partition-labels.py
