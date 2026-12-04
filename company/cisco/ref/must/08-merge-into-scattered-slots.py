# 08 · Merge Into Scattered Slots (Cisco new-grad live 2026-05, LC 88 variant)
# Merge sorted incoming values into a list of sorted values and empty slots, in place.
#
# clarify:
# slots can be anywhere and there is one slot per incoming value
# None marks empty slots, so every integer including zero is a valid value
# statement reconstructed from a short report -> confirm how slots are marked


# core idea: pack the live values to the front, then fill from the back to avoid overwrite
# T: O(m + n), S: O(1)
def merge_scattered(values, incoming):
    packed = 0
    for value in values:
        if value is not None:
            values[packed] = value
            packed += 1

    left = packed - 1
    right = len(incoming) - 1
    write = len(values) - 1
    while right >= 0:
        if left >= 0 and values[left] > incoming[right]:
            values[write] = values[left]
            left -= 1
        else:
            values[write] = incoming[right]
            right -= 1
        write -= 1


def test(label, values, incoming, want):
    merge_scattered(values, incoming)
    print(label, "PASS" if values == want else "FAIL")


def main():
    test("slots-in-middle", [1, None, 3, None, 5], [2, 4], [1, 2, 3, 4, 5])
    test("slots-first", [None, None, 4, 6], [1, 5], [1, 4, 5, 6])
    test("all-slots", [None, None], [1, 2], [1, 2])
    test("no-slots", [1, 2], [], [1, 2])
    test("duplicate-zero", [None, 0], [0], [0, 0])


main()

# follow-up:
# 1. slots already at the end (LC 88) -> skip packing and use the given live length
# 2. ambiguous slot marker -> supply an explicit slot mask
# 3. output list allowed -> merge from the front into a new list
# 4. merge k sorted arrays -> heap of (value, array idx, element idx)
