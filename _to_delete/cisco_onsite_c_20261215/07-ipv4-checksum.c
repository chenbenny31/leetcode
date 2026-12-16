// IPv4 header checksum. compute: the one's-complement sum of the header's 16-bit
// big-endian words, with the checksum field (bytes 10-11) taken as 0, then inverted.
// verify: summing every word of a received header, checksum included, gives 0xFFFF,
// so checksum() over the whole header returns 0. Header length = IHL (low 4 bits of
// byte 0) * 4 bytes.
#include <stdio.h>
#include <stdint.h>
#include <string.h>

int header_len(const uint8_t *hdr) {
    return (hdr[0] & 0x0F) * 4;
}

// Add 16-bit words, fold the carries back in, invert. T: O(len), S: O(1).
uint16_t checksum(const uint8_t *hdr, int len) {
    uint32_t sum = 0;
    for (int i = 0; i + 1 < len; i += 2) {
        sum += (uint32_t)((hdr[i] << 8) | hdr[i + 1]);
    }
    // adding a carry back can create a new carry, so loop
    while (sum >> 16) {
        sum = (sum & 0xFFFF) + (sum >> 16);
    }
    return (uint16_t)~sum;
}

void check(int ok, const char *label) {
    printf("%s %s\n", label, ok ? "PASS" : "FAIL");
}

int main(void) {
    // a UDP packet 192.168.0.1 -> 192.168.0.199, checksum field = 0xb861
    uint8_t hdr[20] = {0x45, 0x00, 0x00, 0x73, 0x00, 0x00, 0x40, 0x00, 0x40, 0x11,
                       0xb8, 0x61, 0xc0, 0xa8, 0x00, 0x01, 0xc0, 0xa8, 0x00, 0xc7};
    int len = header_len(hdr);
    check(len == 20, "ihl-length");

    uint8_t zeroed[20];
    memcpy(zeroed, hdr, 20);
    zeroed[10] = 0;
    zeroed[11] = 0;
    check(checksum(zeroed, len) == 0xb861, "compute");
    check(checksum(hdr, len) == 0, "verify-ok");

    hdr[8] = 0x3f;
    check(checksum(hdr, len) != 0, "verify-corrupt");
    return 0;
}

// follow-up:
// 1. odd length (UDP / TCP data) -> pad the last byte with a zero byte
// 2. router decrements TTL -> incremental update (RFC 1624) instead of a full sum
