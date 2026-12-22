"""Tests.md, question 3. Exact arithmetic. All allocations are constructed examples."""

from fractions import Fraction as F
from itertools import product
from math import ceil


def joint(x, y, m):
    # #1240 run_model_p6 with coefficients expressed as rationals.
    cohesion = -(1 - x**2)**2 - (1 - y**2)**2
    contrast = (x - y)**2 / F(4)
    return cohesion + (-F(3, 4) * (1 - m)**2 + F(4, 5) * m**2) * contrast - m**2 / 5


def fixed(m):
    return -F(3, 4) + F(3, 2) * m - F(3, 20) * m**2


def free(m, bounded):
    """Max over settings at a fixed m. Derivation in Findings.md."""
    gain = fixed(m) + m**2 / 5
    peak = max(gain, F(0))
    return peak + (0 if bounded else peak**2 / 8) - m**2 / 5


TIMES = range(21)
M = tuple(F(t, 20) for t in TIMES)
TOTAL = tuple(map(fixed, M))


def first(predicate):
    return next((t for t in TIMES if predicate(t)), None)


def history(rho):
    """Lowest attainable allocation to one person, simultaneously at all times."""
    start, end = TOTAL[0], TOTAL[-1]
    low = []
    for v in TOTAL:
        a = max(start / 2 + rho * (v - start), end / 2 - (1 - rho) * (end - v))
        assert a == v / 2 - (F(1, 2) - rho) * min(v - start, end - v)
        low.append(a)
    return low


def check_path(path, rho):
    assert path[0] == TOTAL[0] / 2 and path[-1] == TOTAL[-1] / 2
    for t in range(1, len(TOTAL)):
        share = (path[t] - path[t - 1]) / (TOTAL[t] - TOTAL[t - 1])
        assert rho <= share <= 1 - rho


def messages(v, low):
    """Least number of transfer amounts. None means no finite list suffices."""
    if low >= 0:
        return 1
    if v <= 0:
        return None
    return ceil((v - 2 * low) / v)


def check_cover(v, low, count):
    """A possible A-allocation x is covered by transfer d if 0 <= x + d <= v."""
    if low >= 0:
        assert v - low >= low and count == 1
        return
    width = v - 2 * low
    assert (count - 1) * v < width <= count * v  # length lower bound
    step = -2 * low / (count - 1)
    # Equal spacing of the permitted amounts. First and last intervals
    # hit both endpoints, and no gap occurs between consecutive intervals.
    assert step <= v
    right = low
    for j in range(count):
        delta = -low - j * step
        assert abs(delta) <= -low
        assert -delta <= right
        right = v - delta
    assert right == v - low


def original():
    assert joint(0, 0, M[0]) == -2 and joint(-1, -1, M[0]) == 0
    assert all(joint(-1, 1, m) == fixed(m) for m in M)
    grid = next(i for i in range(1001) if fixed(F(i, 1000)) >= 0)
    assert grid == 528
    assert all(x < y for x, y in zip(TOTAL, TOTAL[1:]))
    unchanged = first(lambda t: TOTAL[t] >= 0)
    same_m = first(lambda t: TOTAL[t] >= joint(-1, -1, M[t]))
    print("grid / vs initial yielding / vs same-progress yielding", grid, unchanged, same_m)
    assert (unchanged, same_m) == (11, 10)
    for t in (6, 10, 11, 20):
        print("step / requested pair / yield / bounded max / free max", t, TOTAL[t],
              joint(-1, -1, M[t]), free(M[t], True), free(M[t], False))
    # Independent check of the analytic maximum on a finite subset.
    for x, y in product((F(i, 8) for i in range(-10, 11)), repeat=2):
        for m in M:
            assert joint(x, y, m) <= free(m, max(abs(x), abs(y)) <= 1)
    for bounded in (True, False):
        assert first(lambda t: free(M[t], bounded) > 0) == 11
        assert max(free(m, bounded) for m in M[:7]) == 0


