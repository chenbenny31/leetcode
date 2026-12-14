# Cluster first-fit scheduler (Medium) — event simulation + min-heap of end times
# cap[i] = CPUs of node i; jobs[id] = [submit, duration, cpu], FIFO by (submit, id).
# The head job takes the lowest-index node with enough free CPUs, else it and all behind
# it wait until running jobs finish. Return the start time of every job.
#
# clarify:
# every job fits on some node -> yes, so nothing waits forever
# one job on one node -> CPUs are never split
# job ends at t, another submits at t -> the CPUs are free for it
# times -> sums of durations pass 2^31: C++ long long

import heapq
from collections import deque


# lowest-index node with at least `need` idle CPUs, or -1
def first_fit(free_cpu, need):
    for i in range(len(free_cpu)):
        if free_cpu[i] >= need:
            return i
    return -1


# core idea: time jumps to the next submit or completion; at each time release finished
# jobs, admit submits, then place waiting jobs in FIFO order
# T: O(J * (N + log J)), S: O(J + N) for J jobs, N nodes
def schedule(cap, jobs):
    num_jobs = len(jobs)
    # submit order: (submit, id)
    order = []
    for job_id in range(num_jobs):
        order.append((jobs[job_id][0], job_id))
    order.sort()
    # free_cpu[i] = idle CPUs on node i
    free_cpu = cap[:]
    # start[id] = start time of job id
    start = [0] * num_jobs
    # node_of[id] = node that runs job id
    node_of = [0] * num_jobs
    # running jobs across the whole cluster, earliest end first: (end time, id)
    running = []
    # ids submitted but not placed yet, FIFO
    q = deque()
    # order[nxt] = next job to submit
    nxt = 0
    now = 0
    while nxt < num_jobs or q:
        while running and running[0][0] <= now:
            _, job_id = heapq.heappop(running)
            free_cpu[node_of[job_id]] += jobs[job_id][2]
        while nxt < num_jobs and order[nxt][0] <= now:
            q.append(order[nxt][1])
            nxt += 1
        while q:
            job_id = q[0]
            cpu = jobs[job_id][2]
            node = first_fit(free_cpu, cpu)
            # head-of-line blocking: nobody behind the head may start
            if node == -1:
                break
            q.popleft()
            free_cpu[node] -= cpu
            node_of[job_id] = node
            start[job_id] = now
            heapq.heappush(running, (now + jobs[job_id][1], job_id))
        # a blocked head always has a running job to wait for, so next_time stays finite
        next_time = float("inf")
        if running:
            next_time = running[0][0]
        if nxt < num_jobs:
            next_time = min(next_time, order[nxt][0])
        now = next_time
    return start


# ==================== follow-up 2 ====================
# best fit -> the node with the smallest free >= need, in place of first_fit


# T: O(N); C++ set<pair<free, node>> with lower_bound({need, -1}) gives O(log N)
def best_fit(free_cpu, need):
    best = -1
    for i in range(len(free_cpu)):
        if free_cpu[i] >= need:
            if best == -1 or free_cpu[i] < free_cpu[best]:
                best = i
    return best


# ==================== tests ====================


def test(label, cap, jobs, want):
    ok = schedule(cap, jobs) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("wait-for-release", [4, 4], [[0, 13, 3], [0, 5, 3], [1, 1, 2], [1, 2, 2]],
         [0, 0, 5, 5])
    test("fits-on-arrival", [4, 4], [[0, 3, 4], [2, 1, 4]], [0, 2])
    test("head-of-line", [4], [[0, 5, 3], [1, 1, 4], [2, 1, 1]], [0, 5, 6])


main()

# follow-up:
# 1. backfill -> a later job starts now if it fits and ends before the head could start
# 2. best fit -> the node with the smallest free >= need, in place of first_fit
# 3. many nodes -> max segment tree on free CPUs, go left first: first fit in O(log N)
# 4. FIFO batch in [need, start, dur] order -> sort ids by start, wait on heap per id
