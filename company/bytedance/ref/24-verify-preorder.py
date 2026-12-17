# 24 · Verify Preorder Serialization (LC 331, Medium) — count open slots
# Given comma-separated node values and # for nulls in preorder, decide whether
# they describe exactly one binary tree without building it.
#
# clarify:
# tokens -> valid integers or #, no empty fields
# empty tree -> one #
# extra tokens after a complete tree -> invalid


# T: O(n), S: O(1)
# core idea: one slot for the root. A null consumes one, a node adds one net.
def is_valid_serialization(preorder):
    slots = 1  # the root needs one slot
    token_start = True
    for ch in preorder:
        if ch == ",":
            token_start = True
            continue
        # Only the first character of a token affects the slot count.
        if not token_start:
            continue
        if slots == 0:
            return False

        token_start = False
        slots -= 1  # consume the incoming slot
        if ch != "#":
            slots += 2  # a real node opens two child slots
    return slots == 0


def test(label, preorder, want):
    ok = is_valid_serialization(preorder) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("null-root", "#", True)
    test("one-leaf", "12,#,#", True)
    test("missing-right", "1,#", False)
    test("extra-tree", "#,1,#,#", False)
    test("early-close", "9,#,#,2,#", False)
    test("asymmetric", "8,12,#,#,-3,#,#", True)


main()

# follow-up:
# 1. Stream of tokens -> keep slots across reads and check for zero at EOF.
# 2. Fixed arity d -> each real node adds d - 1 net slots.
