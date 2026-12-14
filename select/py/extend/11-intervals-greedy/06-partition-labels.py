# LC 763 Partition Labels (Medium) — last occurrence + greedy cut
# split lowercase s into as many parts as possible so each letter appears in at most one
# part; return the part sizes in order
#
# clarify:
# chars -> lowercase a-z only
# parts -> contiguous, cover all of s
# empty s -> []
# return -> sizes, not the parts


# core idea: a part can close only once every letter in it had its last occurrence
# T: O(n), S: O(26) besides the output
def partition_labels(s):
    n = len(s)
    # last[letter] = last pos of that letter in s
    last = [0] * 26
    for i in range(n):
        last[ord(s[i]) - ord("a")] = i
    sizes = []
    # first pos of the cur part
    start = 0
    # farthest last occurrence among letters in the cur part
    end = 0
    for i in range(n):
        end = max(end, last[ord(s[i]) - ord("a")])
        if i == end:
            sizes.append(end - start + 1)
            start = i + 1
    return sizes


# ==================== follow-up 3 ====================
# max chunks to make a permutation sorted (LC 769) -> cut where the running max == i


# nums is a permutation of 0..n-1. T: O(n), S: O(1)
def max_chunks_to_sorted(nums):
    chunks = 0
    far = 0
    for i in range(len(nums)):
        far = max(far, nums[i])
        if far == i:
            chunks += 1
    return chunks


# ==================== tests ====================


def test(label, s, want):
    ok = partition_labels(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-parts", "ababcc", [4, 2])
    test("all-distinct", "abcd", [1, 1, 1, 1])
    test("one-part", "abca", [4])
    test("empty", "", [])


main()

# follow-up:
# 1. return the parts -> append s[start : end + 1]
# 2. same idea as merging the [first, last] intervals of each letter (LC 56)
# 3. max chunks to make a permutation sorted (LC 769) -> cut where the running max == i
