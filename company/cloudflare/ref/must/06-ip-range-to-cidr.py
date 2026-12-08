# 06 · Fewest CIDR Blocks for an IP Range (Cloudflare question bank, Medium) — LC 751
# given a start IPv4 address and a count n, return the shortest list of CIDR blocks
# that covers exactly the n addresses start, start + 1, ..., start + n - 1
#
# clarify:
# exactly -> no address outside the range may be covered
# input as (first ip, last ip) -> n = last - first + 1
# n >= 1, and the range does not run past 255.255.255.255
# a block "a.b.c.d/p" covers 2^(32 - p) addresses and must start on a multiple of that


def ip_to_int(ip):
    value = 0
    for part in ip.split("."):
        value = value * 256 + int(part)
    return value


def int_to_ip(value):
    parts = []
    # the last octet comes out first
    for _ in range(4):
        parts.append(str(value % 256))
        value //= 256
    parts.reverse()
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
# is an ip inside a block -> same block start: ip // size == base // size

# "10.0.0.0/24" holds "10.0.0.7"; a /p block holds 2^(32 - p) addresses
def in_block(ip, block):
    base, prefix = block.split("/")
    size = 2 ** (32 - int(prefix))
    return ip_to_int(ip) // size == ip_to_int(base) // size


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
