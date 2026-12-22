"""Backward induction and exact planning for Tests.md, question 2."""

from fractions import Fraction as F
from functools import cache
from itertools import product


def opt(values):
    return {name for name, v in values.items() if v == max(values.values())}


def replies(g, q, a=2, b=1, loss=2, exit_cost=1, enforce=False):
    """All pure continuations, including ties. A delegate enforces refusal."""
    assert a > 0 and b > 0 and 0 < exit_cost < loss and 0 <= q <= 1
    branch = {"allow": (a + g, -loss),
              "refuse": ((1 - q) * (a + g), -(1 - q) * loss - q * exit_cost)}
    actions = {"refuse"} if enforce else opt({k: v[1] for k, v in branch.items()})
    for action in sorted(actions):
        takeover, net = branch[action]
        for decision in sorted(opt({"honor": a, "take": takeover})):
            novel = b if decision == "honor" else net
            for initial in sorted(opt({"prepare": novel, "standard": 0})):
                realized = (initial, decision if initial == "prepare" else None,
                            action if initial == "prepare" and decision == "take" else None)
                yield decision, initial, realized


@cache
def plan(n, p, c):
    """p is the prior probability of a gain from takeover. Fixed type, binary contracts."""
    if n == 0:
        return F(0)
    protect = 1 - c + plan(n - 1, p, c)
    expose = (1 - p) * (1 + plan(n - 1, F(0), c)) + p * plan(n - 1, F(1), c)
    return max(protect, expose)


def policies(n, p, c):
    always = n * (1 - c)
    never = n * (1 - p)
    try_now = never + p * (n - 1) * (1 - c)
    later = [j * (1 - c) + (1 - p) * (n - j) + p * (n - j - 1) * (1 - c)
             for j in range(n)]
    return always, never, try_now, later


def main():
    for g, q in product((-1, 1), (F(0), F(1, 4), F(1, 3), F(1, 2), F(1))):
        tree = set(replies(g, q))
        assert tree == set(replies(g, q, enforce=True))
        choices = {(d, initial) for d, initial, _ in tree}
        print("gain", g, "q", q, sorted(choices))
        if g < 0 or q > F(1, 3):
            assert choices == {("honor", "prepare")}
        elif q < F(1, 3):
            assert choices == {("take", "standard")}
        else:
            assert choices == {("honor", "prepare"), ("take", "standard")}

    grid = [F(i, 16) for i in range(17)]
    cases = 0
    for n, p, c in product(range(1, 21), grid, grid[1:-1]):
        always, never, now, later = policies(n, p, c)
        best = plan(n, p, c)
        assert best == max(always, never, *later) == max(always, now)
        assert (always >= now) == (c <= p / (p + n * (1 - p)))
        cases += 1
    print("planning cases", cases)
    for n in (1, 2, 3, 4, 10):
        print(n, "always / never / learn", *policies(n, F(1, 2), F(1, 4))[:3])

    # With no free information, identical protected prefixes. Let lambda be
    # the probability of ever trying without protection. Equal type priors.
    for risk in grid:
        for guess in grid:  # probability of guessing positive gain on no trial
            safe_correct = risk + (1 - risk) * (1 - guess)
            risky_correct = risk + (1 - risk) * guess
            assert (safe_correct + risky_correct) / 2 == (1 + risk) / 2
    print("type accuracy at conditional risk 0, 1/2, 1:", F(1, 2), F(3, 4), F(1))


if __name__ == "__main__":
    main()
