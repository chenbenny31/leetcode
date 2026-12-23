# problem:
# LC 726 Number of Atoms (Hard)
# count each atom in a formula like "Mg(OH)2"; output names sorted, each followed by
# its count if > 1

# clarify:
# atom name -> one uppercase letter, then any lowercase ones
# no digits after an atom or ')' -> 1
# count of 1 -> not written in the output
# formula -> well-formed, assumed (given)

# design:
# stack of count maps
# push counts for each group and merge them with its multiplier on close


from collections import Counter


# T: O(n^2) worst case for nested merges, S: O(n)
def count_of_atoms(formula):
    stack = [Counter()]
    i = 0
    n = len(formula)
    while i < n:
        if formula[i] == "(":
            stack.append(Counter())
            i += 1
            continue
        start = i
        i += 1
        while i < n and formula[i].islower():
            i += 1
        name = formula[start:i]
        count = 0
        while i < n and formula[i].isdigit():
            count = count * 10 + int(formula[i])
            i += 1
        count = max(1, count)
        if name == ")":
            group = stack.pop()
            for atom, freq in group.items():
                stack[-1][atom] += freq * count
        else:
            stack[-1][name] += count
    parts = []
    for name, count in sorted(stack[0].items()):
        parts.append(name)
        if count > 1:
            parts.append(str(count))
    return "".join(parts)


def test(label, formula, want):
    got = count_of_atoms(formula)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("sorted-counts", 'H2O', 'H2O')
    test("group", 'Mg(OH)2', 'H2MgO2')
    test("nested-group", '(Be(OH)2)3', 'Be3H6O6')
    test("two-letter-atom", 'Fe', 'Fe')


main()


# follow-up:
# 1. nested brackets -> handle both bracket types on the stack
# 2. avoid repeated merges -> scan backward with a running multiplier
