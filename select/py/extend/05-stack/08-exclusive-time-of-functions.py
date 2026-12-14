# LC 636 Exclusive Time of Functions (Medium) — simulate the call stack
# logs "id:start:t" / "id:end:t" in time order, 1 CPU; end at t covers whole unit t
# return each fn's time without the calls it makes
#
# clarify:
# logs sorted, well formed -> assume yes
# recursion (same id nested) -> ok, the stack handles it
# end inclusive -> + 1 on end
# ids -> 0..n-1


# core idea: stack top = fn running now; each log credits the slice since prev_time to it
# T: O(total log len), S: O(n + depth)
def exclusive_time(n, logs):
    result = [0] * n
    # ids of fns started, not ended; top is running
    running = []
    # start of the slice not credited yet
    prev_time = 0
    for log in logs:
        fields = log.split(":")
        fn_id = int(fields[0])
        kind = fields[1]
        time = int(fields[2])

        if kind == "start":
            # caller ran until now, then paused
            if running:
                result[running[-1]] += time - prev_time
            running.append(fn_id)
            prev_time = time
        else:
            # + 1: end timestamp = end of unit `time`
            result[running[-1]] += time - prev_time + 1
            running.pop()
            prev_time = time + 1
    return result


# ==================== follow-up 1 ====================
# eval nested call add(1, sub(2, 3)) -> frame per open call (name, args); ')' pops it

# add / sub / mul with two args, non-negative int literals, well formed
# T: O(n), S: O(depth)
def eval_call(expr):
    # one frame per open call: [name, args]
    frames = []
    name = ""
    num = 0
    has_num = False
    result = 0
    for c in expr:
        if c >= "a" and c <= "z":
            name += c
        elif c >= "0" and c <= "9":
            num = num * 10 + int(c)
            has_num = True
        elif c == "(":
            frames.append([name, []])
            name = ""
        elif c == "," or c == ")":
            if has_num:
                frames[-1][1].append(num)
                num = 0
                has_num = False
            if c == ")":
                op, args = frames.pop()
                if op == "add":
                    result = args[0] + args[1]
                elif op == "sub":
                    result = args[0] - args[1]
                else:
                    result = args[0] * args[1]
                # the value of this call is an arg of the caller
                if frames:
                    frames[-1][1].append(result)
    # a bare number has no call around it
    if has_num:
        return num
    return result


# ==================== follow-up 3 ====================
# inclusive time (with callees) -> stack of (id, start); on end add t - start + 1

# recursion: only the outermost call of an id adds, so no unit is counted twice
# T: O(total log len), S: O(n + depth)
def inclusive_time(n, logs):
    result = [0] * n
    # (id, start time) of open calls
    running = []
    # open_cnt[id] = num of open calls of id
    open_cnt = [0] * n
    for log in logs:
        fields = log.split(":")
        fn_id = int(fields[0])
        time = int(fields[2])
        if fields[1] == "start":
            running.append((fn_id, time))
            open_cnt[fn_id] += 1
        else:
            start = running.pop()[1]
            open_cnt[fn_id] -= 1
            if open_cnt[fn_id] == 0:
                result[fn_id] += time - start + 1
    return result


# ==================== follow-up 4 ====================
# unmatched start / end -> end id != top, end on empty stack, or non-empty at finish

# T: O(total log len), S: O(depth)
def is_well_formed(logs):
    running = []
    for log in logs:
        fields = log.split(":")
        fn_id = int(fields[0])
        if fields[1] == "start":
            running.append(fn_id)
        else:
            if not running or running[-1] != fn_id:
                return False
            running.pop()
    return len(running) == 0


# ==================== follow-up 5 ====================
# multi-thread logs "thread:id:start:t" -> one stack + prev_time per thread (dict)

# each thread has its own CPU; T: O(total log len), S: O(n + total depth)
def exclusive_time_threads(n, logs):
    result = [0] * n
    # stacks[thread] = ids of open calls on that thread
    stacks = {}
    # prev_times[thread] = start of the slice not credited yet
    prev_times = {}
    for log in logs:
        fields = log.split(":")
        thread = int(fields[0])
        fn_id = int(fields[1])
        kind = fields[2]
        time = int(fields[3])
        if thread not in stacks:
            stacks[thread] = []
            prev_times[thread] = 0
        running = stacks[thread]

        if kind == "start":
            if running:
                result[running[-1]] += time - prev_times[thread]
            running.append(fn_id)
            prev_times[thread] = time
        else:
            result[running[-1]] += time - prev_times[thread] + 1
            running.pop()
            prev_times[thread] = time + 1
    return result


# ==================== tests ====================


def test(label, n, logs, want):
    ok = exclusive_time(n, logs) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("nested-call", 2,
         ["0:start:10", "1:start:12", "1:end:20", "0:end:25"], [7, 9])
    test("recursion", 1, ["0:start:0", "0:start:1", "0:end:2", "0:end:3"], [4])
    test("two-children", 3,
         ["0:start:0", "1:start:1", "1:end:1", "2:start:2", "2:end:3", "0:end:4"],
         [2, 1, 2])


main()

# follow-up:
# 1. eval nested call add(1, sub(2, 3)) -> frame per open call (name, args); ')' pops it
# 2. recursion -> explicit stack -> push (node, next child pos), loop until empty
# 3. inclusive time (with callees) -> stack of (id, start); on end add t - start + 1
# 4. unmatched start / end -> end id != top, end on empty stack, or non-empty at finish
# 5. multi-thread logs "thread:id:start:t" -> one stack + prev_time per thread (dict)
