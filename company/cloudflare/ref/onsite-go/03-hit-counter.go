// 03 · Design Hit Counter (Cloudflare onsite coding, 2025) — LC 362
// Hit(t) records a hit at second t; GetHits(t) returns the hits in the past 300
// seconds, i.e. with a timestamp in (t - 300, t]. Calls come in time order
//
// clarify:
// window edge -> a hit at t - 300 is out, a hit at t - 299 is in
// several hits in one second -> each one counts

package main

import "fmt"

const window = 300

// core idea: a queue of hit times; drop the ones older than the window from the front
// T: amortized O(1) per call, S: O(hits in the window)
type HitCounter struct {
	// times of the hits still in the window, oldest first
	hits []int
}

func (h *HitCounter) expire(t int) {
	for len(h.hits) > 0 && h.hits[0] <= t-window {
		h.hits = h.hits[1:]
	}
}

func (h *HitCounter) Hit(t int) {
	h.expire(t)
	h.hits = append(h.hits, t)
}

func (h *HitCounter) GetHits(t int) int {
	h.expire(t)
	return len(h.hits)
}

func check(label string, ok bool) {
	if ok {
		fmt.Println(label, "PASS")
	} else {
		fmt.Println(label, "FAIL")
	}
}

func main() {
	c := &HitCounter{}
	check("no-hits-yet", c.GetHits(1) == 0)
	c.Hit(1)
	c.Hit(2)
	c.Hit(3)
	check("three-hits", c.GetHits(4) == 3)
	c.Hit(300)
	check("hit-at-1-still-in-at-300", c.GetHits(300) == 4)
	check("hit-at-1-out-at-301", c.GetHits(301) == 3)

	burst := &HitCounter{}
	burst.Hit(5)
	burst.Hit(5)
	check("same-second-counts-each", burst.GetHits(5) == 2)
	check("same-second-expires-together", burst.GetHits(305) == 0)

	var ring BucketHitCounter
	ring.Hit(1)
	ring.Hit(1)
	ring.Hit(300)
	check("ring-include-1", ring.GetHits(300) == 3)
	check("ring-expire-1", ring.GetHits(301) == 1)
	ring.Hit(301)
	check("ring-reuse-slot", ring.GetHits(301) == 2)
	check("ring-long-gap", ring.GetHits(999) == 0)
}

// follow-up 1 (LC 362 practice, the report didn't name the follow-up)
// core idea: keep one count per second, resetting the slot on its first hit each lap.
// T: O(1) Hit, O(window) GetHits, S: O(window)
// BucketHitCounter assumes nondecreasing, nonnegative integer seconds.
type BucketHitCounter struct {
	slots [window]struct{ sec, count int64 }
}

func (h *BucketHitCounter) Hit(t int64) {
	s := &h.slots[t%window]
	if s.sec != t {
		s.sec, s.count = t, 0
	}
	s.count++
}

func (h *BucketHitCounter) GetHits(t int64) int64 {
	var total int64
	for _, s := range h.slots {
		if d := t - s.sec; d >= 0 && d < window {
			total += s.count
		}
	}
	return total
}
