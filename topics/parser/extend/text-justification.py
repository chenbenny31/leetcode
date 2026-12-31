# problem:
# LC 68 Text Justification (Hard)
# pack words greedily into lines of exactly maxWidth, extra spaces going to the left
# gaps first; the last line and single-word lines are left-justified

# clarify:
# word longer than maxWidth -> assumed not to happen (the packing loop would not end)
# no words -> return []
# uneven spaces -> the leftmost gaps get one more each
# last line / single word -> one space between words, pad on the right

# design:
# greedy line packing
# take as many words as fit, then split the spare spaces over the gaps


# T: O(total output chars), S: O(output)
def full_justify(words, width):
    res = []
    left = 0
    while left < len(words):
        right = left
        chars = 0
        while right < len(words) and chars + len(words[right]) + right - left <= width:
            chars += len(words[right])
            right += 1
        gaps = right - left - 1
        parts = [words[left]]
        for i in range(gaps):
            spaces = 1
            if right < len(words):
                spaces = (width - chars) // gaps
                if i < (width - chars) % gaps:
                    spaces += 1
            parts.append(" " * spaces)
            parts.append(words[left + i + 1])
        res.append("".join(parts).ljust(width))
        left = right
    return res


def test(label, words, width, want):
    got = full_justify(words, width)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test(
        "extra-left",
        ['go', 'to', 'the', 'big', 'end'],
        10,
        ['go  to the', 'big end   ']
    )
    test("single-word-line", ['ab', 'cdefgh', 'i'], 6, ['ab    ', 'cdefgh', 'i     '])
    test("one-word", ['hi'], 4, ['hi  '])


main()


# follow-up:
# 1. right alignment -> pad the left margin
# 2. minimum raggedness -> DP over feasible line breaks
