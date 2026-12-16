# Pipeline-parallel stage split (LC 410 Split Array Largest Sum, in inference-infra
# words). mem[i] = memory (GB) of layer i, in model order. Cut the layers into exactly
# k contiguous stages, one per GPU, 1 <= k <= len(mem), every stage non-empty.
# Return the smallest possible memory of the largest stage.
# core idea: binary search on the answer; a greedy pass checks if a cap needs <= k stages.


# Greedy: fill a stage until the next layer would pass cap. T: O(n), S: O(1).
def stages_needed(mem, cap):
    count = 1
    cur = 0
    for size in mem:
        if cur + size > cap:
            count += 1
            cur = 0
        cur += size
    return count


# Search cap in [max layer, total]. T: O(n log(sum)), S: O(1).
def min_max_stage(mem, k):
    lo = max(mem)
    hi = sum(mem)
    while lo < hi:
        mid = (lo + hi) // 2
        if stages_needed(mem, mid) <= k:
            hi = mid
        else:
            lo = mid + 1
    return lo


def test(label, mem, k, want):
    print(label, "PASS" if min_max_stage(mem, k) == want else "FAIL")


def main():
    test("two-stages", [4, 2, 3, 5, 1], 2, 9)
    test("one-layer-per-stage", [4, 2, 3, 5, 1], 5, 5)
    test("single-stage", [4, 2, 3, 5, 1], 1, 15)


main()


# ==================== follow-up 1 ====================
# Return the optimal cap and the starting indices of stages 2..k.


# core idea: pack from the right, leaving at least one layer per remaining stage.
# T: O(n log(sum(mem) + 2)), S: O(k)
def split_stages(mem, k):
    cap = min_max_stage(mem, k)
    cuts = []
    used = 0
    for i in range(len(mem) - 1, -1, -1):
        if used + mem[i] > cap or i + 1 < k:
            cuts.append(i + 1)
            k -= 1
            used = 0
        used += mem[i]
    cuts.reverse()
    return cap, cuts

# follow-up:
# 2. GPUs with different memory, fixed order -> greedy check against each GPU's own cap
# 3. balance time, not memory -> same search over per-layer compute time
