# 20 · Fixed-width ints and byte order (embedded basics list)
# Write / read a 32-bit unsigned int as exactly 4 bytes at offset pos of a bytearray.
# 0x12345678 -> big-endian (network order) 12 34 56 78, little-endian 78 56 34 12.
# write returns 4 (bytes written) or -1 if buf is too short; read returns the value
# or -1 if buf is too short.
#
# clarify:
# byte order -> fixed by the wire / file format, never by this machine
# value -> 0 <= value < 2**32
# core idea: value & 0xFF is the lowest byte; value >>= 8 drops it. Fill from the end
# for big-endian, from the front for little-endian.


def write_be(buf, pos, value):
    if pos + 4 > len(buf):
        return -1
    # the lowest byte goes last
    for idx in range(3, -1, -1):
        buf[pos + idx] = value & 0xFF
        value >>= 8
    return 4


def write_le(buf, pos, value):
    if pos + 4 > len(buf):
        return -1
    # the lowest byte goes first
    for idx in range(4):
        buf[pos + idx] = value & 0xFF
        value >>= 8
    return 4


def read_be(buf, pos):
    if pos + 4 > len(buf):
        return -1
    value = 0
    for idx in range(4):
        value = value * 256 + buf[pos + idx]
    return value


def read_le(buf, pos):
    if pos + 4 > len(buf):
        return -1
    value = 0
    for idx in range(3, -1, -1):
        value = value * 256 + buf[pos + idx]
    return value


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    be = bytearray(4)
    write_be(be, 0, 0x12345678)
    check("big-endian-bytes", be == bytearray.fromhex("12345678"))
    le = bytearray(4)
    write_le(le, 0, 0x12345678)
    check("little-endian-bytes", le == bytearray.fromhex("78563412"))
    check("round-trip", read_be(be, 0) == 0x12345678 and read_le(le, 0) == 0x12345678)
    short = bytearray(3)
    check("too-short", write_be(short, 0, 1) == -1 and read_le(short, 0) == -1)


main()

# follow-up:
# 1. this machine's order -> sys.byteorder; in C: store 1 in a uint32, look at byte 0
# 2. library -> value.to_bytes(4, "big"), int.from_bytes(b, "big"), struct.pack(">I")
# 3. 16 / 64 bit -> same loops with 2 / 8 bytes
