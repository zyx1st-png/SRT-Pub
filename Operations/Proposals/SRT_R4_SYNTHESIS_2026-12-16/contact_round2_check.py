"""Finite checks for Contact-Round2.md. Python 3.10+, standard library."""
from itertools import combinations, product


def link(a, b):
    return tuple(sorted((a, b)))


def paths(g, x, y):
    """Each tuple lists the edges of one simple route of length one or two."""
    routes = [(link(x, y),)] if link(x, y) in g else []
    vertices = {v for e in g for v in e}
    for z in sorted(vertices - {x, y}):
        p = (link(x, z), link(z, y))
        if set(p) <= g:
            routes.append(p)
    return routes


def table(g, n):
    return {e for e in combinations(range(n), 2) if paths(g, *e)}


def fire(g, n, x):
    return g | {e for e in table(g, n) if x in e}


def robust(g, x, y):
    return bool(paths(g, x, y)) and all(paths(g - {e}, x, y) for e in g)


def joint(g, x, y, target):
    return any(set(p).isdisjoint(q)
               for p, q in product(paths(g, x, target), paths(g, y, target)))


def twin_check():
    a = {(0, 1), (0, 2), (1, 3), (1, 4), (2, 3), (3, 5)}
    b = {(0, 1), (0, 3), (0, 4), (1, 2), (2, 3), (2, 5)}
    missing = set(combinations(range(6), 2)) - table(a, 6)
    assert table(a, 6) == table(b, 6)
    assert missing == {(0, 5), (2, 4), (4, 5)}
    after = [table(fire(g, 6, 4), 6) for g in (a, b)]
    assert after[0] - after[1] == {(4, 5)} and not after[1] - after[0]
    print("Common missing pairs:", sorted(missing), "difference:", after[0] - after[1])


def ring_check():
    ring = {link(x, (x + 1) % 5) for x in range(5)}
    g = fire(ring, 5, 0)
    assert g - ring == {(0, 2), (0, 3)}
    for label, state, expected in [
        ("initial", ring, (False, False, False)),
        ("both", g, (True, False, True)),
        ("without 02", g - {(0, 2)}, (False, False, False)),
        ("without 03", g - {(0, 3)}, (True, False, True)),
        ("complete", set(combinations(range(5), 2)), (True, True, True)),
    ]:
        assert table(state, 5) == table(ring, 5)
        result = robust(state, 0, 1), robust(state, 4, 1), joint(state, 0, 4, 1)
        assert result == expected, (label, result)
        print(label, result)
    for order in product(range(5), repeat=3):
        state = ring
        for x in order:
            new = fire(state, 5, x)
            assert state <= new
            for u, v in combinations(range(5), 2):
                assert not robust(state, u, v) or robust(new, u, v)
            state = new
    print("125 three-event histories checked")


def replay():
    g = {link(x, (x + 1) % 12) for x in range(12)}
    for x in range(7):
        g = fire(g, 12, x)
    assert len(g) == 42 and len(table(g, 12)) == 66
    h = fire(g, 12, 10)
    # Same graph, first-come shortest paths, no rerouting of a prior reservation.
    def serve(order):
        available = h.copy()
        delivered = []
        for source in order:
            choices = paths(available, source, 9)
            if choices:
                available.difference_update(min(choices, key=len))
                delivered.append(source)
        return delivered

    assert serve([11, 10]) == [11, 10]
    assert serve([10, 11]) == [10]
    print("delivered by order:", serve([11, 10]), serve([10, 11]))
    for state in [g, h, h - {(8, 10)}, g | {(8, 10)}, fire(g, 12, 7)]:
        assert len(table(state, 12)) == 66
        print(len(state), robust(state, 10, 9), robust(state, 11, 9),
              joint(state, 10, 11, 9), paths(state, 10, 9), paths(state, 11, 9))
    for extra in (set(), h - g - {(8, 10)}):
        for present in (False, True):
            state = g | extra | ({(8, 10)} if present else set())
            assert robust(state, 10, 9) == joint(state, 10, 11, 9) == present
            assert not robust(state, 11, 9)


if __name__ == "__main__":
    twin_check()
    ring_check()
    replay()
