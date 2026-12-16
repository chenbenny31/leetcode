# 32 · Minimum Window Substring (LC 76, Hard) — Sliding window
# Adapted from select/py/extend/03-sliding-window/02-min-window-substring.py
# return the shortest substring of s holding every char of t with multiplicity, or ""
#
# clarify:
# chars -> ASCII, case-sensitive: 128 slots
# dups in t -> the window needs that many copies
# several shortest windows -> the leftmost
# t empty -> assume non-empty


# core idea: grow right until the window covers t, then shrink left past surplus chars
# T: O(|s| + |t|), S: O(1) (128 slots)
def min_window(s, t):
    # need[c] = copies of c the window still lacks (negative = extra copies)
    need = [0] * 128
    for c in t:
        need[ord(c)] += 1
    # chars of t the window still lacks; 0 = window covers t
    missing = len(t)
    best_start = 0
    best_len = -1
    left = 0
    for right in range(len(s)):
        c = ord(s[right])
        if need[c] > 0:
            missing -= 1
        need[c] -= 1
        if missing > 0:
            continue

        # drop left chars the window has more of than t needs
        while need[ord(s[left])] < 0:
            need[ord(s[left])] += 1
            left += 1
        window_len = right - left + 1
        if best_len == -1 or window_len < best_len:
            best_len = window_len
            best_start = left

    if best_len == -1:
        return ""
    return s[best_start:best_start + best_len]


# ==================== tests ====================


def test(label, s, t, want):
    ok = min_window(s, t) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("multiplicity", "abba", "aa", "abba")
    test("shorter-later", "xaybxab", "ab", "ab")
    test("leftmost", "abxba", "ab", "ab")
    test("case-sensitive", "a", "A", "")
    test("whole", "cab", "abc", "cab")
    test("missing", "abc", "d", "")


main()

# follow-up:
# 1. Keep multiplicities and return the leftmost shortest answer.
