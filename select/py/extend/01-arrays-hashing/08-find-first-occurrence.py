# LC 28 Find First Occurrence in a String (Easy) — string matching: rolling hash / KMP
# return pos of first occurrence of needle in haystack, or -1
#
# clarify:
# empty needle -> return 0
# needle longer than haystack -> -1
# alphabet -> any chars, hash on ord (C++: cast to unsigned char)
# O(n * m) scan enough? -> if not: rolling hash or KMP

# hash = polynomial in BASE, mod 2^64 (C++: unsigned long long overflow, no mask)
BASE = 131
MASK = (1 << 64) - 1


# solution 1: Rabin-Karp (rolling hash); easy to extend to many windows / lengths
# core idea: hash each len-m window, slide in O(1); verify a hash hit with real compare
# T: O(n + m), S: O(1) expected; O(n * m) worst with collisions
def str_str_rabin_karp(haystack, needle):
    n = len(haystack)
    m = len(needle)
    if m > n:
        return -1
    # top = BASE^(m - 1), weight of the char leaving the window
    top = 1
    for _ in range(1, m):
        top = (top * BASE) & MASK
    want = 0
    window = 0
    for i in range(m):
        want = (want * BASE + ord(needle[i])) & MASK
        window = (window * BASE + ord(haystack[i])) & MASK

    for start in range(n - m + 1):
        if window == want and haystack[start:start + m] == needle:
            return start
        if start + m < n:
            window = (window - ord(haystack[start]) * top) & MASK
            window = (window * BASE + ord(haystack[start + m])) & MASK
    return -1


# fail[i] = len of longest proper prefix of pattern[0..i] that is also its suffix
def build_fail(pattern):
    m = len(pattern)
    fail = [0] * m
    matched = 0
    for i in range(1, m):
        while matched > 0 and pattern[i] != pattern[matched]:
            matched = fail[matched - 1]
        if pattern[i] == pattern[matched]:
            matched += 1
        fail[i] = matched
    return fail


# solution 2: KMP; use it when a guaranteed linear bound is asked
# core idea: on mismatch fall back to longest prefix = suffix of the matched part;
# the haystack ptr never rewinds
# T: O(n + m), S: O(m) - matched only drops as much as it grew
def str_str_kmp(haystack, needle):
    n = len(haystack)
    m = len(needle)
    if m == 0:
        return 0
    fail = build_fail(needle)
    # matched = needle chars matched so far, ending at haystack[i]
    matched = 0
    for i in range(n):
        while matched > 0 and haystack[i] != needle[matched]:
            matched = fail[matched - 1]
        if haystack[i] == needle[matched]:
            matched += 1
        if matched == m:
            return i - m + 1
    return -1


# ==================== follow-up 1 ====================
# repeated substring pattern (LC 459) -> s inside (s + s) without first and last char

# T: O(n), S: O(n)
def repeated_pattern_doubled(s):
    doubled = s + s
    return str_str_kmp(doubled[1:len(doubled) - 1], s) != -1


# ==================== follow-up 2 ====================
# same with the KMP table -> len % (len - fail[len - 1]) == 0, and fail[len - 1] > 0

# T: O(n), S: O(n)
def repeated_pattern_fail(s):
    n = len(s)
    if n == 0:
        return False
    longest = build_fail(s)[n - 1]
    return longest > 0 and n % (n - longest) == 0


# ==================== follow-up 3 ====================
# shortest palindrome (LC 214) -> fail of s + '#' + rev(s); last = palindrome prefix

# prepend the fewest chars that make s a palindrome. T: O(n), S: O(n)
def shortest_palindrome(s):
    joined = s + "#" + s[::-1]
    fail = build_fail(joined)
    keep = fail[len(joined) - 1]
    # the part after the palindromic prefix, mirrored in front
    tail = s[keep:]
    return tail[::-1] + s


# ==================== follow-up 4 ====================
# longest dup substring (LC 1044) -> binary search on len; roll hash, repeats in a dict

# pos of the first len-size window seen before, -1 if none. T: O(n) expected
def find_dup(s, size):
    top = 1
    for _ in range(1, size):
        top = (top * BASE) & MASK
    window = 0
    for i in range(size):
        window = (window * BASE + ord(s[i])) & MASK

    # hash -> starts of the windows with that hash
    seen = {}
    n = len(s)
    for start in range(n - size + 1):
        if window not in seen:
            seen[window] = []
        for prev in seen[window]:
            # a real compare, so a collision cannot give a wrong answer
            if s[prev:prev + size] == s[start:start + size]:
                return start
        seen[window].append(start)
        if start + size < n:
            window = (window - ord(s[start]) * top) & MASK
            window = (window * BASE + ord(s[start + size])) & MASK
    return -1


# T: O(n log n) expected, S: O(n)
def longest_dup_substring(s):
    # a repeated len-k substring implies a repeated len-(k-1) one: search the last
    # feasible len in [1, n)
    lo = 1
    hi = len(s)
    best = ""
    while lo < hi:
        mid = (lo + hi) // 2
        start = find_dup(s, mid)
        if start != -1:
            best = s[start:start + mid]
            lo = mid + 1
        else:
            hi = mid
    return best


# ==================== tests ====================


def test(label, haystack, needle, want):
    ok = (str_str_rabin_karp(haystack, needle) == want
          and str_str_kmp(haystack, needle) == want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("first-of-two", "abab", "ab", 0)
    test("overlap-fallback", "aaab", "aab", 1)
    test("match-at-end", "bananas", "nas", 4)
    test("needle-longer", "ab", "abc", -1)


main()

# follow-up:
# 1. repeated substring pattern (LC 459) -> s inside (s + s) without first and last char
# 2. same with the KMP table -> len % (len - fail[len - 1]) == 0, and fail[len - 1] > 0
# 3. shortest palindrome (LC 214) -> fail of s + '#' + rev(s); last = palindrome prefix
# 4. longest dup substring (LC 1044) -> binary search on len; roll hash, repeats in a dict
# 5. many patterns at once -> trie of patterns, or Aho-Corasick (trie + failure links)
# 6. hash collisions -> verify each hit (as here), or double hashing if verify is too slow
