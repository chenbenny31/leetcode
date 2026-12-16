# Continuous batching simulator (inference-infra practice, reconstructed).
# requests[i] = (arrival_step, prompt_len, output_len), output_len >= 1, and
# prompt_len + output_len <= cap for every request. The engine has cap KV tokens.
# At each step t = 0, 1, 2, ...:
# 1. Requests with arrival_step <= t join the waiting queue (order: arrival, then id).
# 2. Admit from the FRONT of the queue while the front request's prompt_len +
#    output_len fits in the free capacity (reserved up front); stop at the first that
#    doesn't fit, even if a later one would (FIFO, head-of-line blocking).
# 3. Every running request makes one token this step (an admitted request does its
#    prefill and its first token in the same step).
# 4. A request that has made output_len tokens finishes at this step and frees its
#    reservation after the step.
# Return [(first_token_step, finish_step)] by request id. When nothing is running or
# waiting, time jumps to the next arrival.
# core idea: a step loop over a FIFO queue and a running list with a capacity counter.

import heapq
from collections import deque


# Each step admits from the queue, then decrements every running request.
# T: O(steps x running + n log n), S: O(n).
def simulate(requests, cap):
    n = len(requests)
    order = sorted(range(n), key=lambda rid: (requests[rid][0], rid))
    first = [-1] * n
    finish = [-1] * n
    waiting = deque()
    # running = [request id, tokens still to make]
    running = []
    used = 0
    nxt = 0
    done = 0
    t = 0
    while done < n:
        if len(running) == 0 and len(waiting) == 0 and requests[order[nxt]][0] > t:
            t = requests[order[nxt]][0]
        while nxt < n and requests[order[nxt]][0] <= t:
            waiting.append(order[nxt])
            nxt += 1

        while len(waiting) > 0:
            rid = waiting[0]
            need = requests[rid][1] + requests[rid][2]
            if need > cap - used:
                break
            waiting.popleft()
            used += need
            first[rid] = t
            running.append([rid, requests[rid][2]])

        still = []
        for item in running:
            item[1] -= 1
            if item[1] == 0:
                rid = item[0]
                finish[rid] = t
                used -= requests[rid][1] + requests[rid][2]
                done += 1
            else:
                still.append(item)
        running = still
        t += 1

    out = []
    for rid in range(n):
        out.append((first[rid], finish[rid]))
    return out


def test(label, requests, cap, want):
    print(label, "PASS" if simulate(requests, cap) == want else "FAIL")


def main():
    reqs = [(0, 4, 2), (0, 3, 3), (1, 1, 1)]
    test("head-of-line-blocking", reqs, 10, [(0, 1), (2, 4), (2, 2)])
    test("idle-jump", [(5, 1, 1)], 4, [(5, 5)])


main()


# ==================== follow-up 4 ====================
# Keep the original FIFO and upfront reservation rules. Skip all quiet steps.


# core idea: a job starting at t releases its reservation at t + output_len.
# Jump directly to the next admission or the earliest release that can help it.
# T: O(n log(n + 1)), S: O(n)
def simulate_events(requests, cap):
    order = []
    for i in range(len(requests)):
        order.append((requests[i][0], i))
    order.sort()
    out = [None] * len(requests)
    busy = []
    free = cap
    now = 0
    for arrival, i in order:
        _, prompt, length = requests[i]
        need = prompt + length
        now = max(now, arrival)
        while True:
            while busy and busy[0][0] <= now:
                _, tokens = heapq.heappop(busy)
                free += tokens
            if free >= need:
                break
            now = busy[0][0]
        free -= need
        out[i] = (now, now + length - 1)
        heapq.heappush(busy, (now + length, need))
    return out

# follow-up:
# 1. no head-of-line blocking -> admit any waiting request that fits; age the old ones
# 2. don't reserve output up front -> grow per token; on overflow preempt the newest
# 3. long prompts stall decode -> chunked prefill: cap prompt tokens admitted per step
