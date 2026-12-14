// 02 · Rule-Based Rate Limiter (Cloudflare onsite, reported three times)
// 1point3acres 2025-09 and 2026-01: rules filter on request fields (first / last name,
// ip, country) with a limit per window; output whether each request is blocked.
// LeetCode 2024-07: isRateLimited(ip, method, path, userId, tenantId), completed for
// four cases in turn: global, per path, per user + path, per user + path + tenant.
// One structure covers both: a rule has filters (exact values that must match) and key
// fields (requests with the same values there share a counter)
//
// clarify:
// window -> a past time t still counts if now - t <= window
// a blocked request -> not recorded, so it does not extend the block
// several rules match -> blocked if any of them is full

package main

import (
	"fmt"
	"strconv"
	"strings"
)

type Rule struct {
	// field -> value the request must have; empty matches every request
	Filters map[string]string
	// fields whose values pick the counter; empty = one counter for the rule
	KeyFields []string
	Limit     int
	Window    int
}

// counterKey names one counter: a rule and the values of its key fields
type counterKey struct {
	rule   int
	values string
}

// core idea: a slice of accepted times per counter; check every matching counter
// first, then record in all of them
// T: O(R * F) per request plus amortized eviction, S: O(sum of limits per key)
type Limiter struct {
	rules []Rule
	// history[counter] = accepted times, oldest first
	history map[counterKey][]int
}

func NewLimiter(rules []Rule) *Limiter {
	return &Limiter{rules: rules, history: map[counterKey][]int{}}
}

func matches(filters map[string]string, req map[string]string) bool {
	for field, want := range filters {
		if value, ok := req[field]; !ok || value != want {
			return false
		}
	}
	return true
}

func (l *Limiter) IsRateLimited(req map[string]string, now int) bool {
	var keys []counterKey
	for idx, rule := range l.rules {
		if !matches(rule.Filters, req) {
			continue
		}
		var values []string
		for _, field := range rule.KeyFields {
			value := req[field]
			values = append(values, strconv.Itoa(len(value))+":"+value)
		}
		keys = append(keys, counterKey{idx, strings.Join(values, "|")})
	}

	// pass 1: drop expired times; blocked if any matching counter is full
	for _, key := range keys {
		rule := l.rules[key.rule]
		times := l.history[key]
		for len(times) > 0 && now-times[0] > rule.Window {
			times = times[1:]
		}
		l.history[key] = times
		if len(times) >= rule.Limit {
			return true
		}
	}

	// pass 2: every counter has room, record the request in all of them
	for _, key := range keys {
		l.history[key] = append(l.history[key], now)
	}
	return false
}

func check(label string, ok bool) {
	if ok {
		fmt.Println(label, "PASS")
	} else {
		fmt.Println(label, "FAIL")
	}
}

type Req = map[string]string

func run(rules []Rule, reqs []Req, times []int) []bool {
	l := NewLimiter(rules)
	var out []bool
	for i := range reqs {
		out = append(out, l.IsRateLimited(reqs[i], times[i]))
	}
	return out
}

func same(a, b []bool) bool {
	return fmt.Sprint(a) == fmt.Sprint(b)
}

func test(label string, rules []Rule, reqs []Req, times []int, want []bool) {
	check(label, same(run(rules, reqs, times), want))
}

func main() {
	alice := Req{"user": "alice", "path": "/login", "tenant": "t1"}
	aliceHome := Req{"user": "alice", "path": "/home", "tenant": "t1"}
	bob := Req{"user": "bob", "path": "/login", "tenant": "t1"}

	global := []Rule{{Limit: 2, Window: 60}}
	test("global", global, []Req{alice, bob, aliceHome}, []int{0, 1, 2},
		[]bool{false, false, true})

	perPath := []Rule{{KeyFields: []string{"path"}, Limit: 1, Window: 60}}
	test("per-path", perPath, []Req{alice, aliceHome, bob}, []int{0, 1, 2},
		[]bool{false, false, true})

	userPath := []Rule{{KeyFields: []string{"user", "path"}, Limit: 1, Window: 60}}
	test("user-and-path", userPath, []Req{alice, bob, alice}, []int{0, 1, 2},
		[]bool{false, false, true})

	login := []Rule{{Filters: map[string]string{"path": "/login"}, Limit: 1, Window: 60}}
	test("filter-only-matching", login, []Req{aliceHome, alice, bob}, []int{0, 1, 2},
		[]bool{false, false, true})

	test("window-expires", global, []Req{alice, alice, alice, alice}, []int{0, 1, 60, 61},
		[]bool{false, false, true, false})

	test("key-separator", userPath,
		[]Req{{"user": "a|b", "path": "c"}, {"user": "a", "path": "b|c"}},
		[]int{0, 0}, []bool{false, false})

	two := []Rule{{Limit: 2, Window: 60}, {KeyFields: []string{"user"}, Limit: 1, Window: 60}}
	test("blocked-not-recorded", two, []Req{alice, alice, bob, bob}, []int{0, 1, 2, 3},
		[]bool{false, true, false, true})
}
