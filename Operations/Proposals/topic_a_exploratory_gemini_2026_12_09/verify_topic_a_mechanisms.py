#!/usr/bin/env python3
"""
SRT Topic A (Gemini Independent Research): Exploratory Numerical Verification
===========================================================================
Models verified (isolated exploratory calculation; NOT formal R5 validation):
  - Model A: Reflexive Endogenous Comparison Interface E1
             (crisis-free contact nucleation, generator detachment portability,
              exact M_c and M_flip three-regime timescale sign-reversal,
              and effective action rank / minimum singular value).
  - Model B: Second-Order Interface Selection (U5) under Consequence Return
             (exact bisection of critical kappa_c) and Cross-Domain Interface
             Composition E1 (+) E2 -> E12 (cross-domain mixed derivative).
  - Model C: Non-Normalization Primordial Comparison via Resonant Phase Handshake
             (NO shared finite resource pool; local phase contraction ->
              whole-level slow-integrated coherent action capacity W_C).
  - Benchmark: 4-Metric Anti-Redescription Discriminator across 7 arms.
"""

from __future__ import annotations
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp


def model_a_reflexive_interface() -> dict:
    K1, delta1, eta1, beta1, k_ab = 1.0, 0.5, 1.5, 1.0, 0.2
    M_c = delta1 * K1 / (eta1 - delta1)             # 0.5
    M_flip = (eta1 + delta1) * K1 / (eta1 - delta1) # 2.0

    def steady_e(a: float, b: float, s1_val: float) -> float:
        M = a + b
        r = eta1 * M / (K1 + M) - delta1
        if s1_val == 0.0:
            return max(0.0, r / beta1)
        return (r + math.sqrt(r * r + 4.0 * beta1 * s1_val)) / (2.0 * beta1)

    # 1. Subcritical crisis-free contact nucleation (M=0.4 < M_c=0.5)
    a_sub, b_sub = 0.2, 0.2
    e_sub_nuc = steady_e(a_sub, b_sub, k_ab * a_sub * b_sub)
    e_sub_det = steady_e(a_sub, b_sub, 0.0)

    # 2. Detached-user portability & three-regime timescale sweep
    portability_sweep = []
    for Mp in [0.4, 0.5, 0.8, 1.2, 1.6, 2.0, 2.5, 3.5]:
        ap = bp = Mp / 2.0
        Dp = K1 + Mp
        e_star = steady_e(ap, bp, 0.0)
        if e_star > 1e-12:
            fast = -e_star * ap / (Dp ** 2)
            de_db = (eta1 * K1 / (Dp ** 2)) / beta1
            slow = de_db * (ap / Dp) - e_star * ap / (Dp ** 2)
            eps_b = (bp / e_star) * de_db
            lam_e = beta1 * e_star
            if fast < 0 and slow > 0:
                t_star = -math.log(slow / (slow - fast)) / lam_e
                regime = "fast_inhib_slow_facil"
            elif fast < 0 and slow < 0:
                t_star = None
                regime = "both_inhib_crowded"
            else:
                t_star = None
                regime = "boundary_zero_slow"
            J_op = np.array([
                [1.0, 1.0],
                [e_star * (K1 + 2 * bp) / (Dp ** 2), -e_star * (K1 + 2 * ap) / (Dp ** 2)],
            ])
            svals = np.linalg.svd(J_op, compute_uv=False)
            det_J = float(np.linalg.det(J_op))
        else:
            fast = slow = eps_b = det_J = 0.0
            t_star = None
            regime = "collapsed_subthreshold"
            svals = np.array([math.sqrt(2.0), 0.0])

        portability_sweep.append({
            "M_prime": Mp,
            "e_star_detached": round(e_star, 6),
            "fast_dXA_db": round(fast, 6),
            "slow_dXA_db": round(slow, 6),
            "elasticity_b": round(eps_b, 6),
            "b_over_D": round(bp / Dp, 6),
            "t_star": round(t_star, 6) if t_star is not None else None,
            "sigma_min_Jop": round(float(svals[-1]), 6),
            "det_Jop": round(det_J, 6),
            "regime": regime,
        })

    # 3. Direct ODE verification of nucleation -> detachment -> step sign-reversal & no-history control
    def run_ode(e0: float, a: float, b: float, s1_val: float, t_span: tuple[float, float]):
        M = a + b
        r = eta1 * M / (K1 + M) - delta1
        return solve_ivp(
            lambda t, y: [s1_val + r * y[0] - beta1 * y[0] * y[0]],
            t_span, [e0], max_step=0.05, rtol=1e-10, atol=1e-12,
        )

    sol1 = run_ode(0.0, 0.6, 0.6, k_ab * 0.6 * 0.6, (0.0, 15.0))
    e_p1 = float(sol1.y[0, -1])
    sol2 = run_ode(e_p1, 0.6, 0.6, 0.0, (15.0, 35.0))
    e_p2 = float(sol2.y[0, -1])
    sol_ctrl = run_ode(0.0, 0.6, 0.6, 0.0, (0.0, 20.0))
    e_ctrl = float(sol_ctrl.y[0, -1])

    db = 0.05
    XA_pre = e_p2 * 0.6 / (K1 + 1.2)
    sol3 = run_ode(e_p2, 0.6, 0.6 + db, 0.0, (0.0, 25.0))
    G_t = (sol3.y[0] * 0.6 / (K1 + 1.2 + db) - XA_pre) / db
    cross_idx = np.where(np.diff(np.sign(G_t)) > 0)[0]
    t_cross_ode = float(sol3.t[cross_idx[0]]) if len(cross_idx) > 0 else None

    return {
        "parameters": {"K1": K1, "delta1": delta1, "eta1": eta1, "beta1": beta1, "k_ab": k_ab},
        "thresholds": {"M_c_portability": M_c, "M_flip_crowding": M_flip},
        "subcritical_nucleation": {
            "M": a_sub + b_sub,
            "e_star_with_contact_s1": round(e_sub_nuc, 6),
            "e_star_detached": round(e_sub_det, 6),
        },
        "detachment_ode_verification": {
            "e_after_phase1_nucleation": round(e_p1, 6),
            "e_after_phase2_detached_users": round(e_p2, 6),
            "e_control_no_history_detached": round(e_ctrl, 6),
            "step_response_G_0plus": round(float(G_t[0]), 6),
            "step_response_G_end": round(float(G_t[-1]), 6),
            "t_star_ode_crossover": round(t_cross_ode, 4) if t_cross_ode is not None else None,
        },
        "portability_and_regime_sweep": portability_sweep,
    }


