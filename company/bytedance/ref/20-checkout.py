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


# core idea: lock across both passes so no other buyer can take validated units.
# T: O(cart size) excluding lock wait, S: O(1)
def checkout(stock, cart, lock):
    with lock:
        for item, count in cart.items():
            if stock.get(item, 0) < count:
                return False

        for item, count in cart.items():
            stock[item] -= count
        return True


def test(label, stock, cart, want, remaining):
    ok = checkout(stock, cart, Lock()) == want and stock == remaining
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


# core idea: acquire in a global order, release in reverse even on early returns.
# T: O(k log k) excluding waits, S: O(k)
def checkout_items(stock, cart, locks):
    held = []
    try:
        for item in sorted(cart):
            if item not in locks:
                return False
            lock = locks[item]
            lock.acquire()
            held.append(lock)
        for item, count in cart.items():
            if stock.get(item, 0) < count:
                return False
        for item, count in cart.items():
            stock[item] -= count
        return True
    finally:
        for lock in reversed(held):
            lock.release()

# follow-up:
# 1. race -> two buyers can validate the last unit before either deducts it
# 3. multiple processes -> use a transaction with row locks and roll back on shortage
