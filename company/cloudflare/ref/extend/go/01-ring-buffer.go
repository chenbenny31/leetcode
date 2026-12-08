// 01 · Ring Buffer: Average of the Last N Samples (Cloudflare, reported, Easy)
// an edge probe keeps the last n round-trip times (ms) of a link. Add(rtt) stores a
// sample, overwriting the oldest once n are held; Average() returns the integer mean of
// the samples held (0 when empty)
//
// clarify:
// n >= 1 -> % n is safe
// average of nothing -> 0
// integer or float mean -> integer (ask)
// one goroutine or several -> one here; the mutex is follow-up 2

package main

import "fmt"

// core idea: fixed slice + head + count + running sum; when full, reuse the oldest slot
// T: O(1) per op, S: O(n)
type RttWindow struct {
	// samples[(head+i)%n] = i-th oldest sample held
	samples []int
	// slot of the oldest sample
	head int
	// samples held, <= len(samples)
	count int
	// sum of the samples held
	sum int
}

func NewRttWindow(n int) *RttWindow {
	return &RttWindow{samples: make([]int, n)}
}

func (w *RttWindow) Add(rtt int) {
	n := len(w.samples)
	if w.count < n {
		w.samples[(w.head+w.count)%n] = rtt
		w.count++
	} else {
		// full: the oldest slot is reused, so the next oldest becomes head
		w.sum -= w.samples[w.head]
		w.samples[w.head] = rtt
		w.head = (w.head + 1) % n
	}
	w.sum += rtt
}

func (w *RttWindow) Average() int {
	if w.count == 0 {
		return 0
	}
	return w.sum / w.count
}

func test(label string, n int, rtts []int, want []int) {
	w := NewRttWindow(n)
	// the average after each Add; with no samples, the average of the empty window
	got := []int{}
	if len(rtts) == 0 {
		got = append(got, w.Average())
	}
	for _, rtt := range rtts {
		w.Add(rtt)
		got = append(got, w.Average())
	}
	// fmt.Sprint prints both slices the same way, so this compares them by value
	if fmt.Sprint(got) == fmt.Sprint(want) {
		fmt.Println(label, "PASS")
	} else {
		fmt.Println(label, "FAIL")
	}
}

func main() {
	test("empty", 2, []int{}, []int{0})
	test("filling", 3, []int{10, 20, 30}, []int{10, 15, 20})
	test("overwrite-oldest", 2, []int{10, 20, 40}, []int{10, 15, 30})
	test("wrap-twice", 2, []int{10, 20, 40, 60, 80}, []int{10, 15, 30, 50, 70})
	test("size-one", 1, []int{5, 7}, []int{5, 7})
	test("integer-mean", 2, []int{1, 2}, []int{1, 1})
}

// follow-up:
// 1. last 10 s instead of last n -> slice of (time, rtt) used as a queue; drop old ones
// 2. several goroutines -> a sync.Mutex field; Lock / defer Unlock in Add and Average
// 3. one writer, one reader, no lock -> SPSC ring with atomic head and tail
// 4. max of the window too -> monotonic deque of idx, largest at the front
