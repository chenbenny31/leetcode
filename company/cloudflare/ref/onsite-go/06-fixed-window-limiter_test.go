// go test -race -count=3 06-fixed-window-limiter.go 06-fixed-window-limiter_test.go
package main

import (
	"sync"
	"testing"
)

func TestRules(t *testing.T) {
	l := NewLimiter([]Rule{
		{Country: "US", Limit: 2, Window: 10},
		{First: "Ben", Country: "US", ByIP: true, Limit: 1, Window: 10},
	})
	cases := []struct {
		now                int64
		first, country, ip string
		want               bool
	}{
		{0, "Ben", "CA", "a", true}, // no match
		{0, "Ben", "US", "a", true},
		{1, "Ben", "US", "a", false}, // cannot consume the shared quota
		{2, "Ben", "US", "b", true},  // different IP, second US request
		{9, "Amy", "US", "c", false},
		{10, "Ben", "US", "a", true},
		{10, "Amy", "US", "a", true}, // second rule requires BOTH fields
	}
	for i, c := range cases {
		q := Request{First: c.first, Country: c.country, IP: c.ip}
		if got := l.Allow(q, c.now); got != c.want {
			t.Fatalf("case %d: got %t, want %t", i, got, c.want)
		}
	}
}

func TestConcurrentLimit(t *testing.T) {
	l := NewLimiter([]Rule{{Limit: 7, Window: 10}})
	var wg sync.WaitGroup
	ok := make(chan struct{}, 100)
	for i := 0; i < 100; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			if l.Allow(Request{}, 0) {
				ok <- struct{}{}
			}
		}()
	}
	wg.Wait()
	if len(ok) != 7 {
		t.Fatalf("allowed %d, want 7", len(ok))
	}
}

func TestIndependentRules(t *testing.T) {
	l := NewLimiter([]Rule{
		{Limit: 2, Window: 20},
		{Last: "Li", IP: "a", Limit: 1, Window: 10},
	})
	q := Request{Last: "Li", IP: "a"}
	if !l.Allow(q, 9) || !l.Allow(q, 10) || l.Allow(q, 19) {
		t.Fatal("only the shorter window resets at 10")
	}
	q.IP = "b"
	if !l.Allow(q, 20) || !l.Allow(q, 20) || l.Allow(q, 20) {
		t.Fatal("the global limit still applies to a different IP")
	}
}

func TestZeroLimit(t *testing.T) {
	rules := []Rule{{Last: "Li", IP: "a", Limit: 0, Window: 10}}
	l := NewLimiter(rules)
	rules[0].Limit = 1
	if l.Allow(Request{Last: "Li", IP: "a"}, 0) {
		t.Fatal("caller changed the static rule")
	}
	if !l.Allow(Request{Last: "Wu", IP: "a"}, 0) {
		t.Fatal("last name must match")
	}
}

func TestInvalidRules(t *testing.T) {
	for _, rule := range []Rule{{Limit: -1, Window: 1}, {Window: 0}} {
		func() {
			defer func() {
				if recover() == nil {
					t.Errorf("expected panic for %+v", rule)
				}
			}()
			NewLimiter([]Rule{rule})
		}()
	}
}
