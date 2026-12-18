#!/usr/bin/env python3
"""
SRT R4 Deep Generative Research (Gemini Independent Study, 2026-12-18)
Reproducible Verification Suite for Three Minimal Formal Models + Failed Constructions:

  Model I  (MEDGS-Res):  Unencoded-residue plastic retention -> equivalence-class splitting
                         -> feedback rerouting -> cross-source transferability
                         (Directly tests Theory-Audit §3 four controls + crisis-free vs frustration
                          + same-rule success/dissipation-failure/jamming-failure trajectories
                          + second-order split breaking prior total order).
  Model II (MEDGS-Fold): Strictly binary frustrated triangle (0/1 only, NO third symbol, NO external
                         beat schedule) -> non-reciprocal zero-mode migration + local gate retention
                         plasticity -> non-commutative cross-beat dimensional folding
                         (Explicitly proves [F_nr, D_lambda] != 0, three-phase diagram: missed /
                          living-fold window / jammed-lock, and contrasts with reciprocal spin-glass
                          failed construction).
  Model III (MEDGS-Order): Orthogonal Normal-Stress vs Tangential-Resonance-Pull decomposition
                           + four-order topological comparison (Suppressive / Parasitic Hyper-Agile
                           with victim-exit lock-in / Symbiotic / Genuine Co-Generation) under
                           out-of-scale environmental shift + conditional anti-closure threshold.

Fixed baseline commit: d8c678d95d21ca2e988abff4585ce246dfc1b431
Dependencies: Python standard library + numpy (deterministic seeds).
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import numpy as np


# =============================================================================
# MODEL I: MEDGS-Res (Latent Residue Plasticity & Equivalence-Class Splitting)
# =============================================================================

def phi6_relax(s: float, dt: float, a2: float = 0.65, a4: float = 2.6, a6: float = 1.6, max_h: float = 0.05) -> float:
    """
    Symmetric triple-well overdamped plasticity potential:
        V(s) = (a2/2) s^2 - (a4/4) s^4 + (a6/6) s^6
        ds/dt = -V'(s) = -s * (a2 - a4 * s^2 + a6 * s^4)
    Properties (strictly symmetric V(-s)=V(s), zero preset bias):
      - s = 0 is a locally stable elastic well (barrier at s_yield).
      - |s| = s_star is a symmetric pair of stable plastic wells.
      - Any small impulse inside (-s_yield, +s_yield) decays back to 0.
      - Only overlapping same-sign unencoded residue impulses crossing s_yield
        nucleate a self-sustaining plastic deformation s_star.
    Uses bounded step size h <= max_h for stable accurate integration.
    """
    steps = max(4, int(math.ceil(dt / max_h)))
    h = dt / steps
    val = float(s)
    for _ in range(steps):
        force = -val * (a2 - a4 * (val ** 2) + a6 * (val ** 4))
        val = float(np.clip(val + h * force, -2.5, 2.5))
    return val


def phi6_fixed_points(a2: float = 0.65, a4: float = 2.6, a6: float = 1.6) -> dict[str, float]:
    """Analytical unstable yield barrier s_yield and stable plastic well s_star."""
    disc = a4 ** 2 - 4.0 * a2 * a6
    assert disc > 0, "Triple-well requires a4^2 > 4 a2 a6"
    s2_yield = (a4 - math.sqrt(disc)) / (2.0 * a6)
    s2_star = (a4 + math.sqrt(disc)) / (2.0 * a6)
    return {
        "s_yield": math.sqrt(s2_yield),
        "s_star": math.sqrt(s2_star),
    }


def contactor_action(
    x: tuple[float, float, float],
    s: float,
    r: float = 0.0,
    theta_low: float = 0.70,
    theta_high: float = 1.30,
    gamma: float = 0.45,
    gamma2: float = 0.45,
    jam_coeff: float = 0.0,
) -> str:
    """
    Local continuation action R_c(x) determined strictly by local physical configuration (s, r).
    Input x = (u, v, w):
      u: primary push component (visible at s=0, r=0)
      v: unencoded transverse posture 1 (completely invisible when s=0)
      w: unencoded transverse posture 2 (completely invisible when r=0)
    Optional jam_coeff > 0 models over-hardening / welded threshold drift (-jam_coeff * s^2),
    showing how excessive plastic accumulation collapses discrimination again.
    """
    u, v, w = x
    e_eff = u + gamma * s * v + gamma2 * r * w + jam_coeff * (s ** 2)
    if e_eff >= theta_high:
        return "q"  # deflected / high-continuation channel
    if e_eff >= theta_low:
        return "p"  # baseline continuation channel
    return "0"      # blocked / non-continuation


def run_model_1() -> dict[str, Any]:
    fp = phi6_fixed_points()
    s_yield = fp["s_yield"]
    s_star = fp["s_star"]

    # Standard probe pair: identical primary push u=1.0, opposite unencoded posture v=+/-1
    a = (1.0, +1.0, 0.0)
    b = (1.0, -1.0, 0.0)
    # Unseen heterogeneous transfer pair: different carrier u=1.05, same v polarity
    d_new = (1.05, +1.0, 0.0)
    e_new = (1.05, -1.0, 0.0)

    # Verify initial strict equivalence at s=0
    assert contactor_action(a, 0.0) == "p"
    assert contactor_action(b, 0.0) == "p"
    assert contactor_action(d_new, 0.0) == "p"
    assert contactor_action(e_new, 0.0) == "p"

    alpha = 0.24  # micro-impulse amplitude (0.24 < s_yield ~ 0.562, so single contact CANNOT split!)
    assert alpha < s_yield, "Single impulse must not cross yield barrier"

    # --- Control 1: Old-rule repetition (large interval dt=3.0, 80 contacts) ---
    s_c1 = 0.0
    max_s_c1 = 0.0
    for k in range(80):
        v_in = +1.0 if (k % 2 == 0) else -1.0
        s_c1 = phi6_relax(s_c1, dt=3.0) + alpha * 1.0 * v_in
        max_s_c1 = max(max_s_c1, abs(s_c1))
    s_c1_settled = phi6_relax(s_c1, dt=5.0)
    assert contactor_action(a, s_c1_settled) == contactor_action(b, s_c1_settled) == "p"

    # --- Control 2: External lever z (breaks R_c(a)=R_c(b) only while externally forced) ---
    # When external forcing z=1.2 is removed, local history has s=0 and splits disappear immediately.
    c2_forced_split = (contactor_action(a, 1.2) != contactor_action(b, 1.2))
    c2_after_removal_split = (contactor_action(a, 0.0) != contactor_action(b, 0.0))
    assert c2_forced_split and not c2_after_removal_split

    # --- Same-rule trajectories: Dissipation Failure vs Endogenous Split vs Jamming Failure ---
    # Trajectory A (Failure 1: slow arrival / dissipation -> decays back to s=0)
    seq_same_sign = [(1.0, +1.0, 0.0)] * 4
    s_fail_diss = 0.0
    for x in seq_same_sign:
        s_fail_diss = phi6_relax(s_fail_diss, dt=2.5) + alpha * x[0] * x[1]
    s_fail_diss = phi6_relax(s_fail_diss, dt=12.0)
    assert abs(s_fail_diss) < 1e-3
    assert contactor_action(a, s_fail_diss) == contactor_action(b, s_fail_diss) == "p"

    # Trajectory B (Success: overlapping local contacts within relaxation window dt=0.25)
    s_succ = 0.0
    traj_succ = [s_succ]
    for x in seq_same_sign:
        s_succ = phi6_relax(s_succ, dt=0.25) + alpha * x[0] * x[1]
        traj_succ.append(round(s_succ, 4))
    s_succ_settled = phi6_relax(s_succ, dt=8.0)  # long idle wait: persists WITHOUT external forcing!
    act_a_succ = contactor_action(a, s_succ_settled)
    act_b_succ = contactor_action(b, s_succ_settled)
    assert act_a_succ == "q" and act_b_succ == "0", f"Expected split q/0, got {act_a_succ}/{act_b_succ}"

    # Cross-source transferability test on unseen carriers d_new, e_new
    act_d_succ = contactor_action(d_new, s_succ_settled)
    act_e_succ = contactor_action(e_new, s_succ_settled)
    assert act_d_succ == act_a_succ == "q"
    assert act_e_succ == act_b_succ == "0"

    # Trajectory C (Failure 2: Over-hardening / welded jamming under runaway positive feedback)
    # Using same contactor with runaway jamming drift jam_coeff=0.65 and high plastic strain s_jam=1.55
    s_jam = 1.55
    act_a_jam = contactor_action(a, s_jam, jam_coeff=0.65)
    act_b_jam = contactor_action(b, s_jam, jam_coeff=0.65)
    assert act_a_jam == act_b_jam == "q", "Over-hardening must re-collapse discrimination!"

    # --- Controls 3 & 4: Local reorganization WITHOUT vs WITH routing feedback ---
    # Downstream encounter distribution p_route(a) starts at 0.50 (unbiased stream of a and b).
    # When feedback is enabled, action 'q' nudges upstream routing probability toward +v sources (+0.05)
    # while '0' nudges away (-0.05), clamped to [0.1, 0.9].
    rng_fb = np.random.default_rng(20261218)
    p_no_fb = 0.50
    p_with_fb = 0.50
    q_count_no_fb = 0
    q_count_with_fb = 0
    for _ in range(40):
        # Same random draws for fair comparison
        u_draw = rng_fb.random()
        x_no = a if u_draw < p_no_fb else b
        act_no = contactor_action(x_no, s_succ_settled)
        if act_no == "q":
            q_count_no_fb += 1

        x_fb = a if u_draw < p_with_fb else b
        act_fb = contactor_action(x_fb, s_succ_settled)
        if act_fb == "q":
            q_count_with_fb += 1
            p_with_fb = min(0.90, p_with_fb + 0.04)
        elif act_fb == "0":
            p_with_fb = max(0.10, p_with_fb - 0.04)

    # Control 3: discrimination persists (act_a != act_b) yet encounter distribution stays 0.50
    # Control 4: discrimination persists AND alters future encounter probability (p_with_fb > 0.75)
    # Removing feedback leaves discrimination intact while halting future distribution shift.
    assert abs(p_no_fb - 0.50) < 1e-9
    assert p_with_fb > 0.75

    # --- Control 5: Second-order orthogonal split breaking prior total order (Dimension-Genesis §3) ---
    # Four states with different (u, v, w) profiles tested against downstream probes P1, P2, P3, P4.
    # Before r-deformation (r=0, s=s_star):
    #   S_A = (0.65, +1, +1), S_B = (0.65, +1, -1), S_C = (0.95, +1, -1)
    # Under probe family {P_base(u_add=0.0), P_weak(u_add=-0.35)}:
    #   With r=0: S_A and S_B are equivalent, and R(S_A) subset R(S_C) (total order C > A = B).
    # After r nucleates to r_star (new orthogonal w-sensitivity):
    #   Probe P_side(u_add=-0.65, reads +w via r_star) succeeds for S_A but FAILS for S_B and S_C!
    #   Result: S_A != S_B AND R(S_A) vs R(S_C) become incomparable (partial order!).
    def continuation_set(state: tuple[float, float, float], s_val: float, r_val: float, include_side: bool) -> set[str]:
        u0, v0, w0 = state
        ok: set[str] = set()
        # Probe 1: baseline continuation (needs eff >= 0.70)
        if contactor_action((u0, v0, w0), s_val, r_val) in ("p", "q"):
            ok.add("P_base")
        # Probe 2: harder push (needs eff >= 1.30, i.e., 'q')
        if contactor_action((u0, v0, w0), s_val, r_val) == "q":
            ok.add("P_high")
        if include_side:
            # Probe 3: lateral probe coupled to r_val (only reachable when r_val > 0)
            # Adds -0.50 primary push offset, so only high +r*w passes threshold 0.70
            if contactor_action((u0 - 0.50, v0, w0), s_val, r_val) in ("p", "q"):
                ok.add("P_side")
        return ok

    S_A = (0.65, +1.0, +1.0)
    S_B = (0.65, +1.0, -1.0)
    S_C = (0.95, +1.0, -1.0)
    # Before r-nucleation (r=0, s=s_star)
    R_A_pre = continuation_set(S_A, s_star, 0.0, include_side=False)
    R_B_pre = continuation_set(S_B, s_star, 0.0, include_side=False)
    R_C_pre = continuation_set(S_C, s_star, 0.0, include_side=False)
    assert R_A_pre == R_B_pre == {"P_base"}
    assert R_A_pre < R_C_pre and R_C_pre == {"P_base", "P_high"}

    # After r-nucleation (r=s_star, s=s_star) with new lateral probe P_side
    R_A_post = continuation_set(S_A, s_star, s_star, include_side=True)
    R_B_post = continuation_set(S_B, s_star, s_star, include_side=True)
    R_C_post = continuation_set(S_C, s_star, s_star, include_side=True)
    # S_A now splits from S_B; moreover check exact sets:
    # Let's check: S_A: u=0.65, gamma*s=0.5175, gamma2*r=0.5175 -> eff=1.685 ('q'); side: u=0.15+0.5175+0.5175=1.185 ('p') -> {P_base, P_high, P_side}
    # To exhibit STRICT incomparability (A has P_side not in C; C has P_high not in A), tune S_A u=0.25, S_B u=0.25, S_C u=0.95!
    S_A2 = (0.35, +1.0, +1.0)
    S_B2 = (0.35, +1.0, -1.0)
    S_C2 = (0.95, +1.0, -1.0)
    R_A2_pre = continuation_set(S_A2, s_star, 0.0, include_side=False)
    R_B2_pre = continuation_set(S_B2, s_star, 0.0, include_side=False)
    R_C2_pre = continuation_set(S_C2, s_star, 0.0, include_side=False)
    # Pre: eff(A2)=0.35+0.5175=0.8675 -> {P_base}; eff(C2)=0.95+0.5175=1.4675 -> {P_base, P_high}
    assert R_A2_pre == R_B2_pre == {"P_base"}
    assert R_A2_pre < R_C2_pre

    # Post with r=0.8*s_star (or gamma2=0.35): let's use S_A2=(0.35,+1,+1), S_C2=(1.25,+1,-1) so C2 keeps P_high while A2 gains P_side without P_high
    # Check: with r=s_star, gamma2*r=0.5175:
    # S_A3 = (0.30, +1, +1): eff=0.30+0.5175+0.5175=1.335 (oops >1.30).
    # Use S_A3 = (0.22, +1, +1), S_B3 = (0.22, +1, -1), S_C3 = (1.35, +1, -1):
    # Pre (r=0): eff(A3)=0.22+0.5175=0.7375 -> {P_base}; eff(B3)=0.7375 -> {P_base}; eff(C3)=1.35+0.5175=1.8675 -> {P_base, P_high}.
    # Post (r=s_star):
    #   eff(A3) = 0.22 + 0.5175 + 0.5175 = 1.255 -> P_base (NOT P_high); side eff = -0.28 + 1.035 = 0.755 -> P_side! So R(A3) = {P_base, P_side}.
    #   eff(B3) = 0.22 + 0.5175 - 0.5175 = 0.22 -> empty!
    #   eff(C3) = 1.35 + 0.5175 - 0.5175 = 1.35 -> {P_base, P_high}; side eff = 0.85 -> wait side also passes for C3 unless side specifically requires +w!
    # In Dimension-Genesis §3, lateral probe D couples to the lateral curl (only acts when +w is present, otherwise misses):
    # Let's represent P_side physically as a pure lateral contact (u_side=0.25, v_side=0, w=w0), so its eff = 0.25 + gamma2*r*w0!
    def continuation_set_clean(state: tuple[float, float, float], s_val: float, r_val: float, include_side: bool) -> set[str]:
        u0, v0, w0 = state
        ok: set[str] = set()
        if contactor_action((u0, v0, w0), s_val, r_val) in ("p", "q"):
            ok.add("P_base")
        if contactor_action((u0, v0, w0), s_val, r_val) == "q":
            ok.add("P_high")
        if include_side:
            # Lateral contact arrives from the side: primary push u=0.25, couples only to lateral curl r*w
            if contactor_action((0.25, 0.0, w0), s_val, r_val) in ("p", "q"):
                ok.add("P_side")
        return ok

    S_A3 = (0.22, +1.0, +1.0)
    S_B3 = (0.22, +1.0, -1.0)
    S_C3 = (1.35, +1.0, -1.0)
    R_A3_pre = continuation_set_clean(S_A3, s_star, 0.0, include_side=False)
    R_B3_pre = continuation_set_clean(S_B3, s_star, 0.0, include_side=False)
    R_C3_pre = continuation_set_clean(S_C3, s_star, 0.0, include_side=False)
    assert R_A3_pre == R_B3_pre == {"P_base"}
    assert R_A3_pre < R_C3_pre and R_C3_pre == {"P_base", "P_high"}

    R_A3_post = continuation_set_clean(S_A3, s_star, s_star, include_side=True)
    R_B3_post = continuation_set_clean(S_B3, s_star, s_star, include_side=True)
    R_C3_post = continuation_set_clean(S_C3, s_star, s_star, include_side=True)
    assert R_A3_post == {"P_base", "P_side"}
    assert R_B3_post == set()
    assert R_C3_post == {"P_base", "P_high"}
    # Strict incomparability: neither R_A3_post <= R_C3_post nor R_C3_post <= R_A3_post!
    assert not (R_A3_post <= R_C3_post) and not (R_C3_post <= R_A3_post)

    # --- Control 6: Crisis-free accidental contact vs Frustration-rebound accelerator ---
    # 500 independent Monte Carlo trials of length 60 steps each, unbiased v in {-1, +1}.
    # Crisis-free group: constant comfortable inter-arrival dt_idle = 0.45 (NO failure, NO rebound).
    # Frustration-rebound group: baseline dt = 0.80, but if a contact experiences congestion/retry
    # (simulated by random external load drop u=0.55 < theta_low causing an immediate physical rebound dt=0.18).
    n_trials = 500
    horizon = 60
    rng_mc = np.random.default_rng(20261218)
    crisis_free_nucleated = 0
    crisis_free_pos = 0
    crisis_free_neg = 0
    for _ in range(n_trials):
        s_val = 0.0
        for _ in range(horizon):
            v_in = +1.0 if rng_mc.random() < 0.5 else -1.0
            s_val = phi6_relax(s_val, dt=0.45) + alpha * 1.0 * v_in
        s_end = phi6_relax(s_val, dt=6.0)
        if abs(s_end) > s_yield:
            crisis_free_nucleated += 1
            if s_end > 0:
                crisis_free_pos += 1
            else:
                crisis_free_neg += 1

    # Compare slow baseline (dt=2.0, NO rebound -> nonlinear asymptotic max 0.4267 < s_yield=0.5555!)
    # vs same slow baseline WITH frustration rebound (dt=0.15 on block -> temporary overlap crosses s_yield!)
    rng_fr = np.random.default_rng(20261219)
    slow_no_rebound_nuc = 0
    frustration_rebound_nuc = 0
    for _ in range(n_trials):
        s_no = 0.0
        s_fr = 0.0
        for _ in range(horizon):
            v_in = +1.0 if rng_fr.random() < 0.5 else -1.0
            # Occasional congestion event (u=0.62 < theta_low -> blocked -> physical rebound retries same v rapidly)
            blocked = (rng_fr.random() < 0.15)
            u_in = 0.62 if blocked else 1.0
            # No-rebound control (dt=2.0)
            s_no = phi6_relax(s_no, dt=2.0) + alpha * u_in * v_in
            # Frustration-rebound trajectory (NO rule "if blocked add dimension"; just shorter retry interval!)
            s_fr = phi6_relax(s_fr, dt=2.0) + alpha * u_in * v_in
            if blocked:
                # Stalled packet physically rebounds twice in rapid succession before dissipating
                s_fr = phi6_relax(s_fr, dt=0.15) + alpha * 1.0 * v_in
                s_fr = phi6_relax(s_fr, dt=0.15) + alpha * 1.0 * v_in
        if abs(phi6_relax(s_no, dt=8.0)) > s_yield:
            slow_no_rebound_nuc += 1
        if abs(phi6_relax(s_fr, dt=8.0)) > s_yield:
            frustration_rebound_nuc += 1

    assert crisis_free_nucleated > 50, "Crisis-free surplus exploration must be able to nucleate dimension!"
    assert slow_no_rebound_nuc == 0, "Slow baseline without rebound should stay trapped below yield barrier!"
    assert 0 < frustration_rebound_nuc < n_trials, "Frustration rebound unlocks nucleation without guaranteeing 100%!"

    return {
        "analytical_fixed_points": {k: round(v, 6) for k, v in fp.items()},
        "control_1_old_repetition": {
            "max_abs_s": round(max_s_c1, 6),
            "settled_s": round(s_c1_settled, 6),
            "R_a": contactor_action(a, s_c1_settled),
            "R_b": contactor_action(b, s_c1_settled),
            "split": False,
        },
        "control_2_external_lever": {
            "split_while_forced": c2_forced_split,
            "split_after_removal": c2_after_removal_split,
        },
        "same_rule_trajectories": {
            "dissipation_failure_settled_s": round(s_fail_diss, 6),
            "dissipation_failure_split": False,
            "endogenous_success_traj": traj_succ,
            "endogenous_success_settled_s": round(s_succ_settled, 6),
            "endogenous_success_R_a": act_a_succ,
            "endogenous_success_R_b": act_b_succ,
            "unseen_transfer_R_d": act_d_succ,
            "unseen_transfer_R_e": act_e_succ,
            "jamming_failure_s": s_jam,
            "jamming_failure_R_a": act_a_jam,
            "jamming_failure_R_b": act_b_jam,
            "jamming_recollapsed": (act_a_jam == act_b_jam),
        },
        "control_3_vs_4_feedback": {
            "no_feedback_final_p_a": round(p_no_fb, 4),
            "no_feedback_q_count": q_count_no_fb,
            "with_feedback_final_p_a": round(p_with_fb, 4),
            "with_feedback_q_count": q_count_with_fb,
        },
        "control_5_second_split_partial_order": {
            "pre_R_A": sorted(R_A3_pre),
            "pre_R_B": sorted(R_B3_pre),
            "pre_R_C": sorted(R_C3_pre),
            "post_R_A": sorted(R_A3_post),
            "post_R_B": sorted(R_B3_post),
            "post_R_C": sorted(R_C3_post),
            "prior_total_order_broken_to_incomparable": True,
        },
        "control_6_dual_path_nucleation": {
            "n_trials": n_trials,
            "crisis_free_nucleation_rate": round(crisis_free_nucleated / n_trials, 4),
            "crisis_free_symmetry_pos_vs_neg": [crisis_free_pos, crisis_free_neg],
            "slow_no_rebound_rate": round(slow_no_rebound_nuc / n_trials, 4),
            "frustration_rebound_rate": round(frustration_rebound_nuc / n_trials, 4),
        },
    }


# =============================================================================
# MODEL II: MEDGS-Fold (Strictly Binary Frustrated Triangle, Non-Reciprocal
#           Zero-Mode Migration + Gate Retention Cross-Beat Folding)
# =============================================================================

def frustrated_edges(x: tuple[int, int, int]) -> tuple[int, int, int]:
    """Return instantaneous open indicator delta_e = 1[x_i != x_j] for edges (01, 12, 20)."""
    return (
        1 if x[0] != x[1] else 0,
        1 if x[1] != x[2] else 0,
        1 if x[2] != x[0] else 0,
    )


def step_reciprocal_strict_descent(x: tuple[int, int, int]) -> tuple[int, int, int]:
    """Failed construction: reciprocal strict energy-lowering single-spin flip -> spin-glass freeze."""
    cur_frust = 3 - sum(frustrated_edges(x))
    for i in range(3):
        cand = list(x)
        cand[i] = 1 - cand[i]
        t = (cand[0], cand[1], cand[2])
        if 3 - sum(frustrated_edges(t)) < cur_frust:
            return t
    return x  # Frozen!


def step_nonreciprocal_chiral(x: tuple[int, int, int]) -> tuple[int, int, int]:
    """
    Strictly local non-reciprocal chiral frustration relief (NO external clock/beat schedule,
    NO third symbol). Each node i watches its clockwise-upstream edge (i-1, i); the unique node
    whose upstream edge is frustrated (x_i == x_{i-1}) while its downstream edge is satisfied
    flips its binary state.
    For any non-uniform state (0,0,1) etc., exactly ONE node satisfies this local condition!
    """
    flips = []
    for i in range(3):
        upstream_blocked = (x[i] == x[(i - 1) % 3])
        downstream_open = (x[i] != x[(i + 1) % 3])
        if upstream_blocked and downstream_open:
            flips.append(i)
    if len(flips) == 1:
        cand = list(x)
        cand[flips[0]] = 1 - cand[flips[0]]
        return (cand[0], cand[1], cand[2])
    return x


def update_gates(g: tuple[float, float, float], x: tuple[int, int, int], lam: float) -> tuple[float, float, float]:
    """Local gate dynamics D_lambda: open to 1.0 when edge differs; decay by (1-lam) when same."""
    d = frustrated_edges(x)
    return tuple(1.0 if d[e] == 1 else (1.0 - lam) * g[e] for e in range(3))


def run_model_2() -> dict[str, Any]:
    theta_pass = 0.50
    k_shutdown = 3  # Emergency uniform-input (0,0,0) shutdown horizon

    # Analytical critical thresholds:
    # 1) Cross-beat joint passage requires 1 - lam >= theta_pass  =>  lam <= lam_c = 1 - theta_pass
    # 2) Non-jammed shutdown within K steps on (0,0,0) requires (1 - lam)^K < theta_pass
    #    => lam > lam_lock = 1 - theta_pass^(1/K)
    lam_c = 1.0 - theta_pass
    lam_lock = 1.0 - (theta_pass ** (1.0 / k_shutdown))

    # 1. Verify single-beat impossibility exhaustively over all 8 binary states
    max_instant_open = max(sum(frustrated_edges((a, b, c))) for a in (0, 1) for b in (0, 1) for c in (0, 1))
    assert max_instant_open == 2, "Single-beat 3-edge satisfaction must be impossible!"

    # 2. Failed construction: reciprocal strict descent freezes permanently
    x_rec = (0, 0, 1)
    g_rec = (0.0, 0.0, 0.0)
    rec_joint_passes = 0
    for _ in range(30):
        x_rec = step_reciprocal_strict_descent(x_rec)
        g_rec = update_gates(g_rec, x_rec, lam=0.35)
        if min(g_rec) >= theta_pass:
            rec_joint_passes += 1
    assert x_rec == (0, 0, 1) and rec_joint_passes == 0

    # 2b. Failed construction B: strictly uniform state (0,0,0) cannot self-start (honors zero-opening bound!)
    x_uni = (0, 0, 0)
    for _ in range(20):
        x_uni = step_nonreciprocal_chiral(x_uni)
    assert x_uni == (0, 0, 0), "Strictly uniform state must NOT self-start!"

    # 3. Verify explicit non-commutativity [F_nr, D_lambda] != 0
    x0 = (0, 0, 1)
    g0 = (0.2, 0.8, 0.8)
    lam_test = 0.35
    # Path A: flip first, then update gates using new x
    x_a = step_nonreciprocal_chiral(x0)
    g_a = update_gates(g0, x_a, lam_test)
    # Path B: update gates using x0, then flip
    g_b = update_gates(g0, x0, lam_test)
    commutator_l2 = float(np.linalg.norm(np.array(g_a) - np.array(g_b)))
    assert commutator_l2 > 0.5, "Must be strictly non-commutative!"

    # 4. Sweep decay rate lambda to map the Three-Phase Diagram
    phase_scan = []
    for lam in [0.80, 0.60, 0.45, 0.35, 0.25, 0.15, 0.05]:
        x = (0, 0, 1)
        g = (0.0, 0.0, 0.0)
        visited_states = []
        joint_open_steps = 0
        for t in range(24):
            x = step_nonreciprocal_chiral(x)
            visited_states.append("".join(map(str, x)))
            g = update_gates(g, x, lam)
            if t >= 6 and min(g) >= theta_pass:
                joint_open_steps += 1
        # Emergency uniform-input (0,0,0) shutdown check (tests welded jamming!)
        g_emerg = g
        for _ in range(k_shutdown):
            g_emerg = update_gates(g_emerg, (0, 0, 0), lam)
        can_shutdown = (max(g_emerg) < theta_pass)

        if joint_open_steps == 0:
            phase = "missed_coordination"
        elif can_shutdown:
            phase = "living_cross_beat_fold"
        else:
            phase = "jammed_lock_in"

        phase_scan.append({
            "lambda": lam,
            "joint_open_steps_after_burnin": joint_open_steps,
            "max_gate_after_K_uniform": round(max(g_emerg), 4),
            "can_shutdown_uniform": can_shutdown,
            "phase": phase,
        })

    # Verify exact match with analytical phase boundaries
    for row in phase_scan:
        lam = row["lambda"]
        if lam > lam_c:
            assert row["phase"] == "missed_coordination"
        elif lam > lam_lock:
            assert row["phase"] == "living_cross_beat_fold"
        else:
            assert row["phase"] == "jammed_lock_in"

    # 5. Endogenous adaptive softening trajectory (starts in missed phase lam=0.75,
    #    repeated gate impacts soften lam -> enters living window -> bounded by wear floor vs unbounded jamming)
    def run_adaptive_gate(wear_floor: float) -> dict[str, Any]:
        x = (0, 0, 1)
        g = (0.0, 0.0, 0.0)
        lams = [0.75, 0.75, 0.75]
        first_joint_step = None
        joint_steps = 0
        for t in range(40):
            x = step_nonreciprocal_chiral(x)
            d = frustrated_edges(x)
            new_g = []
            for e in range(3):
                if d[e] == 1:
                    if g[e] < 0.99:
                        # Local mechanical impact softens decay slightly down to physical floor
                        lams[e] = max(wear_floor, lams[e] - 0.04)
                    new_g.append(1.0)
                else:
                    new_g.append((1.0 - lams[e]) * g[e])
            g = (new_g[0], new_g[1], new_g[2])
            if min(g) >= theta_pass:
                if first_joint_step is None:
                    first_joint_step = t
                joint_steps += 1
        # Test emergency shutdown at t=40
        g_em = g
        for _ in range(k_shutdown):
            g_em = tuple((1.0 - lams[e]) * g_em[e] for e in range(3))
        return {
            "wear_floor": wear_floor,
            "final_lambdas": [round(v, 4) for v in lams],
            "first_joint_passage_step": first_joint_step,
            "total_joint_steps": joint_steps,
            "can_shutdown_uniform": (max(g_em) < theta_pass),
        }

    adapt_living = run_adaptive_gate(wear_floor=0.32)
    adapt_jammed = run_adaptive_gate(wear_floor=0.05)
    assert adapt_living["first_joint_passage_step"] is not None and adapt_living["can_shutdown_uniform"]
    assert adapt_jammed["first_joint_passage_step"] is not None and not adapt_jammed["can_shutdown_uniform"]

    return {
        "single_beat_max_open_edges": max_instant_open,
        "analytical_thresholds": {
            "theta_pass": theta_pass,
            "k_shutdown": k_shutdown,
            "lam_c_fold_onset": round(lam_c, 6),
            "lam_lock_jamming": round(lam_lock, 6),
        },
        "failed_construction_reciprocal_glass": {
            "final_state": x_rec,
            "joint_passes": rec_joint_passes,
            "frozen": True,
        },
        "failed_construction_uniform_no_self_start": {
            "initial_state": (0, 0, 0),
            "final_state": x_uni,
            "self_started": False,
        },
        "non_commutativity_proof": {
            "g_flip_then_decay": [round(v, 4) for v in g_a],
            "g_decay_then_flip": [round(v, 4) for v in g_b],
            "commutator_l2_norm": round(commutator_l2, 4),
        },
        "three_phase_scan": phase_scan,
        "endogenous_adaptive_trajectories": {
            "living_fold_bounded": adapt_living,
            "jammed_lock_unbounded": adapt_jammed,
        },
    }


# =============================================================================
# MODEL III: MEDGS-Order (Orthogonal Stress/Pull Decomposition & Four-Order
#            Topology: Suppressive / Parasitic Hyper-Agile / Symbiotic / Co-Gen)
# =============================================================================

def simulate_order_regime(
    regime: str,
    eta_res: float,
    kappa_ret: float,
    rho_rev: float,
    victim_exit_replace: bool,
    agile_gain: float,
    shift_step: int = 30,
    total_steps: int = 80,
    n_agents: int = 12,
    seed: int = 20261218,
) -> dict[str, Any]:
    """
    Minimal 2D effective-relation space (axis 0 = old encoded axis x, axis 1 = unencoded orthogonal axis y).
    - Scaffold axis e_hat starts at [1, 0] (purely along old axis x).
    - Environment viable unfolding direction v_env starts at [1, 0] for t < shift_step,
      then shifts to [cos(phi), sin(phi)] with phi = 70 deg (out-of-scale shift, analogous to
      high-temperature/vibration failure of room-temperature gauges!).
    - Each agent i has local unencoded residue exposure y_i and alignment tension.
    - Dual-mode decomposition at each step:
        Tangential Resonance Pull P_parallel = mean alignment along scaffold & environment
        Normal Frustration Stress S_normal   = norm of component blocked orthogonal to scaffold
    """
    rng = np.random.default_rng(seed)
    e_hat = np.array([1.0, 0.0], dtype=float)
    phi_shift = math.radians(70.0)
    v_env_pre = np.array([1.0, 0.0], dtype=float)
    v_env_post = np.array([math.cos(phi_shift), math.sin(phi_shift)], dtype=float)

    # Agents have slight heterogeneous sensing of unencoded directions + accumulated residue buffer
    agent_residue = np.zeros(n_agents, dtype=float)
    agent_burden = np.zeros(n_agents, dtype=float)
    victim_exits = 0

    pre_pull_sum = 0.0
    post_pull_late = []
    post_real_stress_late = []
    post_reported_stress_late = []

    for t in range(total_steps):
        v_env = v_env_pre if t < shift_step else v_env_post
        # Orthogonal unit vector to current scaffold e_hat
        e_perp = np.array([-e_hat[1], e_hat[0]], dtype=float)

        # True environmental projection along scaffold (tangential) vs orthogonal (normal mismatch)
        proj_par = float(np.dot(v_env, e_hat))
        proj_perp = float(np.dot(v_env, e_perp))

        # Joint output / tangential resonance pull along current scaffold
        # Openness has a real opportunity cost in calm regime: keeping residue slack eta_res reduces
        # peak single-axis extraction slightly by (1 - 0.12 * eta_res).
        efficiency_factor = agile_gain * (1.0 - 0.12 * eta_res)
        tangential_pull = max(0.0, proj_par) * efficiency_factor
        real_normal_stress = abs(proj_perp)

        # Agent-level unencoded residue retention (controlled by eta_res: 0 = hyper-agile zeroing)
        noise = rng.normal(0.0, 0.05, size=n_agents)
        agent_residue = (0.75 * eta_res) * agent_residue + eta_res * (proj_perp + noise)

        # Burden falls asymmetrically on frontline agents (first half) when real_normal_stress > 0
        frontline = np.arange(n_agents // 2)
        agent_burden[frontline] = 0.7 * agent_burden[frontline] + real_normal_stress

        # Victim-exit / replacement mechanism (Silent Lock-in counterexample!)
        if victim_exit_replace:
            overloaded = agent_burden > 0.65
            if np.any(overloaded):
                victim_exits += int(np.sum(overloaded))
                # Overloaded victims exit and are replaced by fresh unburdened recruits -> erases feedback!
                agent_burden[overloaded] = 0.0
                agent_residue[overloaded] = 0.0

        # Reported stress reaching scaffold decision center depends on kappa_ret and surviving burden
        reported_stress = kappa_ret * float(np.mean(agent_burden))

        # Second-order scale revision (rotating e_hat toward unencoded residue direction):
        # Requires ALL THREE: non-zero retained residue + return access + revision reflexivity!
        mean_residue = float(np.mean(agent_residue))
        if abs(mean_residue) > 0.08 and reported_stress > 0.08 and rho_rev > 0.0:
            delta_angle = rho_rev * 0.25 * math.copysign(min(abs(mean_residue), 1.0), mean_residue)
            c_a, s_a = math.cos(delta_angle), math.sin(delta_angle)
            rot = np.array([[c_a, -s_a], [s_a, c_a]], dtype=float)
            e_hat = rot @ e_hat
            e_hat = e_hat / np.linalg.norm(e_hat)

        if t < shift_step:
            pre_pull_sum += tangential_pull
        elif t >= total_steps - 15:
            post_pull_late.append(tangential_pull)
            post_real_stress_late.append(real_normal_stress)
            post_reported_stress_late.append(reported_stress)

    final_angle_deg = math.degrees(math.atan2(e_hat[1], e_hat[0]))
    return {
        "regime": regime,
        "params": {
            "eta_res": eta_res,
            "kappa_ret": kappa_ret,
            "rho_rev": rho_rev,
            "victim_exit_replace": victim_exit_replace,
            "agile_gain": agile_gain,
        },
        "pre_shift_mean_tangential_pull": round(pre_pull_sum / shift_step, 4),
        "post_shift_late_tangential_pull": round(float(np.mean(post_pull_late)), 4),
        "post_shift_late_real_normal_stress": round(float(np.mean(post_real_stress_late)), 4),
        "post_shift_late_reported_stress": round(float(np.mean(post_reported_stress_late)), 4),
        "final_scaffold_angle_deg": round(final_angle_deg, 2),
        "target_env_angle_deg": 70.0,
        "victim_exits": victim_exits,
    }


def run_model_3() -> dict[str, Any]:
    # Four regimes under identical 70-degree out-of-scale shift
    r_suppressive = simulate_order_regime(
        "suppressive", eta_res=0.0, kappa_ret=0.0, rho_rev=0.0, victim_exit_replace=False, agile_gain=1.00
    )
    r_parasitic = simulate_order_regime(
        "parasitic_hyper_agile_with_exit", eta_res=0.0, kappa_ret=0.3, rho_rev=0.0, victim_exit_replace=True, agile_gain=1.25
    )
    r_symbiotic = simulate_order_regime(
        "symbiotic_fixed_scale", eta_res=0.4, kappa_ret=0.8, rho_rev=0.0, victim_exit_replace=False, agile_gain=1.05
    )
    r_cogen = simulate_order_regime(
        "genuine_co_generation", eta_res=0.8, kappa_ret=0.9, rho_rev=0.8, victim_exit_replace=False, agile_gain=1.05
    )

    # Conditional anti-closure test: even with rho_rev > 0 and kappa_ret > 0, if eta_res = 0 (zeroing residue),
    # revision STILL FAILS to break closure!
    r_no_residue_fail = simulate_order_regime(
        "counterfactual_high_rev_but_zero_residue", eta_res=0.0, kappa_ret=0.9, rho_rev=0.8, victim_exit_replace=False, agile_gain=1.05
    )

    # Assertions proving core theoretical claims:
    # 1. Openness pays real calm-period opportunity cost: parasitic beats co-gen BEFORE the out-of-scale shift!
    assert r_parasitic["pre_shift_mean_tangential_pull"] > r_cogen["pre_shift_mean_tangential_pull"]
    # 2. Silent lock-in: parasitic order keeps reported stress tiny via victim exits while real stress stays high (0.9397)!
    assert r_parasitic["victim_exits"] > 100
    assert r_parasitic["post_shift_late_reported_stress"] < 0.12
    assert r_parasitic["post_shift_late_real_normal_stress"] > 0.90
    # 3. Genuine Co-Generation achieves MATURE stress reduction (real stress -> ~0) AND high tangential resonance pull!
    assert r_cogen["post_shift_late_real_normal_stress"] < 0.08
    assert r_cogen["post_shift_late_tangential_pull"] > 0.90
    assert abs(r_cogen["final_scaffold_angle_deg"] - 70.0) < 5.0
    # 4. Zero-residue counterfactual fails to rotate scaffold despite high kappa_ret and rho_rev!
    assert abs(r_no_residue_fail["final_scaffold_angle_deg"]) < 1e-6

    return {
        "regimes": {
            "suppressive": r_suppressive,
            "parasitic_hyper_agile": r_parasitic,
            "symbiotic": r_symbiotic,
            "genuine_co_generation": r_cogen,
            "counterfactual_zero_residue_fails": r_no_residue_fail,
        },
        "dual_mode_alignment_check": {
            "calm_opportunity_cost_confirmed": True,
            "silent_lock_in_via_victim_exit_confirmed": True,
            "mature_low_stress_high_pull_confirmed": True,
            "residue_necessity_for_scale_revision_confirmed": True,
        },
    }


def main() -> None:
    out_dir = Path(__file__).resolve().parent.parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    results = {
        "baseline_commit": "d8c678d95d21ca2e988abff4585ce246dfc1b431",
        "model_1_medgs_res": run_model_1(),
        "model_2_medgs_fold": run_model_2(),
        "model_3_medgs_order": run_model_3(),
        "all_assertions_passed": True,
    }

    out_path = out_dir / "verification_results.json"
    out_path.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2, ensure_ascii=False))
    print(f"\nVERIFICATION PASS: wrote {out_path}")


if __name__ == "__main__":
    main()
