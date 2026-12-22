"""Exact finite observability checks for Tests.md, question 1. No participants."""

from collections import Counter, defaultdict
from itertools import product

BITS = (0, 1)
TYPES = tuple(product(BITS, repeat=2))
SCALE = 4  # each entry of a feedback kernel is a probability in units of 1/4
MASS = len(TYPES) * SCALE
KERNELS = tuple(product(range(SCALE + 1), repeat=4))


def best_mass(records):
    """Bayes optimum over all decoders, with an exact, uniform prior on old types."""
    assert sum(sum(row.values()) for row in records.values()) == MASS
    return sum(max(row.values()) for row in records.values())


def trial(kernel, early, repeat=(False, False), first=0, private_note=False, report=False):
    """Teach the first item once. The other item is changed with the given kernel.

    early=True gives feedback before probe 2. repeat[a] allows adaptive re-asking
    of the first item. An optional note reveals the old unasked bit. The terminal
    check reports both final bits to both arms. No query by itself alters a bit.
    """
    records = defaultdict(Counter)
    second_hits = 0
    terminal = Counter()
    for old in TYPES:
        a, b = old[first], old[1 - first]
        now = early[a] if isinstance(early, tuple) else early
        prob = kernel[2 * a + b]
        for new, weight in ((0, SCALE - prob), (1, prob)):
            if weight == 0:
                continue
            second = (int(now) or a) if repeat[a] else (new if now else b)
            final = (1, new) if first == 0 else (new, 1)
            obs = (a, repeat[a], second, final, b if private_note else None)
            records[obs][old] += weight
            second_hits += second * weight
            terminal[final] += weight
    if report:
        return tuple(sorted((obs, sum(row.values())) for obs, row in records.items()))
    return best_mass(records), second_hits, terminal


def adaptation(kernel):
    """Each original item is asked once. Return recovery and second accuracy."""
    early, hits, terminal = trial(kernel, True)
    late, old_hits, same = trial(kernel, False)
    assert terminal == same and old_hits * 2 == MASS and late == MASS
    predicted = MASS // 2 + sum(abs(kernel[i] - kernel[i + 1]) for i in (0, 2))
    assert early == predicted and hits == sum(kernel)
    assert early + abs(hits - old_hits) <= MASS
    assert trial(kernel, True, private_note=True)[0] == MASS
    for first, repeat in product(BITS, TYPES):
        # Repeating one question cannot improve the optimal reconstruction.
        assert trial(kernel, True, repeat, first)[0] == early
        assert trial(kernel, False, repeat, first)[0] <= late
    for policy in TYPES:
        # A policy may wait on only one of the two first answers.
        r, h, same = trial(kernel, policy)
        assert same == terminal
        assert r + abs(h - old_hits) <= MASS
    return early, hits


def delayed_query_disturbs():
    """If even the act of asking A teaches B first, delaying a later lesson fails."""
    records = defaultdict(Counter)
    for old in TYPES:
        a, _ = old
        seen = (a, 1, (1, 1))  # B already mastered before the second reply
        records[seen][old] += SCALE
    return best_mass(records)


def main():
    calibration()
    deterministic = []
    scores = []
    for kernel in KERNELS:
        score = adaptation(kernel)
        scores.append(score)
        if set(kernel) <= {0, SCALE}:
            deterministic.append(score)
    # Every pair of orientation-specific kernels. The observer may select
    # which item to elicit first. No history precedes that choice.
    perfect = sum(max(r, s) == MASS for (r, _), (s, _) in product(scores, repeat=2))
    print("probability denominator", MASS)
    for name, rows in (("deterministic", deterministic), ("grid", scores)):
        print(name, len(rows), "early recovery histogram", sorted(Counter(x for x, _ in rows).items()))
        print("second improved / tied / worsened",
              [sum((h > 8) - (h < 8) == cmp for _, h in rows) for cmp in (1, 0, -1)])
        print("improved and perfectly reconstructed", sum(r == MASS and s > 8 for r, s in rows))
    print("free first choice perfect", perfect, "of", len(scores) ** 2)
    for name, kernel in [("identity", (0, 4, 0, 4)), ("reverse", (4, 0, 4, 0)),
                         ("transfer on error", (4, 4, 0, 4)), ("master", (4, 4, 4, 4))]:
        print(name, "early, delayed", trial(kernel, True)[:2], trial(kernel, False)[:2])
    print("query itself teaches, delayed recovery", delayed_query_disturbs())



def calibration():
    """Observable laws are population distributions, not single observations."""
    groups = defaultdict(list)
    for kernel in KERNELS:
        groups[trial(kernel, True, report=True)].append(trial(kernel, True)[0])
    late = {trial(k, False, report=True) for k in KERNELS}
    assert len(groups) == (2 * SCALE + 1) ** 2 and len(late) == len(KERNELS)
    trio = [(0, 4, 0, 4), (4, 0, 4, 0), (2, 2, 2, 2)]
    assert len({trial(k, True, report=True) for k in trio}) == 1
    assert len({trial(k, False, report=True) for k in trio}) == 3
    print("visible laws, early / late", len(groups), len(late),
          "early groups of varying recovery", sum(min(v) < max(v) for v in groups.values()))

    # In a row, x,y are early kernel probabilities times SCALE. Knowing x+y
    # and a maximum entrywise drift from the late row gives sharp intervals
    # for the signed difference y-x. Check the bounds and a minimax decoder.
    cases = 0
    values = range(SCALE + 1)
    for u, v, drift in product(values, repeat=3):
        by_sum = defaultdict(list)
        for x, y in product(values, repeat=2):
            if max(abs(u - x), abs(v - y)) <= drift:
                by_sum[x + y].append(y - x)
        for total, diffs in by_sum.items():
            cap = min(total, 2 * SCALE - total)
            low = max(-cap, total - 2 * (u + drift), 2 * (v - drift) - total)
            high = min(cap, total - 2 * (u - drift), 2 * (v + drift) - total)
            assert diffs and (min(diffs), max(diffs)) == (low, high)
            # Guess the old bit by identity, a constant, or reversal.
            # Randomization only interpolates the linear scores.
            robust_gain = max(min(sign * d for d in diffs) for sign in (-1, 0, 1))
            assert robust_gain == max(low, -high, 0)
            assert max(map(abs, diffs)) == max(abs(low), abs(high))
            cases += 1
    print("feasible calibration rows", cases)


if __name__ == "__main__":
    main()
