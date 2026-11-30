# LC 49 Group Anagrams (Medium) — dict keyed by the sorted letters
# group the strs that are anagrams of each other; groups and strs in any order
#
# clarify:
# chars -> lowercase letters
# empty strs -> they group together (key "")
# output order -> any, so the test sorts both sides


# core idea: two strs are anagrams iff their sorted letters are equal; use that as key
# T: O(n * L log L), S: O(n * L)
def group_anagrams(strs):
    # groups[sorted letters] = the strs with those letters
    groups = {}
    for s in strs:
        key = "".join(sorted(s))
        if key not in groups:
            groups[key] = []
        groups[key].append(s)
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
# 1. faster key -> tuple of 26 letter counts, O(L) instead of O(L log L)
# 2. one pair only (LC 242) -> Counter(a) == Counter(b)
# 3. anagrams of p inside s (LC 438) -> fixed window of letter counts
