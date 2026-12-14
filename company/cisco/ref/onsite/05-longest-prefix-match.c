// Routing table lookup. Routes look like "10.1.0.0/16" -> "eth1". For a destination
// IP, return the interface of the longest matching prefix, or "drop" if no route
// matches. Assume well-formed dotted-quad input.
#include <stdio.h>
#include <stdint.h>
#include <string.h>

typedef struct {
    // network address, host byte order
    uint32_t prefix;
    // prefix length, 0..32
    int len;
    const char *iface;
} Route;

// "a.b.c.d" (stops at '/' or the end) -> host-order uint32. T: O(len).
uint32_t parse_ip(const char *s) {
    uint32_t ip = 0;
    uint32_t part = 0;
    for (const char *p = s; ; p++) {
        if (*p >= '0' && *p <= '9') {
            part = part * 10 + (uint32_t)(*p - '0');
        } else {
            ip = (ip << 8) | part;
            part = 0;
            if (*p != '.') { break; }
        }
    }
    return ip;
}

Route make_route(const char *cidr, const char *iface) {
    Route r;
    r.prefix = parse_ip(cidr);
    r.len = 0;
    const char *slash = strchr(cidr, '/');
    for (const char *p = slash + 1; *p != '\0'; p++) {
        r.len = r.len * 10 + (*p - '0');
    }
    r.iface = iface;
    return r;
}

// len 0 needs its own case: shifting a 32-bit value by 32 is undefined in C.
uint32_t mask_of(int len) {
    if (len == 0) { return 0; }
    return 0xFFFFFFFFu << (32 - len);
}

// Scan every route, keep the longest match. T: O(n) per lookup.
const char *lookup(const Route *routes, int n, const char *dst) {
    uint32_t ip = parse_ip(dst);
    int best = -1;
    const char *iface = "drop";
    for (int i = 0; i < n; i++) {
        uint32_t m = mask_of(routes[i].len);
        if ((ip & m) == (routes[i].prefix & m) && routes[i].len > best) {
            best = routes[i].len;
            iface = routes[i].iface;
        }
    }
    return iface;
}

void test(const char *label, const Route *routes, int n, const char *dst,
          const char *want) {
    int ok = strcmp(lookup(routes, n, dst), want) == 0;
    printf("%s %s\n", label, ok ? "PASS" : "FAIL");
}

int main(void) {
    Route routes[3];
    routes[0] = make_route("10.0.0.0/8", "eth0");
    routes[1] = make_route("10.1.0.0/16", "eth1");
    routes[2] = make_route("0.0.0.0/0", "wan");
    test("longest-wins", routes, 3, "10.1.2.3", "eth1");
    test("shorter-match", routes, 3, "10.2.0.1", "eth0");
    test("default-route", routes, 3, "8.8.8.8", "wan");
    test("no-route-drop", routes, 2, "8.8.8.8", "drop");
    return 0;
}

// follow-up:
// 1. many routes -> binary trie on the address bits: O(32) per lookup, not O(n)
// 2. line-rate forwarding -> multibit trie in software, TCAM in hardware
// 3. same prefix added twice -> replace it, or keep the lower metric
