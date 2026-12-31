# problem:
# LC 1963 Minimum Number of Swaps to Make the String Balanced
# Balance square brackets with the fewest arbitrary swaps

# clarify:
# counts -> equal numbers of opening and closing brackets

# design:
# cnt unmatched ']'; (u + 1) // 2


# as many '[' as ']'
# T: O(n), S: O(1)
def min_swaps(s):
    opens = 0
    unmatched = 0
    for ch in s:
        if ch == "[":
            opens += 1
        elif opens > 0:
            opens -= 1
        else:
            unmatched += 1
    # one swap fixes two of them
    return (unmatched + 1) // 2


def test(label, s, want):
    ok = min_swaps(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("swap", '][', 1)
    test("balanced", '[]', 0)


main()


# follow-up:
# 1. adjacent swaps -> sum distances to next available opening
# 2. related problem -> intervals-greedy/must/valid-parenthesis-string.py
