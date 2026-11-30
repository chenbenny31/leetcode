# 03 · Shortest Uncommon Substring (Moveworks phone screen, Medium) — LC 3076
# (1) LC 3076: for each str, return its shortest substring that occurs in no other
#     str; "" if it has none
# (2) 2026 phone screen: wrap that substring in <u></u> inside the original str;
#     compare case-insensitively; a tie goes to the earliest start
#
# clarify:
# several shortest ones -> (1) lexicographically smallest, (2) earliest start
# (2) no unique substring -> return the str unchanged (assumption)
# two equal strs -> each substring occurs in the other, so both get ""
# sizes -> n <= 100 strs, len <= 20, so trying every substring is fine


# ==================== (1) ====================
# shortest substring of each str found in no other str; tie -> smallest; none -> ""

# does sub occur in any str other than arr[skip]
# T: O(n * L^2), S: O(1)
def in_others(arr, skip, sub):
    for idx in range(len(arr)):
        if idx != skip and sub in arr[idx]:
            return True
    return False


# core idea: try substrings shortest first; the first len with a unique one decides
# T: O(n * L^2 * n * L^2) — about 1e8 char compares at the limits, fine
# S: O(L)
def shortest_substrings(arr):
    out = []
    for idx in range(len(arr)):
        s = arr[idx]
        best = ""
        for size in range(1, len(s) + 1):
            for start in range(len(s) - size + 1):
                sub = s[start:start + size]
                if in_others(arr, idx, sub):
                    continue
                if best == "" or sub < best:
                    best = sub
            # found one at this len, so no longer len can win
            if best != "":
                break
        out.append(best)
    return out


# ==================== (2) ====================
# wrap that substring in <u></u>, case-insensitive; tie -> earliest start

# one str of (2): the first unique substring (shortest, then leftmost) gets the tags
# T: O(L^2 * n * L^2), S: O(L)
def underline_one(lower, idx, original):
    n = len(original)
    for size in range(1, n + 1):
        for start in range(n - size + 1):
            end = start + size
            if in_others(lower, idx, lower[idx][start:end]):
                continue
            # cut the original, so its case is kept
            before = original[:start]
            middle = original[start:end]
            after = original[end:]
            return before + "<u>" + middle + "</u>" + after
    return original


# search on lowercase copies, tag the original str
# T: same as (1), S: O(n * L)
def underline_unique(arr):
    # lower[idx] = arr[idx] in lowercase, used only for the search
    lower = [s.lower() for s in arr]
    out = []
    for idx in range(len(arr)):
        out.append(underline_one(lower, idx, arr[idx]))
    return out


# ==================== tests ====================

def test(label, arr, want):
    ok = shortest_substrings(arr) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("dup", ["a", "a"], ["", ""])
    test("single-str", ["ab"], ["a"])
    test("one-has-none", ["ab", "b"], ["a", ""])
    test("tie-smallest", ["ba", "c"], ["a", "c"])
    test("shorter-beats-smaller", ["ab", "a"], ["b", ""])
    test("needs-len-2", ["ab", "ba"], ["ab", "ba"])
    test("inside-another", ["ab", "abc"], ["", "c"])


main()

# follow-up:
# 1. faster -> dict substring -> num of strs containing it; unique = count 1
# 2. longer strs -> rolling hash of substrings, or a generalized suffix automaton
# 3. only one query str -> build the count dict once, reuse it
