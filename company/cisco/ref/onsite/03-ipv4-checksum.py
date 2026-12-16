# 03 · IPv4 Header Checksum (networking practice for Cisco round 2; not a reported
# question). header = bytes. compute: one's-complement sum of the 16-bit big-endian
# words with the checksum field (bytes 10-11) taken as 0, then inverted. verify: the
# same sum over the whole received header, checksum included, gives 0xFFFF, so the
# function returns 0. Header length = IHL (low 4 bits of byte 0) * 4 bytes.
# core idea: add up the 16-bit words, add any overflow above 16 bits back in, then
# take 0xFFFF minus the sum.


def header_len(header):
    return (header[0] & 0x0F) * 4


# T: O(len), S: O(1).
def checksum(header):
    total = 0
    for pos in range(0, len(header) - 1, 2):
        # two bytes make one 16-bit word, high byte first
        total += header[pos] * 256 + header[pos + 1]
    # overflow above 16 bits is added back in; that can overflow again, so loop
    while total > 0xFFFF:
        total = total % 0x10000 + total // 0x10000
    # one's complement of a 16-bit number = 0xFFFF minus it
    return 0xFFFF - total


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    # a UDP packet 192.168.0.1 -> 192.168.0.199; its checksum field is 0xb861
    hdr = bytearray.fromhex("45000073000040004011b861c0a80001c0a800c7")
    check("ihl-length", header_len(hdr) == 20)
    zeroed = bytearray(hdr)
    zeroed[10] = 0
    zeroed[11] = 0
    check("compute", checksum(zeroed) == 0xB861)
    check("verify-ok", checksum(hdr) == 0)
    hdr[8] = 0x3F
    check("verify-corrupt", checksum(hdr) != 0)


main()

# follow-up:
# 1. odd length (UDP / TCP data) -> pad the last byte with a zero byte
# 2. router decrements TTL -> incremental update (RFC 1624) instead of a full sum
