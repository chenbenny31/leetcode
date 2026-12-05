// 02 · Edge LRU Cache by Bytes (Cloudflare, reported, Medium) — LC 146, byte budget
// a CDN edge caches objects under a byte budget. Put(key, size) inserts or updates the
// object as the most recent, then evicts least recently used objects until the total
// fits. Get(key) reports a hit and refreshes recency
//
// clarify:
// object bigger than the whole budget -> not cached, and nothing is evicted for it
// Put on an existing key -> the size is replaced; counts as a use
// Get on a missing key -> false
// one Put may evict several objects

package main

import (
	"container/list"
	"fmt"
)

// what one list element holds
type entry struct {
	key  string
	size int
}

// core idea: LRU = doubly linked list by recency + map key -> element; evict by bytes
// T: O(1) amortized per op, S: O(objects)
type EdgeCache struct {
	// byte budget
	capacity int
	// bytes of all cached objects
	used int
	// objects by recency, front = most recent; each element's Value is an entry
	order *list.List
	// where[key] = its element in order
	where map[string]*list.Element
}

func NewEdgeCache(capacity int) *EdgeCache {
	return &EdgeCache{
		capacity: capacity,
		order:    list.New(),
		where:    map[string]*list.Element{},
	}
}

func (c *EdgeCache) remove(key string) {
	el, ok := c.where[key]
	if !ok {
		return
	}
	c.used -= el.Value.(entry).size
	c.order.Remove(el)
	delete(c.where, key)
}

func (c *EdgeCache) Get(key string) bool {
	el, ok := c.where[key]
	if !ok {
		return false
	}
	c.order.MoveToFront(el)
	return true
}

func (c *EdgeCache) Put(key string, size int) {
	// an update drops the old copy first, so its bytes are not counted twice
	c.remove(key)
	// never evict others for an object that can't fit anyway
	if size > c.capacity {
		return
	}
	c.where[key] = c.order.PushFront(entry{key, size})
	c.used += size
	for c.used > c.capacity {
		oldest := c.order.Back()
		c.remove(oldest.Value.(entry).key)
	}
}

func check(label string, ok bool) {
	if ok {
		fmt.Println(label, "PASS")
	} else {
		fmt.Println(label, "FAIL")
	}
}

func main() {
	miss := NewEdgeCache(100)
	check("miss", !miss.Get("/a.css"))

	lru := NewEdgeCache(100)
	lru.Put("/a.css", 40)
	lru.Put("/b.js", 40)
	lru.Get("/a.css")
	lru.Put("/c.png", 40)
	check("get-refreshes", lru.Get("/a.css") && !lru.Get("/b.js") && lru.Get("/c.png"))

	big := NewEdgeCache(100)
	big.Put("/a.css", 30)
	big.Put("/b.js", 30)
	big.Put("/c.png", 30)
	big.Put("/hero.mp4", 80)
	check("evicts-several", !big.Get("/a.css") && !big.Get("/b.js") &&
		!big.Get("/c.png") && big.Get("/hero.mp4"))

	upd := NewEdgeCache(100)
	upd.Put("/a.css", 40)
	upd.Put("/b.js", 40)
	upd.Put("/a.css", 70)
	check("update-resizes", upd.Get("/a.css") && !upd.Get("/b.js"))

	huge := NewEdgeCache(100)
	huge.Put("/a.css", 40)
	huge.Put("/iso.img", 500)
	check("oversized-skipped", huge.Get("/a.css") && !huge.Get("/iso.img"))

	exact := NewEdgeCache(100)
	exact.Put("/a.css", 60)
	exact.Put("/b.js", 40)
	check("exactly-full", exact.Get("/a.css") && exact.Get("/b.js"))
}

// follow-up:
// 1. plain LRU by item count (LC 146) -> evict while order.Len() > capacity
// 2. no container/list -> own node struct with prev / next and two sentinel nodes
// 3. TTL per object -> expiry in the entry; Get treats an expired one as a miss
// 4. one-hit wonders flush the cache -> admit on the 2nd request, or a segmented LRU
// 5. several goroutines -> one sync.Mutex; Get also writes (it moves the element)