def main():
    original()
    assert messages(F(0), F(-1, 10)) is None
    assert messages(F(0), F(0)) == 1
    for rho in (F(0), F(1, 4), F(1, 2)):
        lo = history(rho)
        hi = [v - x for v, x in zip(TOTAL, lo)]
        for share in (F(i, 8) for i in range(9)):
            check_path([share * x + (1 - share) * y for x, y in zip(lo, hi)], rho)
        counts = [messages(v, x) for v, x in zip(TOTAL, lo)]
        for t, count in enumerate(counts):
            if count is not None:
                check_cover(TOTAL[t], lo[t], count)
        print("rho", rho, "low, high at 11", lo[11], hi[11])
        print("messages at t=11..20", counts[11:])
        print("first guaranteed for bits 0..5",
              [first(lambda t: counts[t] is not None and counts[t] <= 2**b) for b in range(6)])
        print("first with exact reports for caps 0, 1/20, 1/10, 1/5, 1",
              [first(lambda t: TOTAL[t] >= 0 and lo[t] >= -cap)
               for cap in (0, F(1, 20), F(1, 10), F(1, 5), 1)])
        serial = [(t + (n - 1).bit_length(), t) for t, n in enumerate(counts) if n is not None]
        print("fixed serial (finish, stop building)", [p for p in serial if p[0] == min(serial)[0]])


def online_width(rho, alphabet, t):
    """Before each report widen by the feasible increment, then divide evenly."""
    width = F(0)
    for i in range(1, t + 1):
        width = (width + (1 - 2 * rho) * (TOTAL[i] - TOTAL[i - 1])) / alphabet
    return width


def unavoidable_span(rho, alphabet, start, t):
    """Finite adversarial construction allowing arbitrary causal encoders.

    Start with an equal split at 'start'. Every succession of allowed shares
    in this suffix can still reach equal endpoints. Each distinct partial sum
    has at least one history. Sumsets with an arithmetic progression grow by
    at least its size minus one. Some report must retain at least 1/alphabet
    of these different sums. Count only those histories, and continue.
    """
    assert TOTAL[t] - TOTAL[start] <= TOTAL[-1] - TOTAL[t]
    step = F(1, 32000)
    size = 1
    for i in range(start + 1, t + 1):
        spread = (1 - 2 * rho) * (TOTAL[i] - TOTAL[i - 1])
        extra = spread / step
        assert extra.denominator == 1
        size = ceil((size + extra) / alphabet)
    return (size - 1) * step


def simultaneous():
    for rho in (F(0), F(1, 4)):
        # Even with a perfectly known split up through step 7, one bit per
        # new increment cannot suffice at 11. Two bits can, as can one at 12.
        lower = unavoidable_span(rho, 2, 7, 11)
        upper = online_width(rho, 4, 11)
        delayed = online_width(rho, 2, 12)
        assert upper <= TOTAL[11] < lower and delayed <= TOTAL[12]
        print("parallel rho / 1-bit lower at 11 / 2-bit upper at 11 / 1-bit upper at 12",
              rho, lower, upper, delayed)

def stop_by(rho, finish, alphabet):
    """Stop with the actual allocation observed. Stopping time is public.

    At each step the set that can be guaranteed is an initial interval of
    residual shortfall s = high - actual. If continuation does not already
    guarantee all cases, its best coverage length cannot increase backwards.
    See Findings.md for the matching bound for arbitrary policies.
    """
    reach = F(0)
    for t in range(finish, 10, -1):
        width = (1 - 2 * rho) * (TOTAL[-1] - TOTAL[t])
        remain = width - reach
        assert remain > 0 or rho == F(1, 2)
        count = alphabet**(finish - t)
        reach += count * TOTAL[t]
        if reach >= width:
            return t, max(1, ceil(remain / TOTAL[t]))
    return None


def timing_signal():
    for rho, stop_only, serial in [(F(0), 15, 14), (F(1, 4), 13, 13), (F(1, 2), 11, 11)]:
        for alphabet, target in ((1, stop_only), (2, serial)):
            assert first(lambda end: stop_by(rho, end, alphabet) is not None) == target
            print("public stop: rho / alphabet / finish / (first stop, amounts there)",
                  rho, alphabet, target, stop_by(rho, target, alphabet))


if __name__ == "__main__":
    main()
    simultaneous()
    timing_signal()
