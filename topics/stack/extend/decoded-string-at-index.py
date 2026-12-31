# problem:
# LC 880 Decoded String at Index
# A digit repeats the current decoded prefix that many times. Return character k

# clarify:
# index -> one-based

# design:
# decoded size, then scan back with k %= size


# letters and digits 2-9, a digit repeats all so far; 1-based k
# T: O(n), S: O(1)
def decode_at_index(s, k):
    size = 0
    end = 0
    while size < k:
        c = s[end]
        if "0" <= c <= "9":
            size *= int(c)
        else:
            size += 1
        end += 1
    for i in range(end - 1, -1, -1):
        c = s[i]
        if "0" <= c <= "9":
            size //= int(c)
            k %= size
            # k = 0 means the last char of a copy
            if k == 0:
                k = size
        else:
            if k == size:
                return c
            size -= 1
    return ""


def test(label, s, k, want):
    ok = decode_at_index(s, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("repeat", 'ab3', 5, 'a')
    test("single", 'x2', 2, 'x')


main()


# follow-up:
# 1. many queries -> precompute decoded prefix lengths
# 2. related problem -> stack/must/decode-string.py
