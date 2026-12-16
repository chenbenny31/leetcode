# 01 · Longest Prefix Match (networking practice for Cisco round 2; not a reported
# question). routes = [(cidr, interface)], e.g. ("10.1.0.0/16", "eth1"). For a
# destination IP return the interface of the longest matching prefix, or "drop" if no
# route matches. Assume well-formed dotted-quad input and unique prefixes.
#
# clarify:
# default route "0.0.0.0/0" -> matches every address (mask 0)
# host route "/32" -> matches one address
# core idea: IP -> 32-bit int; a /len route matches when the top len bits are equal,
# i.e. ip >> (32 - len) == prefix >> (32 - len); keep the longest match.


def parse_ip(text):
    value = 0
    for part in text.split("."):
        value = value * 256 + int(part)
    return value


# Scan every route. T: O(routes) per lookup, S: O(1).
def lookup(routes, dst):
    ip = parse_ip(dst)
    best = -1
    iface = "drop"
    for cidr, out in routes:
        prefix_text, len_text = cidr.split("/")
        length = int(len_text)
        # drop the low (32 - length) bits of both; /0 drops all bits, so it always matches
        shift = 32 - length
        if ip >> shift == parse_ip(prefix_text) >> shift and length > best:
            best = length
            iface = out
    return iface


def test(label, routes, dst, want):
    print(label, "PASS" if lookup(routes, dst) == want else "FAIL")


def main():
    routes = [("10.0.0.0/8", "eth0"), ("10.1.0.0/16", "eth1"), ("0.0.0.0/0", "wan")]
    test("longest-wins", routes, "10.1.2.3", "eth1")
    test("shorter-match", routes, "10.2.0.1", "eth0")
    test("default-route", routes, "8.8.8.8", "wan")
    test("no-route-drop", routes[:2], "8.8.8.8", "drop")


main()

# follow-up:
# 1. many routes -> binary trie on the address bits: O(32) per lookup, not O(routes)
# 2. line-rate forwarding -> multibit trie in software, TCAM in hardware
# 3. in C -> a shift by 32 is undefined, so /0 needs its own case
