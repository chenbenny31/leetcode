// 03 · Rule-Based Rate Limiter (Cloudflare onsite, reported twice, Medium)
// a request has fields (ip, method, path, userId, tenantId) and a timestamp in seconds,
// nondecreasing. A rule has filters {field -> value} on any subset of the fields (all
// must match; none = every request), a limit and a window in seconds. Allow(request)
// is false if any matching rule already holds limit requests inside its window, and
// then no rule records the request; otherwise every matching rule records it
// (the report calls the function isRateLimited: that is !Allow)
//
// clarify:
// window edges -> inclusive: a past t counts if now - t <= window
// a blocked request -> not recorded anywhere, so it does not extend the block
// several rules match -> all must have room (all or none)
// a filter -> one exact value ("ip" == "1.2.3.4"); "per distinct ip" is follow-up 2

package main

import "fmt"

type Request struct {
	// field name -> value
	fields    map[string]string
	timestamp int
}

type Rule struct {
	// field name -> required value; empty = matches every request
	filters map[string]string
	limit   int
	window  int
}

// core idea: a queue of accepted timestamps per rule; check all matched, then record
// T: O(R * F) to match + amortized O(matched) eviction, S: O(sum of limits)
type RateLimiter struct {
	rules []Rule
	// history[id] = accepted timestamps that matched rule id, oldest first
	history [][]int
}

func NewRateLimiter(rules []Rule) *RateLimiter {
	return &RateLimiter{rules: rules, history: make([][]int, len(rules))}
}

func matches(rule Rule, req Request) bool {
	for field, want := range rule.filters {
		got, ok := req.fields[field]
		if !ok || got != want {
			return false
		}
	}
	return true
}

func (l *RateLimiter) Allow(req Request) bool {
	now := req.timestamp
	matched := []int{}
	for id := 0; id < len(l.rules); id++ {
		if matches(l.rules[id], req) {
			matched = append(matched, id)
		}
	}

	// pass 1: drop expired timestamps; block if any matched rule is full
	for _, id := range matched {
		times := l.history[id]
		for len(times) > 0 && now-times[0] > l.rules[id].window {
			times = times[1:]
		}
		// times is a new slice header, so store it back
		l.history[id] = times
		if len(times) >= l.rules[id].limit {
			return false
		}
	}

	// pass 2: every matched rule has room, so record the request in all of them
	for _, id := range matched {
		l.history[id] = append(l.history[id], now)
	}
	return true
}

func req(ip string, method string, userId string, t int) Request {
	fields := map[string]string{"ip": ip, "method": method, "userId": userId}
	return Request{fields, t}
}

func test(label string, rules []Rule, requests []Request, want []bool) {
	limiter := NewRateLimiter(rules)
	got := []bool{}
	for _, r := range requests {
		got = append(got, limiter.Allow(r))
	}
	if fmt.Sprint(got) == fmt.Sprint(want) {
		fmt.Println(label, "PASS")
	} else {
		fmt.Println(label, "FAIL")
	}
}

func main() {
	byIp := Rule{map[string]string{"ip": "1.2.3.4"}, 2, 60}
	byUser := Rule{map[string]string{"userId": "alice"}, 1, 60}
	global := Rule{map[string]string{}, 2, 60}
	postByIp := Rule{map[string]string{"ip": "1.2.3.4", "method": "POST"}, 1, 60}

	test("no-rules", []Rule{}, []Request{req("1.2.3.4", "GET", "alice", 0)}, []bool{true})
	test("limit", []Rule{byIp},
		[]Request{req("1.2.3.4", "GET", "alice", 0), req("1.2.3.4", "GET", "alice", 1),
			req("1.2.3.4", "GET", "alice", 2)},
		[]bool{true, true, false})
	test("window-inclusive", []Rule{byUser},
		[]Request{req("1.2.3.4", "GET", "alice", 0), req("1.2.3.4", "GET", "alice", 60),
			req("1.2.3.4", "GET", "alice", 61)},
		[]bool{true, false, true})
	test("other-value-not-matched", []Rule{byUser},
		[]Request{req("1.2.3.4", "GET", "alice", 0), req("1.2.3.4", "GET", "bob", 0)},
		[]bool{true, true})
	test("global-rule", []Rule{global},
		[]Request{req("1.2.3.4", "GET", "alice", 0), req("5.6.7.8", "GET", "bob", 0),
			req("9.9.9.9", "GET", "carol", 0)},
		[]bool{true, true, false})
	test("all-filters-must-match", []Rule{postByIp},
		[]Request{req("1.2.3.4", "POST", "alice", 0), req("1.2.3.4", "GET", "alice", 1),
			req("1.2.3.4", "POST", "alice", 2)},
		[]bool{true, true, false})
	test("blocked-not-recorded", []Rule{byIp, byUser},
		[]Request{req("1.2.3.4", "GET", "alice", 0), req("1.2.3.4", "GET", "alice", 1),
			req("1.2.3.4", "GET", "bob", 2), req("1.2.3.4", "GET", "bob", 3)},
		[]bool{true, false, true, false})
}

// follow-up:
// 1. many rules -> index rules by one of their (field, value) filters; scan only those
// 2. per distinct value ("each ip 2 per 60 s") -> history keyed by rule id + the value
// 3. memory O(limit) per rule -> two fixed-window counters, weight the previous one
// 4. several goroutines -> one sync.Mutex around both passes (check + record is atomic)
// 5. many edges, one limit -> a shared store (one atomic script), or per-edge limits
