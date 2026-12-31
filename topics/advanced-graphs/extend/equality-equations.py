# problem:
# LC 990 Satisfiability of Equality Equations (Medium)
# given strs "a==b" / "a!=b", can integers be assigned so that all of them hold?

# clarify:
# format -> 4 chars, one lowercase letter on each side
# "a!=a" -> false
# input order -> irrelevant, every "==" is applied before any "!=" check
# empty input -> true

# design:
# union-find
# unite all "==" pairs first; then no "!=" pair may share a group


def find(parent, x):
    while x != parent[x]:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def unite(parent, size, a, b):
    a = find(parent, a)
    b = find(parent, b)
    if a == b:
        return False
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]
    return True


# T: O(N * alpha), S: O(1) — 26 letters
def equations_possible(equations):
    parent = list(range(26))
    size = [1] * 26
    for eq in equations:
        if eq[1] == "=":
            unite(parent, size, ord(eq[0]) - 97, ord(eq[3]) - 97)
    for eq in equations:
        if eq[1] == "!":
            if find(parent, ord(eq[0]) - 97) == find(parent, ord(eq[3]) - 97):
                return False
    return True


def test(label, equations, want):
    got = equations_possible(equations)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("transitive-clash", ['a==b', 'b==c', 'a!=c'], False)
    test("separate-groups", ['a==b', 'c==d', 'a!=c'], True)
    test("self-differs", ['a!=a'], False)
    test("order-independent", ['a!=c', 'a==b', 'b==c'], False)
    test("repeated", ["a==b", "c==a", "a==c"], True)


main()


# follow-up:
# 1. larger alphabet -> compress variable names to indices
# 2. produce values -> assign each variable its root index
