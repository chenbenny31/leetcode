# LC 76 Minimum Window Substring (Hard) — variable window, need counts + missing counter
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


# ==================== follow-up 2 ====================
# t as subsequence (LC 727) -> match t forward, then backward from there for the start

# shortest substring of s with t as a subsequence, "" if none. T: O(|s| * |t|), S: O(1)
def min_window_subsequence(s, t):
    n = len(s)
    m = len(t)
    best_start = 0
    best_len = -1
    pos = 0
    # next char of t to match
    j = 0
    while pos < n:
        if s[pos] == t[j]:
            j += 1
        if j == m:
            # pos ends a match: walk back for the latest start
            start = pos
            j = m - 1
            while j >= 0:
                if s[start] == t[j]:
                    j -= 1
                start -= 1
            start += 1
            if best_len == -1 or pos - start + 1 < best_len:
                best_len = pos - start + 1
                best_start = start
            # restart just after that start
            pos = start
            j = 0
        pos += 1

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
    test("whole", "cab", "abc", "cab")
    test("missing", "abc", "d", "")


main()

# follow-up:
# 1. why O(n) -> right and left each move at most |s| times
# 2. t as subsequence (LC 727) -> match t forward, then backward from there for the start
# 3. window must be a permutation of t -> fixed size |t|; 05-permutation-in-string
# 4. any charset -> need becomes a dict
