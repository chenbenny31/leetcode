# 10 · Fewest Partitions to Hold the Data (Cloudflare phone screen, 2025-05)
# partitions[k] = capacity of disk partition k, used[k] = data on it now. Data can be
# moved between partitions in chunks. Return the fewest partitions that can hold all
# the data: [10, 15, 15, 20] with [5, 10, 15, 5] -> 2 (the 20 and one 15)
#
# clarify:
# data splits freely -> yes, so only the total matters, not which piece goes where
# no data at all -> 0
# total fills the picked ones exactly -> that count is enough
# data always fits -> yes (used[k] <= partitions[k]); -1 if it somehow does not


# core idea: only the total matters, so take the largest partitions first until their
# capacity covers it
# T: O(n log n), S: O(n) for the sorted copy
def min_partitions(partitions, used):
    need = sum(used)
    sizes = sorted(partitions, reverse=True)
    cnt = 0
    for size in sizes:
        if need <= 0:
            break
        need -= size
        cnt += 1
    if need > 0:
        return -1
    return cnt


def test(label, partitions, used, want):
    print(label, "PASS" if min_partitions(partitions, used) == want else "FAIL")


def main():
    test("statement-example", [10, 15, 15, 20], [5, 10, 15, 5], 2)
    test("no-data", [10, 20], [0, 0], 0)
    test("exact-fill", [10, 10], [10, 10], 2)
    test("one-big-holds-all", [5, 30, 5], [5, 5, 5], 1)
    test("largest-not-first-in-input", [5, 10, 20], [5, 10, 5], 1)
    test("does-not-fit", [5], [7], -1)
    test("no-partitions", [], [], 0)


main()

# follow-up:
# 1. data cannot split (whole files) -> bin packing, NP-hard; first-fit decreasing
# 2. without sorting everything -> max-heap, pop until covered: O(n + k log n)
# 3. small capacities -> counting sort by size: O(n + max size)
# 4. fewest bytes moved -> keep what already sits on the picked partitions, move the rest
# 5. in place, O(1) extra -> partitions.sort(reverse=True) if mutating the input is fine
