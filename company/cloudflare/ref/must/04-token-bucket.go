// 04 · Token Bucket Rate Limiter (Cloudflare, reported, Medium) — map + lazy refill
// each client has a bucket of capacity burst (starts full), refilled by rate tokens per
// second. Times are whole seconds, nondecreasing. Allow(client, t) refills the bucket
// for the time passed, then takes one token if there is one
//
// clarify:
// a new client -> starts with a full bucket
// refill -> capped at burst; idle time does not pile up tokens
// time -> whole seconds, nondecreasing (ask about milliseconds)
// clients -> independent buckets

package main

import "fmt"

type bucket struct {
	// tokens left
	tokens int
	// time of the last refill
	last int
}

// core idea: no timer; on each request add (t - last) * rate tokens, capped at burst
// T: O(1) per request, S: O(clients)
type TokenLimiter struct {
	// bucket capacity
	burst int
	// tokens added per second
	rate int
	// buckets[client] = that client's bucket
	buckets map[string]*bucket
}

func NewTokenLimiter(burst int, rate int) *TokenLimiter {
	return &TokenLimiter{burst: burst, rate: rate, buckets: map[string]*bucket{}}
}

func (l *TokenLimiter) Allow(client string, t int) bool {
	b, ok := l.buckets[client]
	if !ok {
		b = &bucket{tokens: l.burst, last: t}
		l.buckets[client] = b
	}
	b.tokens += (t - b.last) * l.rate
	if b.tokens > l.burst {
		b.tokens = l.burst
	}
	b.last = t
	if b.tokens == 0 {
		return false
	}
	b.tokens--
	return true
}

type call struct {
	client string
	t      int
}

func test(label string, burst int, rate int, calls []call, want []bool) {
	limiter := NewTokenLimiter(burst, rate)
	got := []bool{}
	for _, c := range calls {
		got = append(got, limiter.Allow(c.client, c.t))
	}
	if fmt.Sprint(got) == fmt.Sprint(want) {
		fmt.Println(label, "PASS")
	} else {
		fmt.Println(label, "FAIL")
	}
}

func main() {
	a := "10.0.0.1"
	b := "10.0.0.2"
	test("starts-full", 1, 1, []call{{a, 5}}, []bool{true})
	test("burst-then-deny", 2, 1, []call{{a, 0}, {a, 0}, {a, 0}}, []bool{true, true, false})
	test("refill-one", 1, 1, []call{{a, 0}, {a, 0}, {a, 1}}, []bool{true, false, true})
	test("refill-rate", 1, 2, []call{{a, 0}, {a, 0}, {a, 1}, {a, 1}},
		[]bool{true, false, true, false})
	test("refill-capped", 2, 1, []call{{a, 0}, {a, 0}, {a, 9}, {a, 9}, {a, 9}},
		[]bool{true, true, true, true, false})
	test("per-client", 1, 1, []call{{a, 0}, {a, 0}, {b, 0}}, []bool{true, false, true})
}

// follow-up:
// 1. milliseconds, rate per second -> keep tokens as float64, or count in milli-tokens
// 2. millions of idle clients -> a bucket idle >= burst / rate s is full: delete it
// 3. leaky bucket -> a queue drained at a fixed rate; smooths bursts instead of allowing
// 4. sliding window log / counter -> must/03; exact, but O(limit) memory per key
// 5. several goroutines -> one sync.Mutex, or one mutex per bucket
