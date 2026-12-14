# LC 678 Valid Parenthesis String (Medium) — greedy range of open counts
# s has '(', ')' and '*'; each '*' may be '(', ')' or empty. Can s be a valid
# parenthesis str?
#
# clarify:
# '*' -> each one chosen on its own
# empty s -> valid
# chars -> only the three
# only yes / no -> no need to build the str


# core idea: track the range [min_open, max_open] of possible open counts; valid iff the
# range holds 0 at the end
# T: O(n), S: O(1)
def check_valid_string(s):
    # fewest opens possible (each '*' as ')' while that keeps opens >= 0)
    min_open = 0
    # most opens possible (each '*' as '(')
    max_open = 0
    for ch in s:
        if ch == "(":
            min_open += 1
            max_open += 1
        elif ch == ")":
            min_open -= 1
            max_open -= 1
        else:
            min_open -= 1
            max_open += 1
        # too many ')' even with every '*' as '('
        if max_open < 0:
            return False
        # a negative open count is never a real choice; clamp
        min_open = max(min_open, 0)
    return min_open == 0


# ==================== follow-up 2 ====================
# pos stacks -> ')' pops '(' first, else '*'; each leftover '(' needs a later '*'


# T: O(n), S: O(n)
def check_valid_stacks(s):
    opens = []
    stars = []
    for i in range(len(s)):
        if s[i] == "(":
            opens.append(i)
        elif s[i] == "*":
            stars.append(i)
        elif opens:
            opens.pop()
        elif stars:
            stars.pop()
        else:
            return False
    while opens:
        if not stars or stars[-1] < opens[-1]:
            return False
        opens.pop()
        stars.pop()
    return True


# ==================== follow-up 3 ====================
# some chars locked (LC 2116) -> left pass and right pass, unlocked is a wildcard


# T: O(n), S: O(1)
def can_be_valid(s, locked):
    n = len(s)
    if n % 2 != 0:
        return False
    # left to right: unlocked or '(' can be an open, never below 0
    balance = 0
    for i in range(n):
        if locked[i] == "0" or s[i] == "(":
            balance += 1
        else:
            balance -= 1
        if balance < 0:
            return False
    # right to left: unlocked or ')' can be a close
    balance = 0
    for i in range(n - 1, -1, -1):
        if locked[i] == "0" or s[i] == ")":
            balance += 1
        else:
            balance -= 1
        if balance < 0:
            return False
    return True


# ==================== follow-up 4 ====================
# min swaps to balance '[' / ']' (LC 1963) -> cnt unmatched ']'; (u + 1) // 2


# as many '[' as ']'. T: O(n), S: O(1)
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


# ==================== tests ====================


def test(label, s, want):
    ok = check_valid_string(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("star-close", "((*)", True)
    test("star-empty", "(*)", True)
    test("close-first", "*)(", False)
    test("unclosed", "((*", False)


main()

# follow-up:
# 1. why clamp min_open at 0 -> below 0 a '*' closed nothing; treat it as empty
# 2. pos stacks -> ')' pops '(' first, else '*'; each leftover '(' needs a later '*'
# 3. some chars locked (LC 2116) -> left pass and right pass, unlocked is a wildcard
# 4. min swaps to balance '[' / ']' (LC 1963) -> cnt unmatched ']'; (u + 1) // 2
