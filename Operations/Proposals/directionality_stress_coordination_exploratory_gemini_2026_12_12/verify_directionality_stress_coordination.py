#!/usr/bin/env python3
"""
Isolated Exploratory Computational Verification for SRT Independent Deepening Research:
Primordial Directionality, Perception, Stress, and Generative Coordination (Gemini, 2026-12-12)

BOUNDARY DISCLAIMER:
- Pure Python 3 standard-library deterministic exploratory calculations.
- Strictly exploratory (`claim_mode: candidate`). NOT formal empirical proof, NOT R5 verification,
  and does NOT touch any sealed validation data or canonical files.
- Tests three toy mathematical constructions linking #1211 (non-commutative operations & holonomy),
  #1212 (directional perception, Stress, aging, resonance/handshake, open empowerment),
  and #1213 (local directional sections & orthogonal susceptibility).
"""

import json
import math
from pathlib import Path


def mat_vec(M, v):
    return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]


def mat_mul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(m)) for j in range(p)] for i in range(n)]


def vec_norm(v):
    return math.sqrt(sum(x * x for x in v))


def vec_sub(a, b):
    return [x - y for x, y in zip(a, b)]


def vec_add(a, b):
    return [x + y for x, y in zip(a, b)]


def vec_scale(s, v):
    return [s * x for x in v]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


# ==============================================================================
# MODEL G: Two-Step Directional Perception & Mature vs. Ossified Stress Reduction
# ==============================================================================
def run_model_g():
    """
    Demonstrates:
    1. Epistemic Prediction Error (within existing scaffold V) can be ZERO while
       Directional Stress S_true = (I - Pi_V)(e - r) is strictly NON-ZERO.
    2. Closed/Ossified reduction drives orthogonal susceptibility lambda_perp -> 0,
       making Perceived Stress -> 0 while True Stress remains high and responsiveness collapses.
    3. Mature/Generative reduction keeps lambda_perp > 0 and rotates/lifts the scaffold V
       toward the expected direction, genuinely reducing BOTH True Stress and Perceived Stress
       while preserving open responsiveness.
    """
    # 3D ambient space: current scaffold spans x-y plane (e3 = [0,0,1] is unrealized orthogonal direction)
    # Reality r = [1.0, 0.0, 0.0], Prediction p = [1.0, 0.0, 0.0] (zero local prediction error!)
    # Expectation e = [0.6, 0.0, 0.8] (unit vector angled 53.13 deg into unrealized z-direction)
    r = [1.0, 0.0, 0.0]
    p = [1.0, 0.0, 0.0]
    e = [0.6, 0.0, 0.8]

    pred_error_norm = vec_norm(vec_sub(p, r))

    # Helper: scaffold characterized by tilt angle phi in x-z plane (phi=0 -> x-y plane; phi=atan2(0.8,0.6) -> aligned with e)
    # Basis of 2D scaffold subspace V(phi): b1 = [cos(phi), 0, sin(phi)], b2 = [0, 1, 0]
    # Orthogonal normal to scaffold: n(phi) = [-sin(phi), 0, cos(phi)]
    def scaffold_stress(phi):
        n_vec = [-math.sin(phi), 0.0, math.cos(phi)]
        # Component of expected direction e blocked by current scaffold V(phi)
        # (equivalently ||(I - Pi_{V(phi)}) (e - r(phi))|| since reality r(phi) lies in V(phi))
        blocked_amp = dot(e, n_vec)
        return abs(blocked_amp)

    # Also compute directional angle between scaffold principal axis b1(phi) and expectation e
    def angle_deg(phi):
        b1 = [math.cos(phi), 0.0, math.sin(phi)]
        cos_th = max(-1.0, min(1.0, dot(b1, e) / (vec_norm(b1) * vec_norm(e))))
        return math.degrees(math.acos(cos_th))

    # Simulate 25 steps for Path A (Ossified/Closed) vs Path B (Mature/Generative)
    steps = 25
    dt = 0.2

    # Path A: Ossified scaffold — phi stays frozen (0.0), orthogonal responsiveness lambda_perp decays
    phi_a = 0.0
    lam_a = 0.5
    traj_a = []
    for t in range(steps + 1):
        s_true = scaffold_stress(phi_a)
        s_perc = lam_a * s_true
        traj_a.append({
            "step": t,
            "phi_deg": round(math.degrees(phi_a), 4),
            "angle_to_expectation_deg": round(angle_deg(phi_a), 4),
            "lambda_perp": round(lam_a, 6),
            "true_stress": round(s_true, 6),
            "perceived_stress": round(s_perc, 6),
        })
        # Closed reduction suppresses responsiveness to orthogonal stress
        lam_a = lam_a * math.exp(-0.8 * dt)

    # Path B: Mature scaffold — keeps lambda_perp open (0.5), uses perceived directional stress
    # to gradually expand/reorient scaffold (Step 1 judgment -> Step 2 coordination/lifting)
    phi_b = 0.0
    lam_b = 0.5
    target_phi = math.atan2(e[2], e[0])  # ~53.1301 deg
    traj_b = []
    for t in range(steps + 1):
        s_true = scaffold_stress(phi_b)
        s_perc = lam_b * s_true
        traj_b.append({
            "step": t,
            "phi_deg": round(math.degrees(phi_b), 4),
            "angle_to_expectation_deg": round(angle_deg(phi_b), 4),
            "lambda_perp": round(lam_b, 6),
            "true_stress": round(s_true, 6),
            "perceived_stress": round(s_perc, 6),
        })
        # Mature realignment proportional to perceived directional stress (driven by open lambda_perp)
        # Reorient phi toward target_phi (equivalently toward zero blocked tension)
        dphi = 1.6 * lam_b * (target_phi - phi_b)
        phi_b += dphi * dt

    return {
        "prediction_error_norm": round(pred_error_norm, 6),
        "initial_true_stress": traj_a[0]["true_stress"],
        "initial_angle_deg": traj_a[0]["angle_to_expectation_deg"],
        "path_a_ossified_final": traj_a[-1],
        "path_b_mature_final": traj_b[-1],
        "path_a_checkpoints": [traj_a[0], traj_a[5], traj_a[12], traj_a[25]],
        "path_b_checkpoints": [traj_b[0], traj_b[5], traj_b[12], traj_b[25]],
    }


