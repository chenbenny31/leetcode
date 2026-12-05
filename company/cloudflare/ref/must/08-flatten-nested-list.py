# 08 · Flatten a Nested List (Cloudflare, reported, Easy) — recursion, then a stack
# the input is a list whose elements are ints or lists of the same kind, to any depth;
# return all the ints in order in one flat list
#
# clarify:
# order -> left to right, depth first
# empty lists at any depth -> contribute nothing
# element types -> ints and lists only (ask about str: a str is iterable too)
# depth -> could be large: the recursive version stops near 1000 levels in Python


# core idea: walk the elements; an int is appended, a list is walked the same way
# T: O(total elements), S: O(depth) besides the output
def flatten(nested):
    out = []

    def dfs(items):
        for x in items:
            if isinstance(x, list):
                dfs(x)
            else:
                out.append(x)

    dfs(nested)
    return out


# the same walk with an explicit stack, for very deep input
# T: O(total elements), S: O(total elements)
def flatten_iterative(nested):
    out = []
    # elements still to visit; the next one is on top, so push in reverse order
    stack = list(reversed(nested))
    while stack:
        x = stack.pop()
        if isinstance(x, list):
            for idx in range(len(x) - 1, -1, -1):
                stack.append(x[idx])
        else:
            out.append(x)
    return out


def test(label, nested, want):
    ok = flatten(nested) == want and flatten_iterative(nested) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], [])
    test("flat", [1, 2], [1, 2])
    test("one-level", [1, [2, 3], 4], [1, 2, 3, 4])
    test("deep", [1, [2, [3, [4]]]], [1, 2, 3, 4])
    test("empty-inside", [[], [1, []], 2], [1, 2])
    test("list-first", [[1, 2], 3], [1, 2, 3])
    test("only-empties", [[], [[]]], [])


main()

# follow-up:
# 1. only flatten k levels -> pass depth to dfs; at depth k append the list as it is
# 2. iterator with next / has_next (LC 341) -> the stack version, advanced lazily
# 3. nested dicts to "a.b.c" keys -> dfs(prefix, value); join the prefix with "."
# 4. sum weighted by depth (LC 339) -> dfs(items, depth), add x * depth
# 5. a generator -> "yield from dfs(x)" for a list, "yield x" for an int