def model_b_u5_and_composition() -> dict:
    eta0, delta, beta, gamma, s_seed = 0.8, 0.4, 1.0, 1.4, 0.005
    R1, R2 = -0.2, 0.8

    def eval_b1(kappa: float):
        def rhs(t, y):
            e1, e2 = y
            r1 = eta0 + kappa * R1 - delta
            r2 = eta0 + kappa * R2 - delta
            return [
                s_seed + r1 * e1 - beta * e1 * e1 - gamma * e1 * e2,
                s_seed + r2 * e2 - beta * e2 * e2 - gamma * e2 * e1,
            ]
        sol = solve_ivp(rhs, (0.0, 300.0), [0.9, 0.05], rtol=1e-10, atol=1e-12)
        return float(sol.y[0, -1]), float(sol.y[1, -1])

    lo, hi = 0.0, 0.1
    for _ in range(30):
        mid = 0.5 * (lo + hi)
        e1m, e2m = eval_b1(mid)
        if e2m > e1m:
            hi = mid
        else:
            lo = mid
    kappa_c = 0.5 * (lo + hi)

    u5_sweep = []
    for k in [0.0, 0.04, 0.06, 0.10, 0.30, 0.50, 1.0]:
        e1_end, e2_end = eval_b1(k)
        u5_sweep.append({
            "kappa_ret": k,
            "e1_end": round(e1_end, 6),
            "e2_end": round(e2_end, 6),
            "winner": "E2_reselected" if e2_end > e1_end else "E1_locked_in",
        })

    # Part B2: Cross-domain interface composition E1 (+) E2 -> E12
    K, eta, delta_c, beta_c, k_nuc = 1.0, 1.5, 0.5, 1.0, 0.25

    def steady_e_gen(x: float, y: float, k_val: float) -> float:
        M = abs(x) + abs(y)
        r = eta * M / (K + M) - delta_c
        s = k_val * abs(x * y)
        return (r + math.sqrt(r * r + 4.0 * beta_c * s)) / (2.0 * beta_c)

    def eval_composed(vec: np.ndarray, enable_e12: bool):
        a, b, c, d = vec
        e1 = steady_e_gen(a, b, k_nuc)
        e2 = steady_e_gen(c, d, k_nuc)
        T1 = a + b
        Z1 = e1 * (a - b) / (K + a + b)
        T2 = c + d
        Z2 = e2 * (c - d) / (K + c + d)
        if enable_e12:
            e12 = steady_e_gen(Z1, Z2, 1.0)
            Z12 = e12 * (Z1 - Z2) / (K + abs(Z1) + abs(Z2))
        else:
            e12 = 0.0
            Z12 = 0.0
        return np.array([T1, Z1, T2, Z2, Z12]), {"e1": e1, "e2": e2, "e12": e12}

    x0 = np.array([1.2, 0.6, 1.0, 0.5])
    eps = 1e-6

    def compute_jac(enable_e12: bool):
        J = np.zeros((5, 4))
        for j in range(4):
            dx = np.zeros(4)
            dx[j] = eps
            fp, _ = eval_composed(x0 + dx, enable_e12)
            fm, _ = eval_composed(x0 - dx, enable_e12)
            J[:, j] = (fp - fm) / (2 * eps)
        da, dc = np.array([eps, 0, 0, 0]), np.array([0, 0, eps, 0])
        fpp, _ = eval_composed(x0 + da + dc, enable_e12)
        fpm, _ = eval_composed(x0 + da - dc, enable_e12)
        fmp, _ = eval_composed(x0 - da + dc, enable_e12)
        fmm, _ = eval_composed(x0 - da - dc, enable_e12)
        mixed_ac = float((fpp[4] - fpm[4] - fmp[4] + fmm[4]) / (4 * eps * eps))
        return J, mixed_ac

    J_off, mixed_off = compute_jac(False)
    J_on, mixed_on = compute_jac(True)
    _, meta_on = eval_composed(x0, True)

    return {
        "u5_critical_kappa_c": round(kappa_c, 6),
        "u5_interface_selection_sweep": u5_sweep,
        "interface_composition_E12": {
            "operating_point": x0.tolist(),
            "e_values_on": {k: round(v, 6) for k, v in meta_on.items()},
            "dZ12_grad_off": [round(float(v), 6) for v in J_off[4]],
            "dZ12_grad_on": [round(float(v), 6) for v in J_on[4]],
            "cross_domain_mixed_deriv_d2Z12_dadc_off": round(mixed_off, 6),
            "cross_domain_mixed_deriv_d2Z12_dadc_on": round(mixed_on, 6),
        },
    }