# ==============================================================================
# MODEL H: Frustrated Discourse Sheaf, Handshake Re-tuning & Non-Commutative Lifting
# ==============================================================================
def run_model_h():
    """
    Directly bridges #1211 Construction I & II with #1212 Stress, Resonance & Handshake:
    Three positions i=1,2,3 on a triangle with scalar transition maps g12=2, g23=3, g31=-1/6.
    Holonomy H = g12 * g23 * g31 = -1 != 1 (frustrated!).
    Sheaf Dirichlet Energy (Cross-Position Stress):
      E_stress(u) = 1/2 * [ (g12*u1 - u2)^2 + (g23*u2 - u3)^2 + (g31*u3 - u1)^2 ]
    Compares 3 resolutions for unit-norm state ||u|| = 1:
    1. Frustrated Base (1D, H = -1): minimum nonzero Stress > 0 (no global common dimension H^0 = {0}).
    2. Closed Suppression (sever edge e31): perceived Stress on remaining edges = 0,
       but true hidden discrepancy on suppressed edge e31 is HUGE!
    3. Handshake Re-tuning (adjust g31 -> +1/6 so H = +1): true Stress -> 0 on all 3 edges,
       global common dimension (q, 2q, 6q) emerges.
    4. Non-Commutative Dimensional Lifting (1D -> 2D bundle where 1st coordinate preserves
       the irreducible H = -1 opposition, while 2nd coupled coordinate achieves H_lift = +1!):
       Demonstrates how an unresolvable 1D Stress obstruction generates a new coherent
       common dimension in 2D without erasing the original local opposition!
    """
    # 1. Frustrated 1D sheaf: compute sheaf Laplacian L = delta^T delta
    # delta rows:
    #   e12: [g12, -1, 0]
    #   e23: [0, g23, -1]
    #   e31: [-1, 0, g31]
    def sheaf_laplacian_1d(g12, g23, g31, include_e31=True):
        edges = [
            [g12, -1.0, 0.0],
            [0.0, g23, -1.0],
        ]
        if include_e31:
            edges.append([-1.0, 0.0, g31])
        L = [[0.0] * 3 for _ in range(3)]
        for row in edges:
            for i in range(3):
                for j in range(3):
                    L[i][j] += row[i] * row[j]
        return L, edges

    def stress_energy(edges, u):
        return 0.5 * sum(dot(row, u) ** 2 for row in edges)

    # Power iteration on (M*I - L) to find smallest eigenvalue & eigenvector of symmetric 3x3 PSD matrix L
    def smallest_eigenpair_sym(L, iters=300):
        n = len(L)
        # upper bound on largest eigenvalue via Gershgorin
        m_bound = max(sum(abs(L[i][j]) for j in range(n)) for i in range(n)) + 1.0
        A = [[(m_bound if i == j else 0.0) - L[i][j] for j in range(n)] for i in range(n)]
        v = [1.0 / math.sqrt(n)] * n
        for _ in range(iters):
            w = mat_vec(A, v)
            nrm = vec_norm(w)
            v = [x / nrm for x in w]
        lam_min = dot(v, mat_vec(L, v))
        return lam_min, v

    g12, g23, g31_frust = 2.0, 3.0, -1.0 / 6.0
    L_frust, edges_frust = sheaf_laplacian_1d(g12, g23, g31_frust, include_e31=True)
    lam_frust, u_frust = smallest_eigenpair_sym(L_frust)
    e_frust = stress_energy(edges_frust, u_frust)

    # 2. Closed Suppression: silence edge e31
    L_supp, edges_supp = sheaf_laplacian_1d(g12, g23, g31_frust, include_e31=False)
    lam_supp, u_supp = smallest_eigenpair_sym(L_supp)
    # Normalize u_supp to match unit norm and positive first component
    if u_supp[0] < 0:
        u_supp = [-x for x in u_supp]
    e_supp_perceived = stress_energy(edges_supp, u_supp)
    e_supp_true_full = stress_energy(edges_frust, u_supp)  # hidden Stress on suppressed edge!

    # 3. Handshake Re-tuning: adjust g31 from -1/6 to +1/6 (H = +1)
    L_hand, edges_hand = sheaf_laplacian_1d(g12, g23, +1.0 / 6.0, include_e31=True)
    lam_hand, u_hand = smallest_eigenpair_sym(L_hand)
    if u_hand[0] < 0:
        u_hand = [-x for x in u_hand]
    e_hand = stress_energy(edges_hand, u_hand)

    # 4. Non-Commutative / Bundle Lifting to 2D stalks (x_i, z_i)
    # Original 1D axis x_i keeps frustrated holonomy H_x = -1 via diagonal -1 twist,
    # while coupled 2D transition matrices G_ij in GL(2, R) have holonomy G31*G23*G12
    # with eigenvalues {-1, +1}: preserving the irreducible -1 opposition in base mode
    # AND generating a +1 invariant global section in the lifted direction!
    # Concrete construction:
    #   G12 = [[2, 0], [0.5, 1]]
    #   G23 = [[3, 0], [-0.25, 1]]
    #   G31 = [[-1/6, 0], [0.0, 1]]  -> wait: check eigenvalues of H_2d = G31 @ G23 @ G12
    #   H_2d = [[-1, 0], [0, 1]] when off-diagonals cancel around loop!
    # Let's make it genuinely coupled (non-diagonalizable-by-axis, non-trivial lifted section):
    #   G12 = [[2.0, 0.0], [1.0, 1.0]]
    #   G23 = [[3.0, 0.0], [-0.5, 1.0]]
    #   G31 = [[-1.0/6.0, 0.0], [0.0, 1.0]]
    # Check H_2d = G31 @ G23 @ G12:
    #   G23 @ G12 = [[6.0, 0.0], [0.0, 1.0]]  (because -0.5*2 + 1*1 = 0!)
    #   Wait: then G31 @ (G23 @ G12) = [[-1.0, 0.0], [0.0, 1.0]]!
    #   Even better: let G12, G23, G31 have nonzero upper-right coupling too, or non-trivial
    #   mixed eigenvector for lambda=+1!
    # Let's conjugate by R = [[1, 0.5], [0, 1]] (shear) so the +1 common mode mixes x and z!
    # Wait: keep x-axis frustrated in base, and couple x -> z so pure x-state generates z-component!
    G12 = [[2.0, 0.0], [0.6, 1.0]]
    G23 = [[3.0, 0.0], [-0.2, 1.0]]
    # G23 @ G12 = [[6, 0], [-0.4 + 0.6, 1]] = [[6, 0], [0.2, 1]]
    # Choose G31 = [[-1/6, 0], [-1/30, 1]] so G31 @ G23 @ G12 = [[-1, 0], [-0.2 + 0.2, 1]] = [[-1, 0], [0, 1]]
    # Now add a similarity twist S = [[1, 0.4], [0, 1]]? No, even cleaner:
    # Take the +1 eigenvector of H_2d directly! With G31 = [[-1/6, 0], [-1/30, 1]],
    # any lifted section starting at v1 = [0, 1] gives v2 = [0, 1], v3 = [0, 1].
    # Better: use a rotation-reflection / coupled 2x2 where v1 has NON-ZERO x1 AND z1!
    # Suppose H_2d = S @ diag(-1, 1) @ S^{-1} with S = [[1, 0.5], [0, 1]] -> eigenvector for +1 is [0.5, 1]!
    # Let's build G12, G23, G31 explicitly via local frame couplings:
    S = [[1.0, 0.5], [0.0, 1.0]]
    S_inv = [[1.0, -0.5], [0.0, 1.0]]
    D12 = [[2.0, 0.0], [0.0, 1.0]]
    D23 = [[3.0, 0.0], [0.0, 1.0]]
    D31 = [[-1.0 / 6.0, 0.0], [0.0, 1.0]]
    # Conjugate each by different local basis twists? Wait: if all conjugated by same S,
    # G_ij = S D_ij S^{-1} has genuine x-z coupling AND H_2d = S diag(-1, 1) S^{-1}!
    # Let's check:
    G12 = mat_mul(mat_mul(S, D12), S_inv)
    G23 = mat_mul(mat_mul(S, D23), S_inv)
    G31 = mat_mul(mat_mul(S, D31), S_inv)
    H_2d = mat_mul(G31, mat_mul(G23, G12))

    # Build 6x6 sheaf Laplacian for 2D stalks (x1,z1, x2,z2, x3,z3)
    # Constraints: G12 v1 - v2 = 0, G23 v2 - v3 = 0, G31 v3 - v1 = 0
    rows_2d = []
    # e12
    for r_idx in range(2):
        row = [0.0] * 6
        row[0], row[1] = G12[r_idx][0], G12[r_idx][1]
        row[2 + r_idx] = -1.0
        rows_2d.append(row)
    # e23
    for r_idx in range(2):
        row = [0.0] * 6
        row[2], row[3] = G23[r_idx][0], G23[r_idx][1]
        row[4 + r_idx] = -1.0
        rows_2d.append(row)
    # e31
    for r_idx in range(2):
        row = [0.0] * 6
        row[4], row[5] = G31[r_idx][0], G31[r_idx][1]
        row[0 + r_idx] = -1.0
        rows_2d.append(row)

    L_2d = [[sum(row[i] * row[j] for row in rows_2d) for j in range(6)] for i in range(6)]
    lam_2d, v_2d = smallest_eigenpair_sym(L_2d, iters=4000)
    e_2d = stress_energy(rows_2d, v_2d)
    v_exact_raw = [0.5, 1.0, 0.5, 1.0, 0.5, 1.0]
    v_exact_norm = vec_norm(v_exact_raw)
    v_exact = [x / v_exact_norm for x in v_exact_raw]
    e_2d_exact = stress_energy(rows_2d, v_exact)

    return {
        "frustrated_1d_H_minus_1": {
            "holonomy": round(g12 * g23 * g31_frust, 6),
            "min_eigenvalue": round(lam_frust, 6),
            "min_stress_energy_unit_norm": round(e_frust, 6),
            "optimal_state": [round(x, 6) for x in u_frust],
        },
        "closed_suppression_sever_e31": {
            "perceived_stress_on_kept_edges": round(e_supp_perceived, 6),
            "true_stress_including_suppressed_edge": round(e_supp_true_full, 6),
            "state": [round(x, 6) for x in u_supp],
        },
        "handshake_retuning_H_plus_1": {
            "holonomy": round(g12 * g23 * (1.0 / 6.0), 6),
            "min_eigenvalue": round(lam_hand, 8),
            "min_stress_energy_unit_norm": round(e_hand, 8),
            "global_common_section": [round(x, 6) for x in u_hand],
        },
        "non_commutative_bundle_lift_2d": {
            "holonomy_2d_matrix": [[round(x, 6) for x in row] for row in H_2d],
            "holonomy_trace": round(H_2d[0][0] + H_2d[1][1], 6),
            "holonomy_det": round(H_2d[0][0] * H_2d[1][1] - H_2d[0][1] * H_2d[1][0], 6),
            "min_eigenvalue_power_iter": round(lam_2d, 10),
            "min_stress_energy_power_iter": round(e_2d, 10),
            "exact_analytical_section_stress_energy": round(e_2d_exact, 12),
            "lifted_global_section_x1z1_x2z2_x3z3": [round(x, 6) for x in v_exact],
        },
    }


