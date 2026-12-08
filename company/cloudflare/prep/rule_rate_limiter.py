"""
clarify:
    window edges is inclusive, now - t <= window
    blocked req -> not recorded
    multi rules match -> all have room
    filter -> one exact value
"""

from collections import defaultdict, deque

def match(filters, fields):
    for name in filters:
        if name not in fields or fields[name] != filters[name]:
            return False
    return True

# queue of accepted ts per rule; check all matched then record
class RateLimiter:
    def __init__(self, rules):
        self.rules = rules  # [(filters, limit, window),]
        self.history = [deque() for _ in rules]  # history[rule_id] = ts of rule_id

    def allow(self, fields, now):
        matched = []
        for rule_id in range(len(self.rules)):
            if match(self.rules[rule_id][0], fields):
                matched.append(rule_id)

        # pass 1: drop expired ts, block if any matched full is full
        for rule_id in matched:
            limit = self.rules[rule_id][1]
            window = self.rules[rule_id][2]
            timestamps = self.history[rule_id]
            while timestamps and now - timestamps[0] > window:
                timestamps.popleft()
            if len(timestamps) >= limit:
                return False

        # pass 2: every matched rule has room, record the req in all
        for rule_id in matched:
            self.history[rule_id].append(now)
        return True

# (rule_id, tuple(vals)) as history key
class KeyedLimiter:
    def __init__(self, rules):
        self.rules = rules  # [(key_fields, limit, window),] e.g. (("user_id", "path"), 5, 60)
        self.history = defaultdict(deque)  # history[(rule_id, vals)] = timestamps

    def is_rate_limited(self, fields, now):
        keys = []
        for rule_id in range(len(rules)):
            values = []
            for name in self.rules[rule_id][0]:
                values.append(fileds[name])
            keys.append((rule_id, tuple(values)))

        for key in keys:
            limits = self.rules[key[0]][1]
            window = self.rules[key[0]][2]
            timestamps = self.history[key]
            while timestamps and now - timestamps[0] > window:
                times.popleft()
            if len(timestamps) >= limit:
                return True

        for key in keys:
            self.history[key].append(now)
        return False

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


