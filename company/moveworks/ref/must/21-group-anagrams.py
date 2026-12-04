# 21 · Group Anagrams (ServiceNow, experienced hires, Medium) — LC 49
# group strs that are anagrams of each other; any order of groups and of words
#
# clarify:
# charset -> lowercase a-z
# empty strs -> one group together
# dup words -> each copy stays
# output order -> any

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


# groups and the words inside them in sorted order, so any output order compares equal
def normalize(groups):
    result = [sorted(group) for group in groups]
    result.sort()
    return result


def test(label, strs, want):
    ok = normalize(group_anagrams(strs)) == normalize(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("basic", ["ab", "c", "ba"], [["ab", "ba"], ["c"]])
    test("same-letters-diff-cnt", ["aab", "ab"], [["aab"], ["ab"]])
    test("dup", ["a", "a"], [["a", "a"]])
    test("empty-word", ["", "b", ""], [["", ""], ["b"]])
    test("empty-list", [], [])

main()

# follow-up:
# 1. arbitrary charset -> use the sorted chars as the key
# 2. group shifted strs (LC 249) -> key = (ord(w[i]) - ord(w[i - 1])) % 26 per pair
# 3. all anagram starts of p in s (LC 438) -> slide a window of len(p), compare 26 cnts
