# 15 · Continuous Batching (infra practice) — FIFO simulation
# Each request is (arrival, prompt length, output length). Reserve both lengths
# at admission. Each running request emits one token per step, starting immediately.
# Return (first token step, last token step) for each request in input order.
#
# clarify:
# priority -> arrival then input index, no skipping a blocked head
# capacity -> each request fits alone, output length is positive
# release -> available at the step after the last token

import heapq


# T: O(n log n + total output tokens), S: O(n)
# core idea: order[head] is the next request. Admit it or advance one token step.
def simulate(requests, cap):
    order = []
    for i in range(len(requests)):
        arrv = requests[i][0]
        order.append((arrv, i))
    order.sort()

    out = [None] * len(requests)
    running = []  # (release step, reserved tokens)
    free = cap
    head = 0
    now = 0
    while head < len(order):
        arrv, req = order[head]
        _, prompt, output_len = requests[req]
        need = prompt + output_len
        if need > cap:
            raise ValueError("request exceeds capacity")
        if not running:
            now = max(now, arrv)

        # Admit as many requests as fit at this step.
        if arrv <= now and need <= free:
            release = now + output_len
            free -= need
            running.append((release, need))
            out[req] = (now, release - 1)
            head += 1
            continue

        # Each running request emits one token. Release before the next admission.
        now += 1
        still_running = []
        for release, tokens in running:
            if release == now:
                free += tokens
            else:
                still_running.append((release, tokens))
        running = still_running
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


# Jump directly to the next admission or the earliest release that can help it.
# T: O(n log n), S: O(n)
# core idea: a job starting at t releases its reservation at t + output_len.
def simulate_events(requests, cap):
    order = []
    for i in range(len(requests)):
        arrv = requests[i][0]
        order.append((arrv, i))
    order.sort()

    out = [None] * len(requests)
    busy = []  # (release step, reserved tokens)
    free = cap
    head = 0
    now = 0
    while head < len(order):
        arrv, req = order[head]
        _, prompt, output_len = requests[req]
        now = max(now, arrv)

        if busy and busy[0][0] <= now:
            _, tokens = heapq.heappop(busy)
            free += tokens
            continue

        need = prompt + output_len
        if need > cap:
            raise ValueError("request exceeds capacity")
        if need > free:
            now = busy[0][0]
            continue

        # Capacity returns one step after the last output token.
        release = now + output_len
        free -= need
        out[req] = (now, release - 1)
        heapq.heappush(busy, (release, need))
        head += 1
    return out

# follow-up:
# 1. no head-of-line blocking -> admit any waiting request that fits; age the old ones
# 2. don't reserve output up front -> grow per token; on overflow preempt the newest
# 3. long prompts stall decode -> chunked prefill: cap prompt tokens admitted per step
