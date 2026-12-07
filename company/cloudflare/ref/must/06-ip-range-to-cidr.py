# 06 · Fewest CIDR Blocks for an IP Range (Cloudflare question bank, Medium) — LC 751
# given a start IPv4 address and a count n, return the shortest list of CIDR blocks
# that covers exactly the n addresses start, start + 1, ..., start + n - 1
#
# clarify:
# exactly -> no address outside the range may be covered
# input as (first ip, last ip) -> n = last - first + 1 (follow-up 1)
# n >= 1, and the range does not run past 255.255.255.255
# a block "a.b.c.d/p" covers 2^(32 - p) addresses and must start on a multiple of that


def ip_to_int(ip):
    value = 0
    for part in ip.split("."):
        value = value * 256 + int(part)
    return value


def int_to_ip(value):
    parts = []
    for shift in (24, 16, 8, 0):
        parts.append(str((value >> shift) & 255))
    return ".".join(parts)


# core idea: greedy; the biggest block at start is its lowest set bit, halved to fit n
# T: O(32) blocks at most, S: O(1) besides the output
def ip_to_cidr(ip, n):
    start = ip_to_int(ip)
    out = []
    while n > 0:
        # lowest set bit of start = largest block size that can begin at start
        size = start & -start
        # address 0 has no set bit: any size up to 2^32 can begin there
        if size == 0:
            size = 1 << 32
        while size > n:
            size //= 2
        # size = 2^k, so the prefix len is 32 - k
        prefix = 32 - (size.bit_length() - 1)
        out.append(int_to_ip(start) + "/" + str(prefix))
        start += size
        n -= size
    return out


# ==================== follow-up 1 ====================
# given first and last ip -> n = ip_to_int(last) - ip_to_int(first) + 1

def range_to_cidr(first, last):
    n = ip_to_int(last) - ip_to_int(first) + 1
    return ip_to_cidr(first, n)


# ==================== follow-up 2 ====================
# is an ip inside a block -> (ip >> (32 - p)) == (base >> (32 - p))

# same top p bits = inside the block; prefix 0 shifts by 32 and every ip matches
def in_block(ip, cidr):
    base_ip, prefix_text = cidr.split("/")
    shift = 32 - int(prefix_text)
    return (ip_to_int(ip) >> shift) == (ip_to_int(base_ip) >> shift)


# ==================== follow-up 3 ====================
# longest prefix match for many blocks -> binary trie on the address bits

class TrieNode:
    def __init__(self):
        # children[bit] = node for the next address bit 0 / 1
        self.children = [None, None]
        # value of the block that ends here, None if no block ends here
        self.value = None


# a binary trie on the address bits, one level per bit
# T: O(32) per insert / lookup, S: O(32 * blocks)
class PrefixTable:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, cidr, value):
        base_ip, prefix_text = cidr.split("/")
        addr = ip_to_int(base_ip)
        node = self.root
        for i in range(int(prefix_text)):
            bit = (addr >> (31 - i)) & 1
            if node.children[bit] is None:
                node.children[bit] = TrieNode()
            node = node.children[bit]
        node.value = value

    # value of the longest block containing ip, None if no block does
    def lookup(self, ip):
        addr = ip_to_int(ip)
        node = self.root
        best = node.value
        for i in range(32):
            node = node.children[(addr >> (31 - i)) & 1]
            if node is None:
                break
            if node.value is not None:
                best = node.value
        return best


# ==================== follow-up 4 ====================
# merge a list of blocks into the fewest -> to (start, end) ranges, merge, re-split

# blocks -> [first, last] int ranges -> merge overlapping or touching -> re-split
def merge_cidrs(cidrs):
    ranges = []
    for cidr in cidrs:
        base_ip, prefix_text = cidr.split("/")
        start = ip_to_int(base_ip)
        ranges.append([start, start + (1 << (32 - int(prefix_text))) - 1])
    ranges.sort()

    merged = []
    for start, end in ranges:
        # end + 1 == start touches: 10.0.0.0/32 and 10.0.0.1/32 become one /31
        if merged and start <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])

    out = []
    for start, end in merged:
        out.extend(ip_to_cidr(int_to_ip(start), end - start + 1))
    return out


# ==================== follow-up 5 ====================
# IPv6 -> the same with 128 bits; parse the hex groups and "::"

def ipv6_to_int(ip):
    left = []
    right = []
    if "::" in ip:
        left_text, right_text = ip.split("::")
        if left_text:
            left = left_text.split(":")
        if right_text:
            right = right_text.split(":")
    else:
        left = ip.split(":")
    # "::" stands for as many zero groups as are missing out of 8
    groups = left + ["0"] * (8 - len(left) - len(right)) + right
    value = 0
    for group in groups:
        value = value * 65536 + int(group, 16)
    return value


# full form, no "::" shortening: 2001:db8:0:0:0:0:0:1
def int_to_ipv6(value):
    groups = []
    for shift in range(112, -1, -16):
        groups.append(format((value >> shift) & 0xFFFF, "x"))
    return ":".join(groups)


# the same greedy with 128 bits
def ipv6_to_cidr(ip, n):
    start = ipv6_to_int(ip)
    out = []
    while n > 0:
        size = start & -start
        if size == 0:
            size = 1 << 128
        while size > n:
            size //= 2
        prefix = 128 - (size.bit_length() - 1)
        out.append(int_to_ipv6(start) + "/" + str(prefix))
        start += size
        n -= size
    return out


# ==================== tests ====================


def test(label, ip, n, want):
    print(label, "PASS" if ip_to_cidr(ip, n) == want else "FAIL")


def main():
    test("single", "10.0.0.0", 1, ["10.0.0.0/32"])
    test("aligned-block", "10.0.0.0", 256, ["10.0.0.0/24"])
    test("aligned-start-odd-count", "10.0.0.0", 3, ["10.0.0.0/31", "10.0.0.2/32"])
    test("odd-start", "10.0.0.1", 3, ["10.0.0.1/32", "10.0.0.2/31"])
    test("crosses-octet", "10.0.0.255", 2, ["10.0.0.255/32", "10.0.1.0/32"])
    test("address-zero", "0.0.0.0", 2, ["0.0.0.0/31"])
    test("lc-example", "255.0.0.7", 10,
         ["255.0.0.7/32", "255.0.0.8/29", "255.0.0.16/32"])


main()

# follow-up:
# 1. given first and last ip -> n = ip_to_int(last) - ip_to_int(first) + 1
# 2. is an ip inside a block -> (ip >> (32 - p)) == (base >> (32 - p))
# 3. longest prefix match for many blocks -> binary trie on the address bits
# 4. merge a list of blocks into the fewest -> to (start, end) ranges, merge, re-split
# 5. IPv6 -> the same with 128 bits; parse the hex groups and "::"
