// 04 · LRU Cache (Cloudflare onsite coding 2024) — LC 146
// Get(key) returns the value and true, or false when missing; Put(key, value) inserts or
// updates, then evicts the least recently used key when over capacity. Both O(1)
//
// clarify:
// Get counts as a use -> moves the key to the front
// Put on an existing key -> update and refresh
// capacity 0 -> Put stores nothing

package main

import (
	"container/list"
	"fmt"
)

type entry struct {
	key   string
	value int
}

// core idea: a list in recency order (front = newest) plus a map key -> list element
// T: O(1) per op, S: O(capacity)
type LRU struct {
	capacity int
	// elements hold *entry; front = most recently used
	order *list.List
	// key -> its element in order
	items map[string]*list.Element
}

func NewLRU(capacity int) *LRU {
	return &LRU{capacity: capacity, order: list.New(), items: map[string]*list.Element{}}
}

func (c *LRU) Get(key string) (int, bool) {
	el, ok := c.items[key]
	if !ok {
		return 0, false
	}
	c.order.MoveToFront(el)
	return el.Value.(*entry).value, true
}

func (c *LRU) Put(key string, value int) {
	if c.capacity == 0 {
		return
	}
	if el, ok := c.items[key]; ok {
		el.Value.(*entry).value = value
		c.order.MoveToFront(el)
		return
	}
	c.items[key] = c.order.PushFront(&entry{key, value})
	if c.order.Len() > c.capacity {
		oldest := c.order.Back()
		c.order.Remove(oldest)
		// the entry keeps its key so the map entry can be deleted too
		delete(c.items, oldest.Value.(*entry).key)
	}
}

func check(label string, ok bool) {
	if ok {
		fmt.Println(label, "PASS")
	} else {
		fmt.Println(label, "FAIL")
	}
}

func has(c *LRU, key string, want int) bool {
	got, ok := c.Get(key)
	return ok && got == want
}

func missing(c *LRU, key string) bool {
	_, ok := c.Get(key)
	return !ok
}

func main() {
	c := NewLRU(1)
	check("miss", missing(c, "a"))
	c.Put("a", 1)
	check("hit", has(c, "a", 1))
	c.Put("b", 2)
	check("evict-over-cap", missing(c, "a") && has(c, "b", 2))

	c = NewLRU(1)
	c.Put("a", 1)
	c.Put("a", 2)
	check("update-no-evict", has(c, "a", 2))

	c = NewLRU(2)
	c.Put("a", 1)
	c.Put("b", 2)
	c.Get("a")
	c.Put("c", 3)
	check("get-refreshes", missing(c, "b") && has(c, "a", 1))

	c = NewLRU(2)
	c.Put("a", 1)
	c.Put("b", 2)
	c.Put("a", 11)
	c.Put("c", 3)
	check("update-refreshes", missing(c, "b") && has(c, "a", 11) && has(c, "c", 3))

	c = NewLRU(0)
	c.Put("a", 1)
	check("zero-cap", missing(c, "a"))
}
