# 20 · Inventory Checkout (TikTok new grad, Medium) — validate then commit
# Given dicts of stock and requested counts, fill the entire cart or reject it.
# Return True and deduct stock on success. On failure return False with no changes.
#
# clarify:
# counts -> assume positive cart quantities already grouped by item
# missing item -> unavailable
# empty cart -> assume success
# concurrent callers -> all access to this stock uses the same mutex

from threading import Lock


# T: O(k), S: O(1)  # k items, excluding lock waits
# core idea: lock across both passes so no other buyer can take validated units.
def checkout(stock, cart, lock):
    with lock:
        # 1. Check every item while the stock is locked.
        for item, count in cart.items():
            if stock.get(item, 0) < count:
                return False

        # 2. Deduct only after the whole cart passes.
        for item, count in cart.items():
            stock[item] -= count
        return True


def test(label, stock, cart, want, remaining):
    accepted = checkout(stock, cart, Lock())
    ok = accepted == want and stock == remaining
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", {}, {}, True, {})
    test("missing", {}, {"tea": 1}, False, {})
    stock = {"tea": 2, "milk": 1}
    test("rollback", stock, {"tea": 1, "milk": 2}, False, {"tea": 2, "milk": 1})
    test("both", stock, {"tea": 1, "milk": 1}, True, {"tea": 1, "milk": 0})


main()


# ==================== follow-up 2 ====================
# The stock catalog is fixed. Every item has its own pre-created lock.
# All buyers use the same lock map and comparable item IDs.


# T: O(k log k), S: O(k)  # excluding lock waits
# core idea: acquire in a global order, release in reverse even on early returns.
def checkout_items(stock, cart, locks):
    for item in cart:
        if item not in locks:
            return False

    held_locks = []
    try:
        # Every buyer acquires locks in the same order to avoid deadlock.
        for item in sorted(cart):
            lock = locks[item]
            lock.acquire()
            held_locks.append(lock)

        # 1. Check every item while the stock is locked.
        for item, count in cart.items():
            if stock.get(item, 0) < count:
                return False

        # 2. Deduct only after the whole cart passes.
        for item, count in cart.items():
            stock[item] -= count
        return True
    finally:
        for i in range(len(held_locks) - 1, -1, -1):
            held_locks[i].release()

# follow-up:
# 1. race -> two buyers can validate the last unit before either deducts it
# 3. multiple processes -> use a transaction with row locks and roll back on shortage
