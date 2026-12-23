# problem:
# LC 273 Integer to English Words (Hard)
# convert a non-negative int to English words

# clarify:
# 0 -> "Zero"
# all-zero group, as in 1000010 -> no scale word for it
# format -> no "and", no hyphens, no trailing space
# negative -> not handled (given >= 0)

# design:
# groups of three digits
# hundreds, tens, then ones; each word followed by a space


# T: O(1), S: O(1)
def number_to_words(num):
    small = ("Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve "
             "Thirteen Fourteen Fifteen Sixteen Seventeen Eighteen Nineteen").split()
    tens = "- - Twenty Thirty Forty Fifty Sixty Seventy Eighty Ninety".split()
    if num == 0:
        return small[0]
    groups = []
    for unit in ["", "Thousand", "Million", "Billion"]:
        x = num % 1000
        num //= 1000
        if not x:
            continue
        words = []
        if x >= 100:
            words.extend([small[x // 100], "Hundred"])
            x %= 100
        if x >= 20:
            words.append(tens[x // 10])
            x %= 10
        if x:
            words.append(small[x])
        if unit:
            words.append(unit)
        groups.append(" ".join(words))
    return " ".join(reversed(groups))


def test(label, num, want):
    got = number_to_words(num)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("zero", 0, 'Zero')
    test("teen", 115, 'One Hundred Fifteen')
    test("skip-zero-group", 1000010, 'One Million Ten')
    test("billion", 2000000000, 'Two Billion')
    test("tens", 21, "Twenty One")


main()


# follow-up:
# 1. larger units -> extend the scale list
# 2. currency -> convert cents separately and handle singular units
