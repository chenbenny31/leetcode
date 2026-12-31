# problem:
# LC 271 Encode and Decode Strings (Medium)
# encode a list of strs into one str and decode it back exactly

# clarify:
# any chars, '#' and digits included -> the len prefix keeps framing unambiguous
# empty list -> "" and back to an empty list
# empty str -> "0#", different from an empty list
# decode input -> assumed produced by encode, not validated

# design:
# length prefix
# "len#text": read len up to '#', take len


# T: O(total len), S: O(total len)
def encode(strs):
    out = ""
    for word in strs:
        out += str(len(word)) + "#" + word
    return out


# T: O(total len), S: O(total len)
def decode(data):
    strs = []
    pos = 0
    while pos < len(data):
        size = 0
        while data[pos] != "#":
            size = size * 10 + int(data[pos])
            pos += 1
        pos += 1
        # the text may hold '#' or digits: it is taken by len, never scanned
        strs.append(data[pos:pos + size])
        pos += size
    return strs


def test(label, data, want):
    ok = decode(data) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    texts = ["", "#", "12#ab"]
    test("delimiters", encode(texts), texts)
    test("empty", encode([]), [])


main()


# follow-up:
# 1. streaming decode -> keep partial length and payload buffers
# 2. related problem -> stack/must/decode-string.py
