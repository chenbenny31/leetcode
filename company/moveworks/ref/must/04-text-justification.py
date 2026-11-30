# 04 · Text Justification (Moveworks ×4, Hard) — LC 68
# pack words greedily into lines of exactly max_width chars, spaces between words
# leftover spaces spread over the gaps, left gaps get the extra ones
# last line and one-word lines are left-justified (pad the right end)
#
# clarify:
# word longer than max_width -> never
# empty word list -> not given (LC: at least one word)
# uneven spaces -> gaps on the left get one more
# last line -> single spaces, pad the right end
# line with one word -> left-justified (no gap to stretch)


# core idea: fill a line until the next word won't fit, then spread its spaces left first
# T: O(total chars), S: O(max_width) besides the output
def full_justify(words, max_width):
    result = []
    # words of the line being filled
    cur = []
    # letters only; len(cur) = min spaces needed once the next word joins
    cur_len = 0

    for word in words:
        if cur_len + len(word) + len(cur) > max_width:
            spaces = max_width - cur_len
            if len(cur) == 1:
                # one-word line: left-justified
                result.append(cur[0] + " " * spaces)
            else:
                gaps = len(cur) - 1
                each = spaces // gaps
                extra = spaces % gaps
                line = ""
                for idx in range(len(cur)):
                    line += cur[idx]
                    if idx < gaps:
                        line += " " * each
                        # extra spaces go to the left gaps
                        if idx < extra:
                            line += " "
                result.append(line)
            cur = []
            cur_len = 0
        cur.append(word)
        cur_len += len(word)

    # last line: left-justified
    last = " ".join(cur)
    last += " " * (max_width - len(last))
    result.append(last)
    return result


def test(label, words, max_width, want):
    ok = full_justify(words, max_width) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one-word", ["a"], 3, ["a  "])
    test("exact-fit", ["ab"], 2, ["ab"])
    test("last-line-left", ["a", "b"], 5, ["a b  "])
    test("one-space-gap", ["a", "b", "c"], 3, ["a b", "c  "])
    test("spaces-spread", ["a", "b", "x"], 4, ["a  b", "x   "])
    test("extra-goes-left", ["a", "b", "c", "d"], 6, ["a  b c", "d     "])
    test("one-word-line", ["abc", "de"], 4, ["abc ", "de  "])
    test("two-lines", ["to", "be", "or", "not", "to"], 10, ["to  be  or", "not to    "])


main()

# follow-up:
# 1. right-justify -> same packing; all spaces go before the first word
# 2. center -> same packing; (max_width - line len) // 2 spaces left, the rest right
# 3. word longer than max_width -> cut it into max_width-sized pieces before packing
# 4. words arrive as a stream -> keep cur_words; emit a line when the next won't fit
# 5. rearrange spaces in one line (LC 1592) -> the same total // gaps + extra split
