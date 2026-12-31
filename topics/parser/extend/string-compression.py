# problem:
# LC 443 String Compression (Medium)
# compress each run in place to char + length (length omitted if 1) with O(1) extra
# space; return the new length

# clarify:
# empty chars -> return 0
# run of 10 or more -> one char per digit of the length
# same letter in two separate runs -> each run is compressed on its own
# chars past the returned length -> left as they are

# design:
# read / write two pointers
# find each run with a read idx; emit char + count at a write idx behind it


# T: O(n), S: O(log n) for count digits
def compress(chars):
    read = 0
    write = 0
    while read < len(chars):
        start = read
        while read < len(chars) and chars[read] == chars[start]:
            read += 1
        chars[write] = chars[start]
        write += 1
        if read - start > 1:
            for digit in str(read - start):
                chars[write] = digit
                write += 1
    return write


def test(label, text, want):
    chars = list(text)
    length = compress(chars)
    got = "".join(chars[:length])
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("runs", 'aabbccc', 'a2b2c3')
    test("no-runs", 'abc', 'abc')
    test("multi-digit", 'bbbbbbbbbbbb', 'b12')
    test("single-char", 'z', 'z')


main()


# follow-up:
# 1. stream input -> flush each run when the character changes
# 2. decode digit characters -> escape literals before encoding
