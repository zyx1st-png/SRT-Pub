"""Rational inequalities for the archived C2 recursion. No experiment is run.

All recurrence assumptions are stated in Findings.md. Read only the two
published calibration records. Check bounds, never step the trajectories.
"""

from fractions import Fraction as F
from math import factorial
import json
from pathlib import Path

ARCHIVE = Path(__file__).resolve().parents[3] / "Experiments/r5_01a_stage1_mechanisms"
ZERO, ONE = F(0), F(1)
dt, g, mu, base = map(F, (".01", "1.6", ".45", ".12"))
threshold, half, b, max_w = map(F, (".012", ".5", ".68", ".95"))
factor = half * g * b


def trig_bounds(x, odd):
    """Bracket sine (odd=1) or cosine (odd=0) by consecutive partial sums."""
    assert 0 <= x <= 3 and odd in (0, 1)
    sums = [sum((-1)**j * x**(2*j + odd) / factorial(2*j + odd)
                for j in range(count)) for count in (10, 11)]
    return min(sums), max(sums)  # omitted alternating tail decreases


def feedback_upper(p, damping, quadratic):
    return p + dt * (F(".015") + quadratic * p**2 - damping * p)


def weight(w, q):
    return w + dt * (q*w*(1-w) - mu*(w-base))


def prepare(row):
    """A box valid from just after step 5950 through just before step 6000."""
    rounding = F(".00005")
    low, high, err, cap = map(F, (".643", ".646", ".096", ".012"))
    for key in ("wA", "wB"):
        assert low < row[key] - rounding < row[key] + rounding < high
    assert row["err"] + rounding <= err and row["pA"] + rounding <= cap
    # Two opposite angle moves reduce the error and cannot overshoot.
    assert 2 * dt * 6 * half * g * high**2 * half < 1
    # Weight map is increasing in both inputs, corners point inward.
    assert 1 - dt * (g + mu) > 0
    assert weight(low, g*low*(1-err**2/4)) >= low
    assert weight(high, g*high) <= high
    signal = half * g * max_w**2 * half
    assert signal == F(".361")
    assert F("1.7")*(F(".85") + F("2.5")*signal)/F(".35")**2 < 25
    # Gamma uses NEW w but OLD U. Include the mixed step 6000 too.
    assert high <= b
    assert F(".55") + F("1.85")*F(".640") - F(".10")*g*high*b > F("1.64")
    assert feedback_upper(cap, F("1.64"), 25) < cap
    # Step 6000 still uses the previously computed phiB but the reset wB.
    # No assumption on the intermediate phase is necessary.
    assert factor * high * half * cap / (cap + F(".2")) < threshold
    assert weight(low, ZERO) > F(".640") and weight(high, g*b) < F(".650")
    return cap


def window():
    """From step 6001 before the first effective phase update."""
    e = F("2.95")
    cos_lo, cos_hi = trig_bounds(e, 0)
    sin_lo, sin_hi = trig_bounds(e, 1)
    h_lo, h_hi = trig_bounds(half, 1)
    q_lo, q_hi = factor*(1+cos_lo), factor*(1+cos_hi)
    c_lo, c_hi = factor*sin_lo*h_lo, factor*sin_hi*h_hi
    assert 0 < sin_lo < sin_hi < F(".2") and q_hi < F(".01")
    assert F(".0496") < c_lo < c_hi < F(".04967")
    rlo, rhi = F(".122"), F(".123")
    assert weight(rlo, q_lo) > rlo and weight(rhi, q_hi) < rhi
    # F(w)-F(r) = (w-r) * [1-dt*mu+dt*q*(1-w-r)] for the fixed point r.
    assert 1-F(".65")-rhi > 0
    a, z = 1 - dt*mu, 1 - dt*mu + dt*F(".01")
    lower_320 = rlo + (F(".64") - rlo)*a**320
    lower_340 = rlo + (F(".64") - rlo)*a**340
    upper_340 = rhi + (F(".65") - rhi)*z**340
    assert lower_340 > F(".23")
    # Original pA remains below .025 until the window closes.
    cap = F(".025")
    # For 0 <= n < 340 use lower_340 for w[n+1] and .65 for w[n].
    assert F(".55") + F("1.85")*lower_340 - F(".10")*q_hi*F(".65") > F(".975")
    assert F("1.7")*F(".85")/F(".35")**2 < F("11.8")
    assert feedback_upper(cap, F(".975"), F("11.8")) < cap
    assert factor*F(".65")*sin_hi*half*cap/(cap+F(".2")) < threshold
    # A finite witness applied just once at step 6321 or any earlier
    # post-swap step from 6001; the upper bound holds for all p from 6341.
    probe = F(100)
    witness = factor*sin_lo*trig_bounds(half*probe/(probe+F(".2")), 1)[0]
    assert witness*lower_320 > threshold > c_hi*upper_340
    print("n=320 witness lower / n=340 ceiling upper",
          float(witness*lower_320), float(c_hi*upper_340))
    print("pre-step w bounds", float(lower_320), float(lower_340), float(upper_340))
    return cap


def terminal(row, other):
    # T3d: can also certify future nonresponse without the earlier record.
    margin = F(".00005")
    low, high = F(".05"), F(".123")
    assert low < row["wA"] - margin < row["wA"] + margin < high
    err = row["err"]
    assert F("2.949") < err-margin and err+margin < F("2.951")
    # 3.14 < pi < 22/7; sin(pi-e) < .2 and 1-cos(pi-e) < .02.
    assert F("3.14") > err+margin and F(22, 7) - (err-margin) < F(".2")
    assert weight(low, ZERO) > low
    assert weight(high, factor*F(".02")) < high
    assert factor*high*F(".2")*half < F(".0067") < threshold
    # T3c: same interface, different history and weight parameters.
    assert F("2.549") < other["err"] - margin < other["err"] + margin < F("2.551")
    assert F(".151") < other["wA"] - margin < other["wA"] + margin < F(".152")
    assert other["pA"] + margin < F(".036")
    assert factor*F(".152")*half*F(".036")/F(".236") < threshold
    assert trig_bounds(F("2.551"), 1)[0] > half
    assert factor*F(".151")*half*trig_bounds(F(5, 12), 1)[0] > threshold
    print("T3d invariant upper / T3c possible next update", float(factor*high*F(".2")*half), True)


if __name__ == "__main__":
    data = json.loads((ARCHIVE / "results_calibrated.json").read_text(),
                      parse_float=F)["model_c2_cross_org"]
    frozen = data["same_initial_state_H_asym_T3d_void_awakening"]
    delayed = data["parameter_viscosity_delay_T3c_T1000"]
    initial_cap = prepare(frozen["pre_t59_5"])
    later_cap = window()
    assert initial_cap < later_cap
    terminal(frozen["end_t160"], delayed["t160"])