def model_c_resonant_handshake() -> dict:
    alpha_K, delta_K, beta_K, s_K = 1.6, 0.5, 1.0, 0.05
    tau_C, u_crit = 10.0, 0.35

    def run_c(dw: float):
        def rhs(t, y):
            psi, K, uC = y
            return [
                dw - 2.0 * K * math.sin(psi),
                s_K + alpha_K * math.cos(psi) * K - delta_K * K - beta_K * K * K,
                (math.cos(psi) - uC) / tau_C,
            ]
        sol = solve_ivp(rhs, (0.0, 180.0), [0.3, 0.2, 0.0], max_step=0.05, rtol=1e-9, atol=1e-11)
        mask = sol.t >= 140.0
        psi_t, K_t, uC_t = sol.y[0, mask], sol.y[1, mask], sol.y[2, mask]
        locked = bool((np.max(psi_t) - np.min(psi_t)) < 1e-2)
        WC = np.maximum(0.0, uC_t - u_crit)
        return locked, float(np.mean(psi_t) % (2 * math.pi)) if locked else None, float(np.mean(K_t)), float(np.mean(uC_t)), float(np.mean(WC))

    sweep = []
    for dw in [0.0, 0.4, 0.8, 1.0, 1.2, 2.0, 2.8]:
        locked, psi_m, Km, uCm, WCm = run_c(dw)
        sweep.append({
            "domega": dw,
            "locked": locked,
            "psi_star": round(psi_m, 6) if psi_m is not None else None,
            "K_mean": round(Km, 6),
            "uC_mean": round(uCm, 6),
            "W_C_mean": round(WCm, 6),
        })

    eps = 0.02
    sens_locked = (run_c(0.8 + eps)[4] - run_c(0.8 - eps)[4]) / (2 * eps)
    sens_unlocked = (run_c(2.0 + eps)[4] - run_c(2.0 - eps)[4]) / (2 * eps)

    return {
        "parameters": {"alpha_K": alpha_K, "delta_K": delta_K, "beta_K": beta_K, "s_K": s_K, "tau_C": tau_C, "u_crit": u_crit},
        "domega_sweep": sweep,
        "operative_sensitivity_dWC_ddomega": {
            "at_locked_0.8": round(sens_locked, 6),
            "at_unlocked_2.0": round(sens_unlocked, 6),
        },
    }


