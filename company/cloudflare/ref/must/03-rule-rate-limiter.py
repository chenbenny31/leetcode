# 03 · Rule-Based Rate Limiter (Cloudflare onsite, reported twice, Medium)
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
# a filter -> one exact value (ip == "1.2.3.4"); "per distinct ip" is follow-up 2

import threading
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
        # history[idx] = accepted timestamps that matched rule idx, oldest first
        self.history = [deque() for _ in rules]

    def allow(self, fields, now):
        matched = []
        for idx in range(len(self.rules)):
            if matches(self.rules[idx][0], fields):
                matched.append(idx)

        # pass 1: drop expired timestamps; block if any matched rule is full
        for idx in matched:
            limit = self.rules[idx][1]
            window = self.rules[idx][2]
            times = self.history[idx]
            while times and now - times[0] > window:
                times.popleft()
            if len(times) >= limit:
                return False

        # pass 2: every matched rule has room, so record the request in all of them
        for idx in matched:
            self.history[idx].append(now)
        return True


# ==================== follow-up 1 ====================
# many rules -> index rules by one of their (field, value) filters; scan only those

# index[(field, value)] = idxs of the rules listed under that filter; a rule is listed
# under one of its filters only; always = idxs of the rules with no filter
def build_index(rules):
    index = defaultdict(list)
    always = []
    for idx in range(len(rules)):
        filters = rules[idx][0]
        if not filters:
            always.append(idx)
            continue
        # any one filter works; a rare one (user_id, not method) keeps the lists short
        name = list(filters)[0]
        index[(name, filters[name])].append(idx)
    return index, always


# replaces the first loop of allow(): only rules listed under one of this request's
# (field, value) pairs can match, and matches() confirms the rest of their filters
def matched_rules(rules, index, always, fields):
    matched = list(always)
    for name in fields:
        for idx in index.get((name, fields[name]), []):
            if matches(rules[idx][0], fields):
                matched.append(idx)
    return matched


# ==================== follow-up 2 ====================
# per distinct value ("each ip 2 per 60 s") -> history keyed by (rule idx, the value)

# a rule may name a field in `per`: "each ip 2 per 60 s" = ({}, 2, 60, "ip"), and every
# ip value gets its own history; per = None is the plain rule
class PerValueLimiter:
    def __init__(self, rules):
        # each rule is (filters, limit, window, per)
        self.rules = rules
        # history[(rule idx, value of the per field)] = accepted timestamps, oldest first
        self.history = defaultdict(deque)

    def allow(self, fields, now):
        keys = []
        for idx in range(len(self.rules)):
            filters, limit, window, per = self.rules[idx]
            if not matches(filters, fields):
                continue
            if per is None:
                keys.append((idx, None))
            elif per in fields:
                keys.append((idx, fields[per]))

        for key in keys:
            limit = self.rules[key[0]][1]
            window = self.rules[key[0]][2]
            times = self.history[key]
            while times and now - times[0] > window:
                times.popleft()
            if len(times) >= limit:
                return False

        for key in keys:
            self.history[key].append(now)
        return True


# ==================== follow-up 3 ====================
# memory O(limit) per rule -> two fixed-window counters, weight the previous one

# approx num of requests in the last `window` seconds, in O(1) memory
class WindowCounter:
    def __init__(self, window):
        self.window = window
        # start of the cur fixed window (a multiple of window)
        self.start = 0
        # requests in the cur fixed window / in the one before it
        self.cur = 0
        self.prev = 0

    def roll(self, now):
        start = now - now % self.window
        if start == self.start:
            return
        if start == self.start + self.window:
            self.prev = self.cur
        else:
            # a whole window passed with no request
            self.prev = 0
        self.cur = 0
        self.start = start

    # the prev window counts by the share of it still inside the sliding window
    def estimate(self, now):
        self.roll(now)
        overlap = self.window - (now - self.start)
        return self.prev * overlap / self.window + self.cur

    def add(self):
        self.cur += 1


# allow() with a WindowCounter per rule instead of a deque; the count is an estimate
class CounterRateLimiter:
    def __init__(self, rules):
        # each rule is (filters, limit, window)
        self.rules = rules
        # counters[idx] = request counter of rule idx
        self.counters = []
        for rule in rules:
            self.counters.append(WindowCounter(rule[2]))

    def allow(self, fields, now):
        matched = []
        for idx in range(len(self.rules)):
            if matches(self.rules[idx][0], fields):
                matched.append(idx)
        for idx in matched:
            if self.counters[idx].estimate(now) >= self.rules[idx][1]:
                return False
        for idx in matched:
            self.counters[idx].add()
        return True


# ==================== follow-up 4 ====================
# several threads -> one lock around both passes (check + record must be atomic)

# check and record in one critical section; split, two threads could both see room
class ThreadSafeRateLimiter(RateLimiter):
    def __init__(self, rules):
        super().__init__(rules)
        self.lock = threading.Lock()

    def allow(self, fields, now):
        with self.lock:
            return super().allow(fields, now)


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

# follow-up:
# 1. many rules -> index rules by one of their (field, value) filters; scan only those
# 2. per distinct value ("each ip 2 per 60 s") -> history keyed by (rule idx, the value)
# 3. memory O(limit) per rule -> two fixed-window counters, weight the previous one
# 4. several threads -> one lock around both passes (check + record must be atomic)
# 5. many edges, one limit -> a shared store (one atomic script), or per-edge limits
