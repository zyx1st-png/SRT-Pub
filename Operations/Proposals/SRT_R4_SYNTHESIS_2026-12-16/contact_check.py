"""Finite contact construction. Run with Python 3.10+; no packages required."""
from itertools import combinations, product

N = 12
V = range(N)


def edge(x, y):
    return tuple(sorted((x, y)))


ring = frozenset(edge(i, (i + 1) % N) for i in V)


def reach(g, x):
    direct = {y for y in V if edge(x, y) in g}
    return direct | {z for y in direct for z in V if z != x and edge(y, z) in g}


def fire(g, x):
    # Snapshot: no newly written contact can transmit during this same event.
    return g.union(edge(x, y) for y in reach(g, x))


def bits(g, left, right, receiver):
    return tuple(int(receiver in reach(g, x)) for x in (left, right))


def first(g):
    return bits(g, 0, 6, 3)


def second(g):
    return bits(g, 4, 8, 0)


def cuts(g):
    return sum(len(reach(g, x)) * (N - 1 - len(reach(g, x))) for x in V)


g1 = fire(ring, 1)
g2 = fire(g1, 0)
cut = g2 - {edge(0, 3)}
assert first(ring) == first(fire(ring, 9)) == (0, 0)
assert first(g1) == (1, 0) and first(fire(ring, 5)) == (0, 1)
assert second(ring) == second(g1) == second(cut) == (0, 0)
assert first(cut) == (1, 0) and second(g2) == (1, 0)
assert edge(0, 4) in fire(g2, 4) - fire(cut, 4)
assert first(fire(g1, 5)) == (1, 1)
print("changes", sorted(g1-ring), sorted(g2-g1))
print("first, second, cuts", [(first(g), second(g), cuts(g)) for g in (ring,g1,g2,cut)])
for k in (1, 2, 3):
    counts = [0] * 4
    for history in product(V, repeat=k):
        g = ring
        for x in history:
            g = fire(g, x)
        a, b = first(g)
        counts[2*a+b] += 1
    print("histories", k, "00 01 10 11", counts)
g = ring
for sweep in range(1, N+1):
    for x in V:
        g = fire(g, x)
    print("sweep", sweep, "edges", len(g), "cuts", cuts(g))
    if len(g) == N*(N-1)//2:
        break
assert g == frozenset(combinations(V, 2)) and cuts(g) == 0
