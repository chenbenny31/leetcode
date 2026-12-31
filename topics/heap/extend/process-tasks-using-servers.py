# problem:
# LC 1882 Process Tasks Using Servers
# Assign arriving tasks to the lightest available server

# clarify:
# tie -> smaller server index

# design:
# heap of free (weight, server) + heap of busy (free time, ..)


import heapq


# task j arrives at second j and runs tasks[j] seconds on the free server of smallest
# (weight, index)
# T: O((n+m)*log(n+1)), S: O(n+m)
def assign_tasks(servers, tasks):
    free = []
    for i in range(len(servers)):
        heapq.heappush(free, (servers[i], i))
    # (free time, weight, server), earliest release first
    busy = []
    result = []
    time = 0
    for j in range(len(tasks)):
        time = max(time, j)
        # every server is busy: wait for the first release
        if not free and busy[0][0] > time:
            time = busy[0][0]
        while busy and busy[0][0] <= time:
            _, weight, server = heapq.heappop(busy)
            heapq.heappush(free, (weight, server))
        weight, server = heapq.heappop(free)
        result.append(server)
        heapq.heappush(busy, (time + tasks[j], weight, server))
    return result


def test(label, servers, tasks, want):
    ok = assign_tasks(servers, tasks) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("weights", [3, 1], [3, 1], [1, 0])
    test("busy", [3], [4, 2, 1], [0, 0, 0])
    test("tie", [2, 2], [1, 1], [0, 0])


main()


# follow-up:
# 1. prioritized tasks -> ready queue ordered by priority
# 2. related problem -> heap/must/single-threaded-cpu.py
