# problem:
# LC 2116 Check if a Parentheses String Can Be Valid
# Can flipping unlocked brackets produce balanced parentheses

# clarify:
# locked mask -> 1 means fixed

# design:
# left pass and right pass, unlocked is a wildcard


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


def test(label, s, locked, want):
    ok = can_be_valid(s, locked) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("unlocked", ')(', '00', True)
    test("locked", ')(', '11', False)
    test("odd", "(", "0", False)
    test("unmatched", "((", "11", False)


main()


# follow-up:
# 1. construct answer -> assign earliest flexible positions to opens
# 2. related problem -> intervals-greedy/must/valid-parenthesis-string.py
