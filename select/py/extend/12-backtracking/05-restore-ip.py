# LC 93 Restore IP Addresses (Medium) — backtracking over 4 parts of 1-3 digits
# s holds only digits; return every valid IPv4 address made by inserting three dots.
# Each part is 0..255 with no leading zero ("0" itself is fine).
#
# clarify:
# all digits used -> yes, in order
# leading zero -> not allowed, "0" alone ok
# s too short or too long -> []
# output order -> any


# core idea: place one part of 1-3 digits at a time, stop at 4 parts
# T: O(3^4 * n), S: O(n) — at most 3^4 branches, each copying an O(n) str
def restore_ip_addresses(s):
    n = len(s)
    result = []
    # parts of the address built from s[0, start)
    parts = []

    def dfs(start):
        if len(parts) == 4:
            if start == n:
                result.append(".".join(parts))
            return
        # numeric value of the part s[start, start + length)
        value = 0
        for length in range(1, 4):
            if start + length > n:
                break
            value = value * 10 + int(s[start + length - 1])
            if value > 255:
                return
            # "0x" / "0xx": leading zero
            if length > 1 and s[start] == "0":
                return
            parts.append(s[start:start + length])
            dfs(start + length)
            parts.pop()

    dfs(0)
    return result


# ==================== follow-up 2 ====================
# validate one address (LC 468) -> split on '.' or ':', check every part


def is_ipv4(address):
    parts = address.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if len(part) < 1 or len(part) > 3:
            return False
        for ch in part:
            if ch < "0" or ch > "9":
                return False
        if len(part) > 1 and part[0] == "0":
            return False
        if int(part) > 255:
            return False
    return True


# 8 parts of 1-4 hex digits, leading zeros ok
def is_ipv6(address):
    parts = address.split(":")
    if len(parts) != 8:
        return False
    for part in parts:
        if len(part) < 1 or len(part) > 4:
            return False
        for ch in part:
            if ch not in "0123456789abcdefABCDEF":
                return False
    return True


# T: O(n), S: O(n)
def valid_ip_address(address):
    if is_ipv4(address):
        return "IPv4"
    if is_ipv6(address):
        return "IPv6"
    return "Neither"


# ==================== tests ====================


def test(label, s, want):
    ok = restore_ip_addresses(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("ones", "1111", ["1.1.1.1"])
    test("leading-zero", "010010", ["0.10.0.10", "0.100.1.0"])
    test("over-255", "256256256256", [])
    test("too-short", "123", [])


main()

# follow-up:
# 1. prune early -> return if digits left < 4 - len(parts) or > 3 * (4 - len(parts))
# 2. validate one address (LC 468) -> split on '.' or ':', check every part
