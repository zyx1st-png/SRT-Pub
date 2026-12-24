"""Exhaustive scheduling examples for ThreeHalls.md (standard library only).

All counts cover finite cases, not observations. A code maps a protected
booking X to a label. The first event is booked in Z, determined by the
label. X and Z stay fixed except in the explicit late-change control.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product

HALLS = (0, 1, 2)


def available(x, *others):
    return set(HALLS) - {x, *others}


def groups(signals):
    cells = defaultdict(list)
    for x, signal in enumerate(signals):
        cells[signal].append(x)
    return cells


def best_cover(code, exclusions):
    """The decoder sees both the label and the external exclusion y."""
    return sum(max(sum(a in available(x, y) for x in cell) for a in HALLS)
               for cell in groups(code).values() for y in exclusions)


def check_external():
    # Independent control. y may equal x. It is not the first event Z.
    assert all(available(x, y) for x, y in combinations(HALLS, 2))
    assert not set.intersection(*(available(x) for x in HALLS))
    for k in (1, 2, 3):
        codes = list(product(range(k), repeat=3))
        old = max(best_cover(c, (None,)) for c in codes)
        fixed = max(best_cover(c, HALLS) for c in codes)
        recode = sum(max(best_cover(c, (y,)) for c in codes) for y in HALLS)
        assert (old, fixed, recode) == [(2, 6, 6), (3, 8, 9), (3, 9, 9)][k-1]
        print("labels, old/3, fixed/9, recode/9:", k, old, fixed, recode)
    # Independently enumerate all 8 binary codes and 729 decision tables.
    assert max(sum(d[3*c[x]+y] in available(x, y)
                   for x, y in product(HALLS, repeat=2))
               for c in product(range(2), repeat=3)
               for d in product(HALLS, repeat=6)) == 8


def sound_rules():
    # Label names matter for this count. Swapping names gives the same policy.
    for code in product(range(2), repeat=3):
        for hall in product(HALLS, repeat=2):
            if all(hall[code[x]] != x for x in HALLS):
                yield code, hall


def gate_score(cell, z, informative, timely, can_change):
    """One proposal per cell. A late bit never reaches the decision in time.
    Without authority the executor must keep the proposal for either reply.
    A redundant reply is constant inside this cell.
    """
    allowed = sorted(available(z))
    best = 0
    for proposal in allowed:
        signals = []
        for x in cell:
            reply = int(x == proposal) if informative else 0
            signals.append(reply if timely else 0)
        for table in product(allowed, repeat=2):
            if not can_change and table != (proposal, proposal):
                continue
            best = max(best, sum(table[s] != x for x, s in zip(cell, signals)))
    return best


def check_commitments():
    rules = list(sound_rules())
    assert len(rules) == 12
    assert len({tuple(hall[c] for c in code) for code, hall in rules}) == 6
    gates = Counter()
    archives = Counter()
    for code, hall in rules:
        cells = groups(code)
        # This second decoder sees the label and Z, which adds no information.
        scores = [sum(d[code[x]] in available(x, hall[code[x]]) for x in HALLS)
                  for d in product(HALLS, repeat=2)]
        assert max(scores) == 2
        # Construct a policy asking only if the two histories disagree.
        fixed = corrected = queries = 0
        for x in HALLS:
            label = code[x]
            z = hall[label]
            common = available(z) - set(cells[label])
            proposal = min(common or available(z))
            fixed += int(proposal != x)
            queries += int(not common)
            veto = not common and proposal == x
            action = min(available(z, proposal)) if veto else proposal
            corrected += int(action in available(x, z))
        assert (fixed, corrected, queries) == (2, 3, 2)

        for flags in product((False, True), repeat=3):
            score = sum(gate_score(cell, hall[m], *flags) for m, cell in cells.items())
            assert score == 2 + int(all(flags))
            gates[score] += 1

        # A rival receives one extra pre-recorded bit per history and no veto.
        for extra in product(range(2), repeat=3):
            split = groups(zip(code, extra))
            score = sum(max(sum(a != x for x in block) for a in available(hall[m]))
                        for (m, _), block in split.items())
            assert score == len(split)
            archives[score] += 1

    assert gates == {2: 84, 3: 12}
    assert archives == {2: 48, 3: 48}
    print("sound binary rules:", len(rules), "fixed 2/3; timely revision 3/3")
    print("feedback, coverage -> count:", sorted(gates.items()))
    print("archive, coverage -> count:", sorted(archives.items()))
    # Only for uniform X. r is conditional on the single mistaken proposal.
    for r in (Fraction(0), Fraction(1, 2), Fraction(1)):
        print("usable veto", r, "=> uniform success", (2+r)/3)


def check_controls():
    # After all early reports, X may take either non-Z value independently
    # of its old value. A fixed live sensor can match the person's veto.
    for z in HALLS:
        options = sorted(available(z))
        for proposal in options:
            assert sum(proposal != x for x in options) == 1
            other = next(a for a in options if a != proposal)
            for x in options:
                personal = other if proposal == x else proposal
                automatic = next(a for a in options if a != x)
                assert personal == automatic and personal in available(z, x)
    print("late change: early only 1/2; live person = fixed live sensor 2/2")
    # With a verified extra venue a constant decision suffices. With only
    # two venues and distinct commitments, even full information fails.
    for x, z in product(HALLS, repeat=2):
        assert 3 in set(range(4)) - {x, z}
    assert all(not (set((0, 1)) - {x, 1-x}) for x in (0, 1))
    print("capacity controls: guaranteed spare / no feasible hall")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks.")
    check_external()
    check_commitments()
    check_controls()
