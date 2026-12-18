"""Finite reservation checks for Contact-Round3.md. Python 3.10+, stdlib."""
from itertools import product

D, R = 0, 1
OPTIONS = ((D,), (R,), (D, R), ())


def test_batch(a, options, revise=False, mute=False):
    # B can use any unreserved exit in its own list. An empty list means
    # that no exit can help. The pending request carries no preferred route.
    def rejected(x):
        return not any(b != x for b in options)

    pressure = rejected(a) and not mute
    moved = revise and pressure
    if moved:
        a = 1 - a
    still_blocked = rejected(a)
    return a, still_blocked, moved, still_blocked and not mute


def run(history, policy):
    a = D
    total = [0, 0, 0, 0]  # joint completions, switches, R uses, reported failures
    for opts in history:
        final, blocked, moved, alarm = test_batch(
            a, opts, revise=policy in ("early", "muted"), mute=policy == "muted")
        if policy == "late" and alarm:
            moved = True  # next proposal, including after the final batch
            a = 1 - final
        else:
            a = final
        for i, value in enumerate((not blocked, moved, final == R, alarm)):
            total[i] += int(value)
    return tuple(total)


def simultaneous(initial, steps, movable):
    a, b = initial
    trace = [(a, b)]
    for _ in range(steps):
        if a != b:
            break
        a, b = (1 - a if movable[0] else a, 1 - b if movable[1] else b)
        trace.append((a, b))
    return trace


def return_offer(hist):
    # B offers to take R when A provisionally holds it and B can use it.
    a = D
    joint = swaps = detours = 0
    for opts in hist:
        rejected = not any(b != a for b in opts)
        offer = R in opts and a == R
        if rejected or offer:
            a = 1 - a
            swaps += 1
        joint += int(any(b != a for b in opts))
        detours += int(a == R)
    return joint, swaps, detours


def check():
    policies = ("fixed", "late", "early", "muted")
    for family in (OPTIONS[:2], OPTIONS):
        totals = {p: [0]*4 for p in policies}
        for hist in product(family, repeat=6):
            for p in policies:
                result = run(hist, p)
                if p == "early":
                    assert result[0] == sum(bool(o) for o in hist)
                if p == "muted":
                    assert result[0] == run(hist, "fixed")[0] and result[3] == 0
                if p == "late" and len(family) == 2:
                    changes = sum(x != y for x, y in zip(hist, hist[1:]))
                    assert 6 - result[0] == int(hist[0] == (D,)) + changes
                totals[p] = [x+y for x,y in zip(totals[p], result)]
        print(len(family)**6, "histories", totals)
    for hist in (((D,),)*6, ((D,), (R,))*3, ((),)*6, ((D,),)+((D,R),)*5):
        print(hist, {p:run(hist,p) for p in policies})
    costs = [0,0,0,0]
    for hist in product(OPTIONS[:3], repeat=6):
        e = run(hist, "early")
        o = return_offer(hist)
        assert o[0] == e[0] == 6 and o[2] == hist.count((D,))
        assert o[2] <= e[2]
        costs = [x+y for x,y in zip(costs, (e[1],e[2],o[1],o[2]))]
    print("729 feasible histories, early swaps/R and offer swaps/R", costs)
    for a in (D, R):
        assert test_batch(a,(a,),True)[0] != a
        assert test_batch(a,(),True)[1]
        assert all(x==y for x,y in simultaneous((a,a),8,(True,True)))
        assert len(set(simultaneous((a,a),8,(True,False))[-1])) == 2
    print("symmetric", simultaneous((D,D),4,(True,True)))


if __name__ == "__main__":
    check()
