# 19 · memcpy / memmove by hand (embedded basics list)
# Copy n bytes inside one bytearray from offset src to offset dst.
# (1) memcpy may assume the two ranges don't overlap
# (2) memmove must be right when they overlap
#
# clarify:
# ranges inside the buffer -> the caller's job, not checked
# buf[dst:dst + n] = buf[src:src + n] -> a slice copies through a temp, so it is always
# safe; the interviewer wants the byte loop and the direction rule
# core idea: dst after src and overlapping -> copy from the end, else from the front.


# Front to back. T: O(n), S: O(1).
def memcpy(buf, dst, src, n):
    for pos in range(n):
        buf[dst + pos] = buf[src + pos]


# Back to front when dst > src, so no source byte is overwritten before it is read.
# T: O(n), S: O(1).
def memmove(buf, dst, src, n):
    if dst <= src:
        for pos in range(n):
            buf[dst + pos] = buf[src + pos]
    else:
        for pos in range(n - 1, -1, -1):
            buf[dst + pos] = buf[src + pos]


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    buf = bytearray(b"abcdef")
    memcpy(buf, 3, 0, 3)
    check("memcpy-no-overlap", buf == bytearray(b"abcabc"))

    bad = bytearray(b"abcdef")
    memcpy(bad, 2, 0, 4)
    check("memcpy-overlap-breaks", bad == bytearray(b"ababab"))

    right = bytearray(b"abcdef")
    memmove(right, 2, 0, 4)
    check("memmove-shift-right", right == bytearray(b"ababcd"))

    left = bytearray(b"abcdef")
    memmove(left, 0, 2, 4)
    check("memmove-shift-left", left == bytearray(b"cdefef"))


main()

# follow-up:
# 1. faster in C -> copy a word (8 bytes) at a time once both pointers are aligned
# 2. C signature -> void *memmove(void *dst, const void *src, size_t n), returns dst
