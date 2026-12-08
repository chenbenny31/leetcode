"""
clarify:
    data freely splits
    no data -> 0
    data always fit
    allow sort input in place
"""

# only the total matters, take the max partition first until cap cover it
# T: O(nlog n), S: O(1)
def min_partitions(partitions, used):
    need = sum(used)
    partitions.sort(reverse=True)
    count = 0
    for size in partitions:
        if need <= 0:
            break
        need -= size
        count += 1
    if need > 0:
        return -1
    return count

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
