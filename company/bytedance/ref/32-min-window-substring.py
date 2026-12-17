# 32 · Minimum Window Substring (LC 76, Hard) — Sliding window
# Adapted from select/py/extend/03-sliding-window/02-min-window-substring.py
# return the shortest substring of s holding every char of t with multiplicity, or ""
#
# clarify:
# chars -> ASCII, case-sensitive: 128 slots
# dups in t -> the window needs that many copies
# several shortest windows -> the leftmost
# t empty -> return the empty string


# T: O(|s| + |t|), S: O(1) for ASCII
# core idea: expand to cover t, then shrink while the window stays valid.
def min_window(s, t):
    if not t or len(t) > len(s):
        return ""

    # need[c] = copies of c the window still lacks (negative = extra copies)
    need = [0] * 128
    for c in t:
        need[ord(c)] += 1

    # Count missing copies, including repeated letters.
    missing = len(t)
    best_start = 0
    best_len = len(s) + 1
    left = 0
    for right in range(len(s)):
        # 1. Expand until the window contains every required copy.
        incoming = ord(s[right])
        if need[incoming] > 0:
            missing -= 1
        need[incoming] -= 1

        # 2. Shrink while valid. A strict improvement keeps the leftmost tie.
        while missing == 0:
            length = right - left + 1
            if length < best_len:
                best_len = length
                best_start = left

            outgoing = ord(s[left])
            need[outgoing] += 1
            if need[outgoing] > 0:
                missing += 1
            left += 1

    if best_len > len(s):
        return ""
    return s[best_start:best_start + best_len]


# ==================== tests ====================


def test(label, s, t, want):
    ok = min_window(s, t) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty-target", "abc", "", "")
    test("multiplicity", "abba", "aa", "abba")
    test("shorter-later", "xaybxab", "ab", "ab")
    test("leftmost", "abxba", "ab", "ab")
    test("case-sensitive", "a", "A", "")
    test("whole", "cab", "abc", "cab")
    test("missing", "abc", "d", "")


main()
