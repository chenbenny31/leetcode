# problem:
# LC 727 Minimum Window Subsequence
# Find the shortest substring of s containing t as a subsequence

# clarify:
# tie -> leftmost window

# design:
# match t forward, then backward from there for the start


# shortest substring of s with t as a subsequence, "" if none
# T: O(mn), S: O(n)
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


def test(label, s, t, want):
    ok = min_window_subsequence(s, t) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("window", 'abcdebdde', 'bde', 'bcde')
    test("missing", 'a', 'z', '')


main()


# follow-up:
# 1. unordered characters -> sliding window of deficits
# 2. related problem -> sliding-window/must/min-window-substring.py
