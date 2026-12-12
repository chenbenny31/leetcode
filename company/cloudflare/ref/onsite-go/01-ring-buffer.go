// 01 · Ring Buffer (Cloudflare coding screen 2026-12-08, Manuel; the Go version for the
// Rust / Go round). A fixed-capacity FIFO of characters. Write(s) is greedy: it writes as
// many characters as fit and returns how many it wrote (0 when full). Read(n) returns up
// to n characters in the order written ("" when empty). Both wrap around the end.
// Follow-up he asked: make it safe for several goroutines -> one sync.Mutex
//
// clarify:
// write into a full buffer -> returns 0, nothing else happens
// read more than stored -> returns what is there
// capacity >= 1

package main

import (
	"fmt"
	"sync"
)

// core idea: fixed slice + head + size; the next free slot is (head + size) % cap
// T: O(len(s)) Write, O(n) Read, S: O(capacity)
type RingBuffer struct {
	mu   sync.Mutex
	data []byte
	// index of the oldest character
	head int
	// num of stored characters
	size int
}

func NewRingBuffer(capacity int) *RingBuffer {
	return &RingBuffer{data: make([]byte, capacity)}
}

func (r *RingBuffer) Write(s string) int {
	r.mu.Lock()
	defer r.mu.Unlock()
	written := 0
	for i := 0; i < len(s) && r.size < len(r.data); i++ {
		tail := (r.head + r.size) % len(r.data)
		r.data[tail] = s[i]
		r.size++
		written++
	}
	return written
}

func (r *RingBuffer) Read(n int) string {
	r.mu.Lock()
	defer r.mu.Unlock()
	out := make([]byte, 0, n)
	for len(out) < n && r.size > 0 {
		out = append(out, r.data[r.head])
		r.head = (r.head + 1) % len(r.data)
		r.size--
	}
	return string(out)
}

func check(label string, ok bool) {
	if ok {
		fmt.Println(label, "PASS")
	} else {
		fmt.Println(label, "FAIL")
	}
}

func main() {
	r := NewRingBuffer(3)
	check("read-empty", r.Read(2) == "")
	check("write-greedy", r.Write("ABCD") == 3)
	check("write-full", r.Write("E") == 0)
	check("read-one", r.Read(1) == "A")
	check("write-wraps", r.Write("DEF") == 1)
	check("read-more-than-stored", r.Read(5) == "BCD")

	many := NewRingBuffer(1000)
	var wg sync.WaitGroup
	for w := 0; w < 4; w++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for i := 0; i < 250; i++ {
				many.Write("x")
			}
		}()
	}
	wg.Wait()
	check("four-writers", len(many.Read(2000)) == 1000)
}
