# 12 · Pipeline Stage Split (LC 410, Hard) — binary search on capacity
# Split layers in order across k GPUs to minimize the largest memory total.
#
# clarify:
# layers -> nonnegative integer sizes, contiguous groups, no reordering
# stages -> exactly k nonempty groups, 1 <= k <= len(mem)


# T: O(n), S: O(1)
# core idea: fill each stage until the next layer would exceed the cap.
def stages_needed(mem, cap):
    count = 1
    used = 0
    for size in mem:
        if used + size > cap:
            count += 1
            used = 0
        used += size
    return count


# T: O(n log total), S: O(1)  # total = sum(mem)
# core idea: if a cap needs fewer than k groups, splitting groups still fits.
def min_max_stage(mem, k):
    # One layer must fit. All layers together always fit.
    lo = max(mem)
    hi = sum(mem)
    while lo < hi:
        mid = (lo + hi) // 2
        if stages_needed(mem, mid) > k:
            lo = mid + 1
        else:
            hi = mid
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


# T: O(n log total), S: O(k)  # including cuts
# core idea: pack from the right, leaving at least one layer per remaining stage.
def split_stages(mem, k):
    cap = min_max_stage(mem, k)
    remaining = k
    cuts = []
    used = 0
    for i in range(len(mem) - 1, -1, -1):
        over_cap = used + mem[i] > cap
        # Cutting here leaves exactly one layer per earlier stage.
        must_cut = i + 1 < remaining
        if over_cap or must_cut:
            cuts.append(i + 1)
            remaining -= 1
            used = 0
        used += mem[i]
    cuts.reverse()
    return cap, cuts

# follow-up:
# 2. GPUs with different memory, fixed order -> greedy check against each GPU's own cap
# 3. balance time, not memory -> same search over per-layer compute time
