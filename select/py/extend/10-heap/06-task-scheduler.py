# LC 621 Task Scheduler (Medium) — max-heap by remaining count, n + 1 cycles
# tasks are letters A-Z, one unit each; two runs of the same letter need at least n
# units between them (idle allowed). Return the min total units.
#
# clarify:
# n = 0 -> no cooldown, answer is len(tasks)
# task order -> free to pick
# tasks empty -> ask; here tasks has at least one
# idle units -> counted in the answer

import heapq


# solution 1: heap simulation; use it when the schedule itself may be asked
# core idea: fill cycles of n + 1 slots with the letters that have the most copies left
# T: O(total log 26) = O(total) for the total num of tasks, S: O(26)
def least_interval(tasks, n):
    # freq[letter] = copies of that letter
    freq = [0] * 26
    for task in tasks:
        freq[ord(task) - ord("A")] += 1
    # -copies left of each letter still to run, largest copies on top
    heap = []
    for copies in freq:
        if copies > 0:
            heapq.heappush(heap, -copies)
    time = 0
    while heap:
        # letters run in this cycle that still have copies left
        requeue = []
        ran = 0
        while ran <= n and heap:
            copies = -heapq.heappop(heap)
            ran += 1
            if copies > 1:
                requeue.append(copies - 1)
        for copies in requeue:
            heapq.heappush(heap, -copies)
        # the last cycle needs no idle tail
        if heap:
            time += n + 1
        else:
            time += ran
    return time


# solution 2: formula; shortest to type when only the length is asked
# core idea: max_freq - 1 full frames of n + 1 slots, plus a last row of the letters tied
# at max_freq; never less than the task count
# T: O(total), S: O(26)
def least_interval_formula(tasks, n):
    # freq[letter] = copies of that letter
    freq = [0] * 26
    for task in tasks:
        freq[ord(task) - ord("A")] += 1
    max_freq = max(freq)
    num_at_max = 0
    for cnt in freq:
        if cnt == max_freq:
            num_at_max += 1
    frame_slots = (max_freq - 1) * (n + 1) + num_at_max
    # more tasks than frame slots: the frames overflow and no idle is needed
    return max(len(tasks), frame_slots)


# ==================== follow-up 1 ====================
# return the schedule -> keep the letter in the heap; '_' for each idle of a full cycle


def build_schedule(tasks, n):
    freq = [0] * 26
    for task in tasks:
        freq[ord(task) - ord("A")] += 1
    # (-copies left, letter)
    heap = []
    for i in range(26):
        if freq[i] > 0:
            heapq.heappush(heap, (-freq[i], chr(ord("A") + i)))
    schedule = []
    while heap:
        requeue = []
        ran = 0
        while ran <= n and heap:
            neg, letter = heapq.heappop(heap)
            schedule.append(letter)
            ran += 1
            if neg < -1:
                requeue.append((neg + 1, letter))
        for item in requeue:
            heapq.heappush(heap, item)
        if heap:
            for _ in range(n + 1 - ran):
                schedule.append("_")
    return "".join(schedule)


# ==================== follow-up 2 ====================
# fixed task order (LC 2365) -> map task -> next allowed day


# T: O(total), S: O(distinct tasks); days can pass 2^31: C++ long long
def task_scheduler_fixed_order(tasks, space):
    # next_day[task] = first day this task may run again
    next_day = {}
    day = 0
    for task in tasks:
        day += 1
        if task in next_day:
            day = max(day, next_day[task])
        next_day[task] = day + space + 1
    return day


# ==================== tests ====================


def test(label, tasks, n, want):
    ok = least_interval(tasks, n) == want and least_interval_formula(tasks, n) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("idle-needed", ["A", "A", "A", "B"], 2, 7)
    test("no-cooldown", ["A", "B", "A"], 0, 3)
    test("tie-at-max", ["A", "A", "B", "B"], 2, 5)
    test("no-idle", ["A", "A", "B", "B", "C", "C", "D"], 1, 7)


main()

# follow-up:
# 1. return the schedule -> keep the letter in the heap; '_' for each idle of a full cycle
# 2. fixed task order (LC 2365) -> map task -> next allowed day, O(total)
# 3. same letters at least k apart, build the str (LC 358) -> 10-heap/07 follow-up 3
# 4. tick one unit at a time -> heap of cnts + deque of (ready time, cnt)
