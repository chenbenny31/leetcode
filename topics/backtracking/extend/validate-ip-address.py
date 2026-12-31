# problem:
# LC 468 Validate IP Address
# Classify an address as IPv4, IPv6 or Neither

# clarify:
# IPv6 -> eight full groups, no compression

# design:
# split on '.' or ':', check every part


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


def test(label, address, want):
    ok = valid_ip_address(address) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("ipv4", '1.2.3.4', 'IPv4')
    test("leading-zero", '01.2.3.4', 'Neither')
    test("ipv6", "1:2:3:4:5:6:7:8", "IPv6")
    test("compressed", "1::2", "Neither")
    test("invalid-hex", "ffff:0:0:0:0:0:0:g", "Neither")
    test("overflow", "256.1.2.3", "Neither")
    test("empty-part", "1..2.3", "Neither")
    test("short", "1.2.3", "Neither")
    test("non-digit", "1.2.x.4", "Neither")
    test("hostname", "localhost", "Neither")
    test("long-group", "00000:1:2:3:4:5:6:7", "Neither")


main()


# follow-up:
# 1. compressed IPv6 -> allow one double colon and fill groups
# 2. related problem -> backtracking/must/restore-ip.py
