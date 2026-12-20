// 07 · Route Cooldown (Argo practice, self-designed)
// Choose the first eligible route in preference order. A failure disables
// the (origin, route) pair for 30 seconds. Success restores it immediately.
//
// clarify:
// time -> nonnegative seconds, nondecreasing per pair, single-threaded
// new failure -> restart the cooldown, eligible at exactly failure time + 30
// empty or all cooling -> return "", false

package main

import "fmt"

type path struct {
	origin, route string
}

// core idea: store the next eligible second per pair and scan candidates in order.
// T: O(1) average Record, O(k) Choose, S: O(pairs retained)
type Selector struct {
	retryAt map[path]int
}

func NewSelector() *Selector {
	return &Selector{retryAt: make(map[path]int)}
}

func (s *Selector) Record(origin, route string, ok bool, now int) {
	key := path{origin, route}
	if ok {
		delete(s.retryAt, key)
		return
	}
	s.retryAt[key] = now + 30
}

func (s *Selector) Choose(origin string, candidates []string, now int) (string, bool) {
	for _, route := range candidates {
		if now >= s.retryAt[path{origin, route}] {
			return route, true
		}
	}
	return "", false
}

func check(label string, ok bool) {
	if ok {
		fmt.Println(label, "PASS")
	} else {
		fmt.Println(label, "FAIL")
	}
}

func main() {
	s := NewSelector()
	test := func(label, origin string, routes []string, now int, want string, found bool) {
		got, ok := s.Choose(origin, routes, now)
		check(label, ok == found && got == want)
	}

	routes := []string{"A", "B"}
	test("first-choice", "x", []string{"B", "A"}, 0, "B", true)
	test("empty", "x", nil, 0, "", false)
	s.Record("x", "A", false, 0)
	test("fallback", "x", routes, 29, "B", true)
	test("other-origin", "y", routes, 29, "A", true)
	test("at-expiry", "x", routes, 30, "A", true)

	s = NewSelector()
	s.Record("x", "A", false, 0)
	s.Record("x", "B", false, 0)
	test("none-left", "x", routes, 1, "", false)
	s.Record("x", "A", false, 10)
	test("extend", "x", routes, 35, "B", true)
	test("extended-expiry", "x", routes, 40, "A", true)

	s = NewSelector()
	s.Record("x", "A", false, 0)
	s.Record("x", "A", true, 8)
	test("early-success", "x", routes, 9, "A", true)
}

// follow-up:
// 1. one probe at expiry -> reserve a timed permit under lock, check version on return
// 2. idle keys -> sweep expired pairs periodically
