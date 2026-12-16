# Learning switch (networking practice for Cisco round 2; not a reported question).
# Ports 1..n. receive(src, dst, in_port, now) returns the list of
# ports the frame goes out of, in port order.
# - Learn: src was seen on in_port at time now (a newer frame overwrites, so a moved
#   host is relearned).
# - dst known and on another port -> [that port]; on the same port -> [] (filter).
# - dst unknown, aged out (seen AGE seconds ago or more), or broadcast -> flood to
#   every port except in_port.
# core idea: a dict mac -> (port, last seen); flood only when we don't know the port.

AGE = 300
BROADCAST = "ff:ff:ff:ff:ff:ff"


class Switch:
    def __init__(self, num_ports):
        self.num_ports = num_ports
        # table[mac] = (port, last time a frame came from mac)
        self.table = {}

    # Learn, then forward / filter / flood. T: O(1), O(n) when flooding. S: O(macs).
    def receive(self, src, dst, in_port, now):
        self.table[src] = (in_port, now)

        entry = self.table.get(dst)
        if dst != BROADCAST and entry is not None and now - entry[1] < AGE:
            out = entry[0]
            if out == in_port:
                return []
            return [out]

        ports = []
        for port in range(1, self.num_ports + 1):
            if port != in_port:
                ports.append(port)
        return ports


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    sw = Switch(3)
    test("unknown-floods", sw.receive("a", "b", 1, 0), [2, 3])
    test("learned-forwards", sw.receive("b", "a", 2, 1), [1])
    test("same-port-filtered", sw.receive("c", "a", 1, 2), [])
    test("broadcast-floods", sw.receive("a", BROADCAST, 1, 3), [2, 3])
    test("aged-out-floods", sw.receive("b", "a", 2, 400), [1, 3])


main()

# follow-up:
# 1. table full -> evict the oldest entry: OrderedDict, move_to_end on each update
# 2. stale entries never queried -> periodic sweep deletes now - seen >= AGE
# 3. VLANs -> key the table by (vlan, mac); flood only to ports in the same vlan
