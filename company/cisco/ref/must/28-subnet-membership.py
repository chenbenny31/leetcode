# 28 · Subnet Membership (Cisco round 2, Avani, C8000V platform group, 2026-12-15)
# First-hand. Define a representation for an IPv4 address and a CIDR subnet, then
# belongs(ip, subnet) -> True if ip is in subnet. ip "192.0.2.42", subnet
# "192.0.2.0/24": /p means the first p bits are the network part.
# Follow-up (discussed, not coded in the round): given an ip and a list of subnets,
# return the matching subnet with the longest prefix, or None if none matches.
#
# clarify:
# input -> dotted str ip, CIDR str subnet; assume valid (4 parts 0..255, p in 0..32)
# subnet with host bits set ("192.0.2.42/30") -> host bits ignored: .40 to .43
# /0 -> matches every ip; /32 -> exactly one ip
# core idea: same network iff the top p bits match, so shift the host bits away.


# T: O(1), S: O(1)
def ip_to_int(ip):
    value = 0
    for part in ip.split("."):
        value = value * 256 + int(part)
    return value


# T: O(1), S: O(1)
def belongs(ip, subnet):
    net_text, length_text = subnet.split("/")
    shift = 32 - int(length_text)
    return ip_to_int(ip) >> shift == ip_to_int(net_text) >> shift


def test(label, ip, subnet, want):
    print(label, "PASS" if belongs(ip, subnet) == want else "FAIL")


def main():
    test("in-24", "192.0.2.42", "192.0.2.0/24", True)
    test("out-24", "192.0.3.1", "192.0.2.0/24", False)
    test("edge-25", "192.0.2.128", "192.0.2.0/25", False)
    test("host-bits-set", "192.0.2.41", "192.0.2.42/30", True)
    test("slash-0", "8.8.8.8", "0.0.0.0/0", True)
    test("slash-32", "192.0.2.43", "192.0.2.42/32", False)


main()


# ==================== follow-up 1 ====================
# Longest prefix match. A binary search over sorted ranges fails: ranges nest, so
# the last start <= ip may not contain ip (10.0.0.0/8, 10.1.0.0/16, ip 10.2.0.0).


# Bucket by prefix len, try the longest first. Build O(n), query O(33), S: O(n)
def longest_prefix_match(ip, subnets):
    # by_len[p][network bits] = the first subnet str with prefix len p and those bits
    by_len = {}
    for subnet in subnets:
        net_text, length_text = subnet.split("/")
        length = int(length_text)
        if length not in by_len:
            by_len[length] = {}
        key = ip_to_int(net_text) >> (32 - length)
        if key not in by_len[length]:
            by_len[length][key] = subnet

    value = ip_to_int(ip)
    for length in range(32, -1, -1):
        if length in by_len:
            key = value >> (32 - length)
            if key in by_len[length]:
                return by_len[length][key]
    return None


# follow-up:
# 1. longest prefix match -> dict per prefix len, try 32 down to 0 (code above)
# 2. many lookups -> binary trie on the bits, remember the last prefix node passed
# 3. range form -> base = net // size * size, last = base + size - 1 (not + size)
# 4. validate input -> exactly 4 parts, each 0..255, p in 0..32; reject otherwise
# 5. IPv6 -> 128 bits, same shift; parse hex groups and expand "::"
