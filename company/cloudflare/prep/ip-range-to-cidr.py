"""
clarify:
    exact -> no addr outside the range
    input: (first-ip, last-ip) -> n = last - first + 1
    n >= 1, range below 255.255.255.255
    block "a.b.c.d/p" covers 2^(32-0) addrs
"""

def ip_to_int(ip):
    value = 0
    for part in ip.split("."):
        value = value * 256 + int(part)
    return value

def int_to_ip(value):
    parts = []
    for _ in range(4):
        parts.append(str(value % 256))
        value //= 256
    parts.reverse()
    return ".".join(parts)

# greedy, biggest block at astrt is lowest set bit, havled to fit n
# T: O(32), S: O(1)
def ip_to_cidr(ip, n):
    start = ip_to_int(ip)
    out = []
    while n > 0:
        size = start & -start  # lowest 1 bit of start
        if size == 0:  # addr 0 has no set bit
            size = 1 << 32
        while size > n: # must be exact fit
            size //= 2
        # size=2^k, k = bit_length() - 1, prefix = 32 - k
        prefix = 32 - (size.bit_length() - 1)
        out.append(int_to_ip(start) + "/" + str(prefix))
        start += size
        n -= size
    return out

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
