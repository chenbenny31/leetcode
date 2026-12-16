# 21 · Credit-Based Purchase System (Cloudflare question bank, PracHub, Medium)
# Users buy credit plans and spend credits on services. Every successful purchase or
# spend gets a global, increasing id "txn_<id>" from 1; rejected calls record nothing
# and don't use an id. Return values:
# addCreditPlan -> "plan_added" / "plan_exists"; createUser -> "user_created" /
# "user_exists"; purchasePlan -> "txn_<id>" / "user_not_found" / "plan_not_found"
# (user checked first); buyService -> "txn_<id>" / "user_not_found" /
# "insufficient_credits" (cost == balance succeeds); getBalance -> credits or -1;
# getTransactions -> the user's txn ids in order, [] for an unknown user.
# Concurrent buyService calls must never take a balance below 0.
#
# clarify:
# threads in one process -> yes (several servers = a database transaction instead)
# price -> stored with the plan, never charged here

import threading


# core idea: one lock per wallet makes check-and-deduct one step; a separate lock for
# the global id counter, always taken after a wallet lock, so no deadlock
# T: O(1) per call (getTransactions O(txns)), S: O(users + plans + txns)
class CreditPurchaseSystem:
    def __init__(self):
        # plans[plan_id] = (name, credits, price)
        self.plans = {}
        # balance[user_id] = credits; txns[user_id] = "txn_<id>" in order
        self.balance = {}
        self.txns = {}
        # user_locks[user_id] = the lock guarding that user's balance and txns
        self.user_locks = {}
        # registry guards adding users / plans and the lookups into those dicts
        self.registry = threading.Lock()
        # id_lock guards next_id; taken inside a user lock, never the other way
        self.id_lock = threading.Lock()
        self.next_id = 1

    def new_txn(self):
        with self.id_lock:
            tid = self.next_id
            self.next_id += 1
        return "txn_" + str(tid)

    def addCreditPlan(self, planId, planName, credits, price):
        with self.registry:
            if planId in self.plans:
                return "plan_exists"
            self.plans[planId] = (planName, credits, price)
            return "plan_added"

    def createUser(self, userId):
        with self.registry:
            if userId in self.user_locks:
                return "user_exists"
            self.balance[userId] = 0
            self.txns[userId] = []
            self.user_locks[userId] = threading.Lock()
            return "user_created"

    def purchasePlan(self, userId, planId):
        with self.registry:
            lock = self.user_locks.get(userId)
            plan = self.plans.get(planId)
        if lock is None:
            return "user_not_found"
        if plan is None:
            return "plan_not_found"
        # the id is taken inside the user lock, so this user's ids stay in order
        with lock:
            txn = self.new_txn()
            self.balance[userId] += plan[1]
            self.txns[userId].append(txn)
        return txn

    def buyService(self, userId, serviceId, cost):
        with self.registry:
            lock = self.user_locks.get(userId)
        if lock is None:
            return "user_not_found"
        with lock:
            if self.balance[userId] < cost:
                return "insufficient_credits"
            txn = self.new_txn()
            self.balance[userId] -= cost
            self.txns[userId].append(txn)
        return txn

    def getBalance(self, userId):
        with self.registry:
            lock = self.user_locks.get(userId)
        if lock is None:
            return -1
        with lock:
            return self.balance[userId]

    def getTransactions(self, userId):
        with self.registry:
            lock = self.user_locks.get(userId)
        if lock is None:
            return []
        with lock:
            return list(self.txns[userId])


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    shop = CreditPurchaseSystem()
    check("plan-added", shop.addCreditPlan("p1", "basic", 100, 10) == "plan_added")
    check("plan-exists", shop.addCreditPlan("p1", "basic", 100, 10) == "plan_exists")
    shop.createUser("u1")
    check("user-exists", shop.createUser("u1") == "user_exists")
    check("user-checked-first", shop.purchasePlan("ghost", "nope") == "user_not_found")
    check("plan-not-found", shop.purchasePlan("u1", "nope") == "plan_not_found")
    check("purchase-txn-1", shop.purchasePlan("u1", "p1") == "txn_1")
    check("exact-balance-ok", shop.buyService("u1", "cdn", 100) == "txn_2")
    check("insufficient", shop.buyService("u1", "cdn", 1) == "insufficient_credits")
    check("rejects-use-no-id", shop.purchasePlan("u1", "p1") == "txn_3")
    check("history", shop.getTransactions("u1") == ["txn_1", "txn_2", "txn_3"])
    check("unknown-user", shop.getBalance("ghost") == -1)

    shop.createUser("u2")
    shop.purchasePlan("u2", "p1")
    wins = []

    def spend():
        if shop.buyService("u2", "dns", 3).startswith("txn_"):
            wins.append(1)

    threads = []
    for _ in range(50):
        threads.append(threading.Thread(target=spend))
    for th in threads:
        th.start()
    for th in threads:
        th.join()
    check("never-negative", len(wins) == 33 and shop.getBalance("u2") == 1)


main()

# follow-up (PracHub lists these):
# 1. wallets in SQL across servers -> UPDATE ... SET bal = bal - c WHERE bal >= c
# 2. idempotent purchasePlan on retry -> client request id -> stored result, return it
# 3. refunds / expiry, log append-only -> new negative / expiry txns, never edit old
# 4. millions of txns per user -> paginate by txn id: "after id X, limit N"