# ==============================================================================
# MODEL I: Aging Stress-Response Decoupling & Open vs. Aligned Empowerment
# ==============================================================================
def run_model_i():
    """
    Part 1 — Inflammaging-type decoupling of Chronic Burden (B) vs. Acute Responsiveness (R):
    Compares Mature Low-Stress vs. Ossified/Senescent regimes under an acute novel directional
    perturbation (pulse of misalignment P_acute = 1.0 at t=10..15).
    Shows that low acute adaptive response can arise either from mature alignment OR from
    collapsed responsiveness (high chronic burden B + low R).

    Part 2 — Exploratory Empowerment Allocation (Aligned vs. Open Empowerment, #1212 Q19-Q20):
    A fallible resource-holding position allocates budget B=1.0 across:
      - (1 - alpha_open): aligned direction (current local attractor, payoff = 1.0)
      - alpha_open: open exploration of uncomprehended orthogonal directions (k=4 candidates,
        one of which hosts a latent farther/better attractor of depth 2.5 when activated above
        threshold theta_act = 0.08).
    Sweeps alpha_open in [0.0, 0.05, 0.15, 0.35, 0.60, 0.90, 1.0] to illustrate the trade-off
    between Focus (Q01) and Openness to Uncomprehended Directions (Q20).
    """
    # Part 1: Aging decoupling
    def sim_stress_regime(B0, R0, label):
        B, R, S_acute = B0, R0, 0.0
        dt = 0.1
        peak_adaptive_action = 0.0
        post_pulse_residual_S = 0.0
        for step in range(250):
            t = step * dt
            # Acute novel perturbation between t=5 and t=8
            pulse = 1.0 if 5.0 <= t < 8.0 else 0.0
            # Adaptive utilization = R * S_acute (requires responsiveness R!)
            adaptive_action = R * S_acute
            if adaptive_action > peak_adaptive_action:
                peak_adaptive_action = adaptive_action
            # Acute misalignment evolves: driven by pulse, resolved by adaptive action + passive decay
            dS = pulse - 1.2 * adaptive_action - 0.1 * S_acute
            # Unresolved acute stress spills into chronic background burden B
            dB = 0.25 * max(0.0, S_acute - adaptive_action) - 0.15 * R * B
            S_acute = max(0.0, S_acute + dS * dt)
            B = max(0.0, B + dB * dt)
            if step == 149:  # t = 15.0 (7 time units after pulse ended)
                post_pulse_residual_S = S_acute
        return {
            "regime": label,
            "initial_chronic_burden_B": round(B0, 4),
            "responsiveness_R": round(R0, 4),
            "peak_adaptive_action": round(peak_adaptive_action, 4),
            "post_pulse_residual_stress_t15": round(post_pulse_residual_S, 4),
            "final_chronic_burden_B_t25": round(B, 4),
        }

    aging_comparison = [
        sim_stress_regime(B0=0.10, R0=0.90, label="mature_low_stress_high_responsiveness"),
        sim_stress_regime(B0=0.80, R0=0.15, label="senescent_high_chronic_burden_low_responsiveness"),
        sim_stress_regime(B0=0.10, R0=0.15, label="closed_ossified_low_initial_burden_low_responsiveness"),
    ]

    # Part 2: Open vs. Aligned Empowerment trade-off
    # Current aligned scaffold generates coherent value ~ (1 - alpha)^0.7 * 1.0 (requires focus)
    # Open margin alpha is split across K=4 uncomprehended directions; each gets alpha/4.
    # If alpha/4 >= theta_act (0.06), the latent better attractor (value 2.2) unlocks with
    # saturation curve 2.2 * (1 - exp(-6*(alpha/4 - 0.06))) * (1 - alpha)^0.35
    # (note: total loss of focus as alpha -> 1 collapses scaffold coherence!)
    K = 4
    theta_act = 0.06
    empowerment_sweep = []
    for alpha in [0.0, 0.10, 0.24, 0.35, 0.50, 0.75, 0.95, 1.0]:
        focus_retained = (1.0 - alpha) ** 0.7
        current_landscape_val = 1.0 * focus_retained
        per_open_branch = alpha / K
        if per_open_branch > theta_act and alpha < 1.0:
            # Latent new landscape unlocked, but still needs some scaffold focus to consolidate
            unlocked_val = 2.2 * (1.0 - math.exp(-8.0 * (per_open_branch - theta_act))) * ((1.0 - alpha) ** 0.35)
        else:
            unlocked_val = 0.0
        total_gen = current_landscape_val + unlocked_val
        empowerment_sweep.append({
            "alpha_open": alpha,
            "per_open_branch_budget": round(per_open_branch, 4),
            "current_scaffold_coherence": round(current_landscape_val, 4),
            "unlocked_new_landscape_capacity": round(unlocked_val, 4),
            "combined_generative_score": round(total_gen, 4),
            "regime_note": (
                "closed_lock_in" if alpha == 0.0 else
                "subthreshold_openness" if per_open_branch <= theta_act else
                "focus_collapse" if alpha >= 0.95 else
                "balanced_focus_and_openness"
            ),
        })

    return {
        "part1_aging_stress_decoupling": aging_comparison,
        "part2_empowerment_allocation_sweep": empowerment_sweep,
    }


def main():
    results = {
        "metadata": {
            "date": "2026-12-12",
            "status": "exploratory_only",
            "claim_mode": "candidate",
            "canonical": False,
            "r5_formal_verification": False,
            "description": (
                "Isolated standard-library exploratory calculations supporting Gemini's "
                "independent deepening research on primordial directionality, perception, "
                "Stress, and generative coordination (#1211 + #1212 + #1213)."
            ),
        },
        "model_g_directional_perception_and_stress_reduction": run_model_g(),
        "model_h_frustrated_sheaf_handshake_and_lifting": run_model_h(),
        "model_i_aging_decoupling_and_empowerment_sweep": run_model_i(),
    }

    out_path = Path(__file__).parent / "results_exploratory.json"
    out_path.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
