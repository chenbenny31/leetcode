"""
cpu[i] is node's cap, task is [cpu-need, start, duration]
return actual starts in input order, waiting will block

clarify:
    FIFO
    placement -> first-fit
    guarantee fits in cap
"""
import heapq

# first node with enough free cpus
def first_fit(free, need):
    for node in range(len(free)):
        if free[node] >= need:
            return node
    return -1

# proc in FIFO order, jump to next finish time if head waits
# T: O(tn + tlogt), S: O(n+t), n=nodes, t=tasks
def schedule(cpu, tasks):
    free = cpu[:]
    order = []
    for i in range(len(tasks)):
        arrv = tasks[i][1]
        order.append((arrv, i))
    order.sort()

    starts = [0] * len(tasks)
    busy = []  # holds min-heap of (finish-t, node, CPUs-release)
    head = 0
    now = 0

    while head < len(order):
        arrv, i = order[head]
        need, _, dur = tasks[i]
        now = max(now, arrv)

        # update busy with now
        if busy and busy[0][0] <= now:
            _, node, cpus = heapq.heappop(busy)
            free[node] += cpus
            continue

        node = first_fit(free, need)
        if node == -1:
            # with no cap exceed guaranteed
            now, node, cpus = heapq.heappop(busy)
            free[node] += cpus
            continue

        starts[i] = now
        free[node] -= need
        heapq.heappush(busy, (now + dur, node, need))
        head += 1
    return starts

def test(label, cpu, tasks, want):
    ok = schedule(cpu, tasks) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("wait-twice", [4], [[2, 0, 3], [2, 0, 5], [4, 1, 1]], [0, 0, 5])
    test("empty", [1], [], [])
    test("blocked", [4], [[3, 0, 5], [4, 1, 2], [1, 2, 1]], [0, 5, 7])
    test("tie", [2], [[1, 0, 2], [1, 0, 2], [2, 2, 1]], [0, 0, 2])
    test("order", [4, 4, 3, 3], [[4, 3, 1], [4, 0, 6], [4, 1, 4]], [5, 0, 1])
    test("first-fit", [4, 3], [[3, 0, 4], [4, 0, 2]], [0, 4])


main()

def seg_tree_fit(tree, base, need):
    if tree[1] < need:
        return -1
    pos = 1
    while pos < base:
        pos *= 2
        if tree[pos] < need:
            pos += 1
    return pos - base

# each subtree stores the most free cpus within range
# T: O(n + tlog(n + t)), S: O(n + t)
def schedule_segment_tree(cpu, tasks):
    # build in O(n), start at based, unused leaves pad on right
    base = 1
    while base < len(cpu):
        base *= 2
    tree = [0] * (2 * base)
    for i in range(len(cpu)):
        tree[base + i] = cpu[i]  # node-i's leaf = base+i
    for pos in range(base - 1, 0, -1):
        tree[pos] = max(tree[2 * pos], tree[2 * pos + 1])

    # point update in O(logn), rev with neg delta, release if pos
    def update(node, delta):
        pos = base + node
        tree[pos] += delta
        while pos > 1:
            pos //= 2  # pos // 2 is parent
            tree[pos] = max(tree[2 * pos], tree[2 * pos + 1])

    order = []
    for i in range(len(tasks)):
        arrv = tasks[i][1]
        order.append((arrv, i))
    order.sort()

    starts = [0] * len(tasks)
    busy = []  # (finish, node, cpus)
    head = 0
    now = 0
    while head < len(order):
        arrv, i = order[head]
        need, _, dur = tasks[i]
        now = max(now, arrv)

        if busy and busy[0][0] <= now:
            _, node, cpus = heapq.heappop(busy)
            update(node, cpus)
            continue

        node = seg_tree_fit(tree, base, need)
        if node == -1:
            now, node, cpus = heapq.heappop(busy)
            update(node, cpus)
            continue
        
        starts[i] = now
        update(node, -need)
        heapq.heappush(busy, (now + dur, node, need))
        head += 1
    return starts

