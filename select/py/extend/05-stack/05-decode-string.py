# LC 394 Decode String (Medium) — two stacks saved at each '['
# decode k[encoded] = encoded repeated k times; brackets may nest
#
# clarify:
# input valid? -> yes
# digits -> only as repeat cnts, never in text
# multi-digit k -> yes, build num digit by digit
# output len -> can be huge; assume it fits in memory


# core idea: at '[' save (cnt, text so far), start a fresh text; at ']' repeat the cur
# text cnt times and append it to the saved text
# T: O(output len), S: O(output len)
def decode_string(s):
    # repeat cnt of each open bracket
    counts = []
    # text built before each open bracket
    prevs = []
    # text inside the innermost open bracket so far (C++: cur += c is amortized O(1))
    cur = ""
    num = 0
    for c in s:
        if "0" <= c <= "9":
            num = num * 10 + int(c)

        elif c == "[":
            counts.append(num)
            prevs.append(cur)
            num = 0
            cur = ""

        elif c == "]":
            outer = prevs.pop()
            cnt = counts.pop()
            for _ in range(cnt):
                outer += cur
            cur = outer

        else:
            cur += c
    return cur


# ==================== follow-up 1 ====================
# recursive -> decode from a shared pos until ']' or end; on k[ recurse, repeat k

# T: O(output len), S: O(output len)
def decode_string_recursive(s):
    pos = 0

    def decode():
        nonlocal pos
        out = ""
        num = 0
        while pos < len(s):
            c = s[pos]
            pos += 1
            if "0" <= c <= "9":
                num = num * 10 + int(c)
            elif c == "[":
                inner = decode()
                for _ in range(num):
                    out += inner
                num = 0
            elif c == "]":
                return out
            else:
                out += c
        return out

    return decode()


# ==================== follow-up 2 ====================
# k-th char without expanding (LC 880) -> decoded size, then scan back with k %= size

# letters and digits 2-9, a digit repeats all so far; 1-based k
# T: O(n), S: O(1); C++: size in long long
def decode_at_index(s, k):
    size = 0
    end = 0
    while size < k:
        c = s[end]
        if "0" <= c <= "9":
            size *= int(c)
        else:
            size += 1
        end += 1
    for i in range(end - 1, -1, -1):
        c = s[i]
        if "0" <= c <= "9":
            size //= int(c)
            k %= size
            # k = 0 means the last char of a copy
            if k == 0:
                k = size
        else:
            if k == size:
                return c
            size -= 1
    return ""


# ==================== follow-up 3 ====================
# (ab){3} format -> same two stacks; '(' pushes, on ')' read the {k} that follows

# every ')' is followed by {k}. T: O(output len), S: O(output len)
def decode_braces(s):
    prevs = []
    cur = ""
    pos = 0
    while pos < len(s):
        c = s[pos]
        if c == "(":
            prevs.append(cur)
            cur = ""
            pos += 1

        elif c == ")":
            # skip ")" and "{"
            pos += 2
            num = 0
            while s[pos] != "}":
                num = num * 10 + int(s[pos])
                pos += 1
            pos += 1
            outer = prevs.pop()
            for _ in range(num):
                outer += cur
            cur = outer

        else:
            cur += c
            pos += 1
    return cur


# ==================== follow-up 4 ====================
# nested list weight sum "[[2],-3]" (LC 339) -> char loop: track depth, add num * depth

# T: O(n), S: O(1)
def depth_sum_text(s):
    total = 0
    depth = 0
    num = 0
    sign = 1
    for c in s:
        if "0" <= c <= "9":
            num = num * 10 + int(c)
        elif c == "-":
            sign = -1
        elif c == "[" or c == "]" or c == ",":
            # a num ends here (num = 0 if there was none)
            total += sign * num * depth
            num = 0
            sign = 1
            if c == "[":
                depth += 1
            elif c == "]":
                depth -= 1
    return total


# ==================== follow-up 5 ====================
# LC 339 on the NestedInteger API -> DFS(list, depth), or BFS with depth += 1 per level

# stand-in for the given API: either a val, or a list of NestedInteger
class NestedInteger:
    def __init__(self, val=None):
        self.val = val
        self.items = []

    def is_integer(self):
        return self.val is not None

    def get_integer(self):
        return self.val

    def get_list(self):
        return self.items


# T: O(total items), S: O(max depth)
def depth_sum(nested_list):

    def dfs(items, depth):
        total = 0
        for item in items:
            if item.is_integer():
                total += item.get_integer() * depth
            else:
                total += dfs(item.get_list(), depth + 1)
        return total

    return dfs(nested_list, 1)


# ==================== follow-up 6 ====================
# encode / decode list of strings (LC 271) -> "len#text": read len up to '#', take len

# T: O(total len), S: O(total len)
def encode(strs):
    out = ""
    for word in strs:
        out += str(len(word)) + "#" + word
    return out


def decode(data):
    strs = []
    pos = 0
    while pos < len(data):
        size = 0
        while data[pos] != "#":
            size = size * 10 + int(data[pos])
            pos += 1
        pos += 1
        # the text may hold '#' or digits: it is taken by len, never scanned
        strs.append(data[pos:pos + size])
        pos += size
    return strs


# ==================== tests ====================


def test(label, s, want):
    ok = decode_string(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("flat", "2[ab]c", "ababc")
    test("nested", "2[a2[b]]", "abbabb")
    test("multi-digit", "10[a]", "aaaaaaaaaa")
    test("text-around", "x2[y]z", "xyyz")


main()

# follow-up:
# 1. recursive -> decode from a shared pos until ']' or end; on k[ recurse, repeat k
# 2. k-th char without expanding (LC 880) -> decoded size, then scan back with k %= size
# 3. (ab){3} format -> same two stacks; '(' pushes, on ')' read the {k} that follows
# 4. nested list weight sum "[[2],-3]" (LC 339) -> char loop: track depth, add num * depth
# 5. LC 339 on the NestedInteger API -> DFS(list, depth), or BFS with depth += 1 per level
# 6. encode / decode list of strings (LC 271) -> "len#text": read len up to '#', take len
