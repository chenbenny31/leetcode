# LC 49 Group Anagrams (Medium) — dict keyed by letter counts
# group the strs that are anagrams of each other; groups and strs in any order
#
# clarify:
# chars -> lowercase a-z
# empty strs -> they share the all-zero key
# output order -> any, so the test sorts both sides

from collections import defaultdict


# core idea: anagrams have the same 26 letter counts, so they share one tuple key
# T: O(W + L), S: O(W) — W = num of words, L = total num of chars
def group_anagrams(strs):
    # groups[key] holds every word with this letter-count tuple.
    groups = defaultdict(list)
    first_letter = ord("a")
    for word in strs:
        counts = [0] * 26
        for char in word:
            index = ord(char) - first_letter
            counts[index] += 1
        groups[tuple(counts)].append(word)
    return list(groups.values())


# same groups in a fixed order, to compare
def normalize(groups):
    out = [sorted(g) for g in groups]
    out.sort()
    return out


def test(label, strs, want):
    ok = normalize(group_anagrams(strs)) == normalize(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty-list", [], [])
    test("one", ["a"], [["a"]])
    test("same-letters", ["ab", "ba"], [["ab", "ba"]])
    test("different", ["a", "b"], [["a"], ["b"]])
    test("counts-matter", ["aab", "abb"], [["aab"], ["abb"]])
    test("duplicates", ["a", "a"], [["a", "a"]])
    test("empty-strs", ["", ""], [["", ""]])


main()

# follow-up:
# 1. arbitrary charset -> use the sorted chars as the key
# 2. one pair only (LC 242) -> Counter(a) == Counter(b)
# 3. anagrams of p inside s (LC 438) -> fixed window of letter counts
