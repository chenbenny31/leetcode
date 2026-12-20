// 06 · Rule-Based Rate Limiter (Cloudflare pairing, fixed-window practice)
// Allow returns true if every matching rule has room. Filter on first name,
// last name, IP and country. Count all matches together or separately per IP.
//
// clarify:
// filters -> all nonempty fields must match, allow if none match
// time -> nonnegative seconds, nondecreasing in lock order, windows [kW, (k+1)W)
// IP -> present and normalized when grouping by IP
// rejection -> charge none of the rules, even if an earlier one had room
// static rules -> a zero limit blocks all matches, invalid configuration panics

package main

import (
	"fmt"
	"sync"
)

type Request struct {
	First, Last, IP, Country string
	Tenant, User, Path       string
}

type Rule struct {
	// Empty filters are wildcards. Index in the immutable slice = rule ID.
	First, Last, IP, Country string
	ByIP                     bool
	Limit, Window            int64
}

func (r Rule) matches(q Request) bool {
	return (r.First == "" || r.First == q.First) &&
		(r.Last == "" || r.Last == q.Last) &&
		(r.IP == "" || r.IP == q.IP) &&
		(r.Country == "" || r.Country == q.Country)
}

type bucket struct {
	rule int
	ip   string
}

// epoch = now / window, used counts only accepted requests in that epoch.
type counter struct{ epoch, used int64 }

// core idea: stage the next count per matched bucket, then commit all under one lock.
// T: O(R) average per call, S: O(M) pending changes, O(K) buckets including idle keys.
type Limiter struct {
	mu     sync.Mutex
	rules  []Rule
	counts map[bucket]counter
}

func NewLimiter(rules []Rule) *Limiter {
	for _, r := range rules {
		if r.Limit < 0 || r.Window <= 0 {
			panic("invalid static rule")
		}
	}
	return &Limiter{rules: append([]Rule(nil), rules...), counts: make(map[bucket]counter)}
}

// Allow expects nonnegative seconds, nondecreasing in processing order.
func (l *Limiter) Allow(q Request, now int64) bool {
	l.mu.Lock()
	defer l.mu.Unlock()

	type change struct {
		k bucket
		c counter
	}
	var pending []change
	for i, r := range l.rules {
		if !r.matches(q) {
			continue
		}
		k := bucket{rule: i}
		if r.ByIP {
			k.ip = q.IP
		}
		c := l.counts[k]
		epoch := now / r.Window
		if c.epoch != epoch {
			c = counter{epoch: epoch}
		}
		if c.used >= r.Limit {
			return false
		}
		c.used++
		pending = append(pending, change{k, c})
	}
	for _, p := range pending {
		l.counts[p.k] = p.c
	}
	return true
}

func check(label string, ok bool) {
	if ok {
		fmt.Println(label, "PASS")
	} else {
		fmt.Println(label, "FAIL")
	}
}

func main() {
	l := NewLimiter([]Rule{
		{Country: "US", Limit: 2, Window: 10},
		{First: "Ben", Country: "US", ByIP: true, Limit: 1, Window: 10},
	})
	q := Request{First: "Ben", IP: "a", Country: "US"}
	check("both-match", l.Allow(q, 0))
	check("ip-full", !l.Allow(q, 1))
	q.IP = "b"
	check("shared-quota-left", l.Allow(q, 2))
	check("next-window", l.Allow(q, 10))
}
