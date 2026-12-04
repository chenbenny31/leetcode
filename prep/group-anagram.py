"""
group the strs being anagrams of each other, in any order

clarify:
    chars -> lowercase
    empty strs -> group by key=""
    any order -> sorted in test
"""

from collections import defaultdict

# two strs are anagrams iff char-cnting key are equal
# T: O(W + L), S: O(W), W = num of words, L = chars
def group_anagrams(strs):
    groups = defaultdict(list)  # groups[key] holds word with char-cnting key
    base = ord("a")
    for s in strs:
        counts = [0] * 26
        for c in s:
            index = ord(c) - base
            counts[index] += 1
        groups[tuple(counts)].append(s)
    return list(groups.values())

def norm(groups):
    out = [sorted(g) for g in groups]
    out.sort()
    return out

def test(label, strs, want):
    get = norm(group_anagrams(strs))
    ok = (get == want)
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

# arbitrary charset -> sorted chars as key
# anagrams of p inside s -> fixed window of char-counts
