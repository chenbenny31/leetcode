# 03 · Rule-Based Rate Limiter (Cloudflare onsite, reported three times, Medium)
# 1point3acres 2025-09 and 2026-01: rules filter on fields (first / last name, ip,
# country) and the output is whether each request is blocked. This version below;
# the LeetCode 2024-07 version is at the end of the file
# a request is a dict of fields (ip, method, path, user_id, tenant_id) plus a timestamp
# in seconds, nondecreasing. A rule has filters {field: value} on any subset of the
# fields (all must match; none = every request), a limit and a window in seconds.
# allow(fields, now) is False if any matching rule already holds limit requests inside
# its window, and then no rule records the request; otherwise every matching rule
# records it (the report calls the function isRateLimited: that is not allow)
#
# clarify:
# window edges -> inclusive: a past t counts if now - t <= window
# a blocked request -> not recorded anywhere, so it does not extend the block
# several rules match -> all must have room (all or none)
# a filter -> one exact value (ip == "1.2.3.4")

from collections import defaultdict, deque


def matches(filters, fields):
    for name in filters:
        if name not in fields or fields[name] != filters[name]:
            return False
    return True


# core idea: a queue of accepted timestamps per rule; check all matched, then record
# T: O(R * F) to match + amortized O(matched) eviction, S: O(sum of limits)
class RateLimiter:
    def __init__(self, rules):
        # each rule is (filters, limit, window)
        self.rules = rules
        # history[rule_id] = accepted timestamps that matched rules[rule_id], oldest first
        self.history = [deque() for _ in rules]

    def allow(self, fields, now):
        matched = []
        for rule_id in range(len(self.rules)):
            if matches(self.rules[rule_id][0], fields):
                matched.append(rule_id)

        # pass 1: drop expired timestamps; block if any matched rule is full
        for rule_id in matched:
            limit = self.rules[rule_id][1]
            window = self.rules[rule_id][2]
            times = self.history[rule_id]
            while times and now - times[0] > window:
                times.popleft()
            if len(times) >= limit:
                return False

        # pass 2: every matched rule has room, so record the request in all of them
        for rule_id in matched:
            self.history[rule_id].append(now)
        return True


# ==================== follow-up 1 ====================
# O(1) memory per rule -> two fixed-window counts, weight the previous one by overlap

# approximate count over the last window seconds: the cur fixed window's count plus
# the prev one's count times the part of it still inside the sliding window
class WindowCounter:
    def __init__(self, window):
        self.window = window
        # start of the cur fixed window (a multiple of window)
        self.start = 0
        # requests in the cur fixed window / in the one before it
        self.cur_count = 0
        self.prev_count = 0

    # moves to the fixed window that holds now
    def roll(self, now):
        start = now - now % self.window
        if start == self.start:
            return
        if start == self.start + self.window:
            self.prev_count = self.cur_count
        else:
            self.prev_count = 0
        self.cur_count = 0
        self.start = start

    def estimate(self, now):
        self.roll(now)
        # part of the prev fixed window still inside (now - window, now]
        overlap = self.window - (now - self.start)
        return self.prev_count * overlap / self.window + self.cur_count

    def add(self):
        self.cur_count += 1


# allow() as above, with one WindowCounter per rule instead of a deque of timestamps
# T: O(R * F) per call, S: O(R)
class ApproxRateLimiter:
    def __init__(self, rules):
        self.rules = rules
        # counters[rule_id] = approximate request counter of rules[rule_id]
        self.counters = []
        for rule in rules:
            self.counters.append(WindowCounter(rule[2]))

    def allow(self, fields, now):
        matched = []
        for rule_id in range(len(self.rules)):
            if matches(self.rules[rule_id][0], fields):
                matched.append(rule_id)
        for rule_id in matched:
            if self.counters[rule_id].estimate(now) >= self.rules[rule_id][1]:
                return False
        for rule_id in matched:
            self.counters[rule_id].add()
        return True


# ==================== the LeetCode 2024-07 version ====================
# isRateLimited(ip, method, path, user_id, tenant_id) was completed for four cases in
# turn: a global count, a limit per path, per user + path, per user + path + tenant.
# Each case is a rule (key fields, limit, window): requests with the same values in
# those fields share one counter, and key fields () is the global count

# T: O(R * K) per call, S: O(sum of limits over the keys in use)
class KeyedLimiter:
    def __init__(self, rules):
        # each rule is (key_fields, limit, window), e.g. (("user_id", "path"), 5, 60)
        self.rules = rules
        # history[(rule id, values of its key fields)] = accepted times, oldest first
        self.history = defaultdict(deque)

    def is_rate_limited(self, fields, now):
        keys = []
        for rule_id in range(len(self.rules)):
            values = []
            for name in self.rules[rule_id][0]:
                values.append(fields[name])
            keys.append((rule_id, tuple(values)))

        for key in keys:
            limit = self.rules[key[0]][1]
            window = self.rules[key[0]][2]
            times = self.history[key]
            while times and now - times[0] > window:
                times.popleft()
            if len(times) >= limit:
                return True

        for key in keys:
            self.history[key].append(now)
        return False


# ==================== tests ====================


def req(ip, method, user_id):
    return {"ip": ip, "method": method, "user_id": user_id}


def test(label, rules, calls, want):
    limiter = RateLimiter(rules)
    got = []
    for fields, now in calls:
        got.append(limiter.allow(fields, now))
    print(label, "PASS" if got == want else "FAIL")


def main():
    by_ip = ({"ip": "1.2.3.4"}, 2, 60)
    by_user = ({"user_id": "alice"}, 1, 60)
    everyone = ({}, 2, 60)
    post_by_ip = ({"ip": "1.2.3.4", "method": "POST"}, 1, 60)
    alice = req("1.2.3.4", "GET", "alice")
    bob = req("1.2.3.4", "GET", "bob")

    test("no-rules", [], [(alice, 0)], [True])
    test("limit", [by_ip], [(alice, 0), (alice, 1), (alice, 2)], [True, True, False])
    test("window-inclusive", [by_user], [(alice, 0), (alice, 60), (alice, 61)],
         [True, False, True])
    test("other-value-not-matched", [by_user], [(alice, 0), (bob, 0)], [True, True])
    carol = req("9.9.9.9", "GET", "carol")
    test("global-rule", [everyone], [(alice, 0), (bob, 0), (carol, 0)],
         [True, True, False])
    test("all-filters-must-match", [post_by_ip],
         [(req("1.2.3.4", "POST", "alice"), 0), (alice, 1),
          (req("1.2.3.4", "POST", "alice"), 2)],
         [True, True, False])
    test("blocked-not-recorded", [by_ip, by_user],
         [(alice, 0), (alice, 1), (bob, 2), (bob, 3)], [True, False, True, False])


main()
