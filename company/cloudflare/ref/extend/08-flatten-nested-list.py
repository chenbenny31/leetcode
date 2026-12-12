# 08 · Flatten a Nested List (extend, Easy) — recursion, then a stack
# not a candidate report: Interview Query shows it as a "featured question at
# Cloudflare", which is the site's own practice problem
# the input is a list whose elements are ints or lists of the same kind, to any depth;
# return all the ints in order in one flat list
#
# clarify:
# order -> left to right, depth first
# empty lists at any depth -> contribute nothing
# element types -> ints and lists only (ask about str: a str is iterable too)
# depth -> could be large: the recursive version stops near 1000 levels in Python
# C++ -> the input is LC 341's NestedInteger: isinstance(x, list) is !x.isInteger()


# core idea: walk the elements; an int is appended, a list is walked the same way
# T: O(total elements), S: O(depth) besides the output
def flatten(nested):
    out = []

    def dfs(items):
        for val in items:
            if isinstance(val, list):
                dfs(val)
            else:
                out.append(val)

    dfs(nested)
    return out


# the same walk with an explicit stack, for very deep input
# T: O(total elements), S: O(total elements)
def flatten_iterative(nested):
    out = []
    # elements still to visit; the next one is on top, so push in reverse order
    stack = list(reversed(nested))
    while stack:
        val = stack.pop()
        if isinstance(val, list):
            for child in reversed(val):
                stack.append(child)
        else:
            out.append(val)
    return out


# ==================== follow-up 1 ====================
# only flatten k levels -> pass depth to dfs; at depth k append the list as it is

# flatten_depth([1, [2, [3]]], 1) -> [1, 2, [3]], like JavaScript's arr.flat(1)
def flatten_depth(nested, k):
    out = []

    def dfs(items, depth):
        for val in items:
            # below depth k a list is kept as it is
            if isinstance(val, list) and depth < k:
                dfs(val, depth + 1)
            else:
                out.append(val)

    dfs(nested, 0)
    return out


# ==================== follow-up 2 ====================
# iterator with next / has_next (LC 341) -> the stack version, advanced lazily

# lazy: the stack is opened up only as far as the next int
class NestedIterator:
    def __init__(self, nested):
        # elements still to visit; the next one is on top
        self.stack = list(reversed(nested))

    # opens lists on top until the top is an int or the stack is empty
    def advance(self):
        while self.stack and isinstance(self.stack[-1], list):
            top = self.stack.pop()
            for child in reversed(top):
                self.stack.append(child)

    def has_next(self):
        self.advance()
        return len(self.stack) > 0

    def next(self):
        self.advance()
        return self.stack.pop()


# ==================== follow-up 3 ====================
# nested dicts to "a.b.c" keys -> dfs(prefix, value); join the prefix with "."

# {"a": {"b": 1}, "c": 2} -> {"a.b": 1, "c": 2}; an empty nested dict leaves no key
def flatten_dict(nested):
    out = {}

    def dfs(prefix, value):
        if isinstance(value, dict):
            for key in value:
                if prefix:
                    dfs(prefix + "." + key, value[key])
                else:
                    dfs(key, value[key])
        else:
            out[prefix] = value

    dfs("", nested)
    return out


# ==================== follow-up 4 ====================
# sum weighted by depth (LC 339) -> dfs(items, depth), add val * depth

# top-level ints have depth 1
def depth_sum(nested):
    total = 0

    def dfs(items, depth):
        nonlocal total
        for val in items:
            if isinstance(val, list):
                dfs(val, depth + 1)
            else:
                total += val * depth

    dfs(nested, 1)
    return total


# ==================== follow-up 5 ====================
# a generator -> "yield from dfs(val)" for a list, "yield val" for an int

# Python only: C++ has no generator; its lazy version is the iterator of follow-up 2
# yields the ints one by one; list(flatten_gen(nested)) gives the flat list
def flatten_gen(items):
    for val in items:
        if isinstance(val, list):
            yield from flatten_gen(val)
        else:
            yield val


# ==================== tests ====================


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
# 4. sum weighted by depth (LC 339) -> dfs(items, depth), add val * depth
# 5. a generator -> "yield from dfs(val)" for a list, "yield val" for an int
