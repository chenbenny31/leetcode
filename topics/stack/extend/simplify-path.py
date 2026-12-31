# problem:
# LC 71 Simplify Path (Medium)
# return the canonical form of an absolute Unix path: single '/' separators, no
# trailing '/', "." skipped, ".." goes up one level

# clarify:
# "..." or ".a" -> ordinary names
# ".." at the root -> ignored
# repeated or trailing '/' -> collapsed
# nothing left -> "/"

# design:
# stack of names
# split on '/'; ".." pops the stack, "." is skipped, other names are pushed


# T: O(n), S: O(n)
def simplify_path(path):
    stack = []
    for name in path.split("/"):
        if name == "..":
            if stack:
                stack.pop()
        elif name and name != ".":
            stack.append(name)
    return "/" + "/".join(stack)


def test(label, path, want):
    got = simplify_path(path)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("dots-and-up", '/a/./b/../../c/', '/c')
    test("above-root", '/../', '/')
    test("double-slash", '//a///b', '/a/b')
    test("three-dots-is-a-name", '/a/...', '/a/...')


main()


# follow-up:
# 1. relative paths -> preserve unmatched leading ..
# 2. symlinks -> expand targets with a traversal limit
