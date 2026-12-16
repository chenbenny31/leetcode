# 24 · Verify Preorder Serialization (LC 331, Medium) — count open slots
# Given comma-separated node values and # for nulls in preorder, decide whether
# they describe exactly one binary tree without building it.
#
# clarify:
# tokens -> valid integers or #, no empty fields
# empty tree -> one #
# extra tokens after a complete tree -> invalid


# core idea: one slot for the root. A null consumes one, a node adds one net.
# T: O(n), S: O(1) for n characters, scan token starts without splitting the input.
def is_valid_serialization(preorder):
    slots = 1
    for i in range(len(preorder)):
        if i > 0 and preorder[i - 1] != ",":
            continue
        if slots == 0:
            return False
        if preorder[i] == "#":
            slots -= 1
        else:
            slots += 1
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
