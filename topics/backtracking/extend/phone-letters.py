# problem:
# LC 17 Letter Combinations of a Phone Number (Medium)
# all letter combinations that the digits 2-9 can spell on a phone keypad

# clarify:
# empty digits -> [], not {""}
# 0 or 1 in digits -> no letters on those keys, result {}
# output order -> lexicographic

# design:
# backtracking
# one recursion level per digit, try each of its letters


# T: O(4^n * n), S: O(n) beyond the output
def letter_combinations(digits):
    letters = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
    res = []
    path = []

    def dfs(i):
        if i == len(digits):
            res.append("".join(path))
            return
        for ch in letters[int(digits[i])]:
            path.append(ch)
            dfs(i + 1)
            path.pop()
    if digits:
        dfs(0)
    return res


def test(label, digits, want):
    got = letter_combinations(digits)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-digits", '23', ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf'])
    test("four-letter-key", '7', ['p', 'q', 'r', 's'])
    test("empty", '', [])


main()


# follow-up:
# 1. dictionary words only -> prune by trie prefix
# 2. count only -> multiply the choices for each digit
