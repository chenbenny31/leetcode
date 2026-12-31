# problem:
# LC 161 One Edit Distance
# Can exactly one insertion, deletion or substitution transform s into t

# clarify:
# equal strings -> false

# design:
# skip to the first mismatch, compare the rest


# T: O(n), S: O(n)
def is_one_edit_distance(s, t):
    if len(s) > len(t):
        s, t = t, s
    if len(t) - len(s) > 1:
        return False
    for i in range(len(s)):
        if s[i] != t[i]:
            # same len: replace; else skip one char of the longer
            if len(s) == len(t):
                return s[i + 1:] == t[i + 1:]
            return s[i:] == t[i + 1:]
    # no mismatch: one edit only if t has one more char
    return len(t) == len(s) + 1


def test(label, s, t, want):
    ok = is_one_edit_distance(s, t) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("insert", 'at', 'cat', True)
    test("equal", 'a', 'a', False)
    test("delete", "ab", "a", True)
    test("too-short", "ab", "", False)
    test("replace", "ab", "ax", True)


main()


# follow-up:
# 1. at most k edits -> use banded edit-distance DP
# 2. related problem -> dp/must/edit-distance.py