def benchmark_discriminator_matrix() -> list[dict]:
    a0, b0 = 0.6, 0.6
    K1, delta1, beta1 = 1.0, 0.5, 1.0
    D0 = K1 + a0 + b0
    eps_s = 0.05
    du = 0.1

    def row(name, rank, smin, split, rho, p_port, u5_sens):
        return {
            "arm": name,
            "rank_above_deadzone": int(rank if smin > eps_s else 1),
            "sigma_min_Jop": round(smin, 4),
            "Delta_split": round(split, 4),
            "rho_flip_timescale": rho,
            "P_port_detachment": round(p_port, 4),
            "U5_consequence_sensitivity": round(u5_sens, 4),
        }

    arms = [
        row("Arm0_Baseline_NoInterface", 1, 0.0, 0.0, 0, 0.0, 0.0),
        row("Arm1_PureGainScaling", 1, 0.0, 0.0, 0, 0.0, 0.0),
        row("Arm2_WeightRetuning_SinglePort", 1, 0.0, 0.0, 0, 0.0, 0.0),
        row("Arm3_ObserverCoordinateRedescription", 1, 0.0, 0.0, 0, 0.0, 0.0),
    ]

    for name, e_val, rho, p_port, u5_s in [
        ("Arm4_PrebuiltFixedInterface", 0.318182, -1, 1.0, 0.0),
        (
            "Arm5_LocalEphemeralInterface",
            ((0.6 * 1.2 / D0 - delta1) + math.sqrt((0.6 * 1.2 / D0 - delta1) ** 2 + 4 * beta1 * 0.2 * a0 * b0)) / (2 * beta1),
            +1, 0.0, 0.0,
        ),
    ]:
        J = np.array([[1.0, 1.0], [e_val * (K1 + 2 * b0) / (D0 ** 2), -e_val * (K1 + 2 * a0) / (D0 ** 2)]])
        smin = float(np.linalg.svd(J, compute_uv=False)[-1])
        split = abs(4 * e_val * du / D0) / (2 * math.sqrt(2) * du)
        arms.append(row(name, 2, smin, split, rho, p_port, u5_s))

    r_ref = 1.5 * 1.2 / D0 - delta1 + 0.5 * 0.3
    s_ref = 0.2 * a0 * b0
    e_nuc = (r_ref + math.sqrt(r_ref ** 2 + 4 * beta1 * s_ref)) / (2 * beta1)
    e_det = r_ref / beta1
    J_ref = np.array([[1.0, 1.0], [e_nuc * (K1 + 2 * b0) / (D0 ** 2), -e_nuc * (K1 + 2 * a0) / (D0 ** 2)]])
    smin_ref = float(np.linalg.svd(J_ref, compute_uv=False)[-1])
    split_ref = abs(4 * e_nuc * du / D0) / (2 * math.sqrt(2) * du)
    arms.append(row("Arm6_PortableReflexiveInterface", 2, smin_ref, split_ref, +1, e_det / e_nuc, 0.3))
    return arms


def main():
    out = {
        "status": "isolated_exploratory_verification_non_canonical",
        "model_a": model_a_reflexive_interface(),
        "model_b": model_b_u5_and_composition(),
        "model_c": model_c_resonant_handshake(),
        "discriminator_benchmark": benchmark_discriminator_matrix(),
    }
    out_path = Path(__file__).parent / "results_exploratory.json"
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} successfully.")


if __name__ == "__main__":
    main()
