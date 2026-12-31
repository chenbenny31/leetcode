# problem:
# LC 2305 Fair Distribution of Cookies
# Minimize the maximum cookies assigned to any child

# clarify:
# bags -> indivisible

# design:
# assign each bag to a child and minimize the largest load across assignments


# T: O(k^n), S: O(n+k)
def distribute_cookies(cookies, k):
    buckets = [0] * k
    best = float("inf")

    def dfs(pos):
        nonlocal best
        if pos == len(cookies):
            best = min(best, max(buckets))
            return
        for child in range(k):
            tried = False
            for earlier in range(child):
                if buckets[earlier] == buckets[child]:
                    tried = True
            if tried or buckets[child] + cookies[pos] >= best:
                continue
            buckets[child] += cookies[pos]
            dfs(pos + 1)
            buckets[child] -= cookies[pos]

    dfs(0)
    return best


def test(label, cookies, k, want):
    ok = distribute_cookies(cookies, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("split", [1, 2, 3], 2, 3)
    test("one-child", [1, 2], 1, 3)


main()


# follow-up:
# 1. symmetric loads -> skip equivalent child states
# 2. related problem -> backtracking/must/partition-k-equal-subsets.py
