# problem:
# LC 340 Longest Substring with At Most K Distinct Characters
# Find the longest window with at most k distinct characters

# clarify:
# length -> number of characters

# design:
# count dict, shrink while len(count) > k


# T: O(n), S: O(k)
def longest_k_distinct(s, k):
    # count[c] = times c is inside the window
    count = {}
    left = 0
    best = 0
    for right in range(len(s)):
        count[s[right]] = count.get(s[right], 0) + 1
        while len(count) > k:
            count[s[left]] -= 1
            if count[s[left]] == 0:
                del count[s[left]]
            left += 1
        best = max(best, right - left + 1)
    return best


def test(label, s, k, want):
    ok = longest_k_distinct(s, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("repeat", 'abac', 2, 3)
    test("distinct", 'abc', 1, 1)


main()


# follow-up:
# 1. return window -> save best left index
# 2. related problem -> sliding-window/must/longest-substring-no-repeat.py
