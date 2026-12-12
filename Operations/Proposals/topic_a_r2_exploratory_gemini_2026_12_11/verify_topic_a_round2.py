#!/usr/bin/env python3
"""
Isolated exploratory numerical verification for SRT Topic A Round 2 (Gemini).

Models:
  - Model D: Directional Susceptibility-Tensor Coupling (unrealized directionality & generative perception)
  - Model E: Field Coherence & Field-Relative Normalization vs. Integrable Common Dimension
  - Model F: Dynamic Selective Boundary Maintenance, Perceptual Rule Decoupling & Position Dissolution

Strictly isolated synthetic exploration (stdlib Python 3 only). Does NOT touch
any sealed R5 validation data, canonical files, or STATUS.md.
"""

import json
import math
from pathlib import Path


def rot2(deg: float):
    rad = math.radians(deg)
    c, s = math.cos(rad), math.sin(rad)
    return [[c, -s], [s, c]]


def matmul2(A, B):
    return [
        [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
        [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
    ]


def transpose2(A):
    return [[A[0][0], A[1][0]], [A[0][1], A[1][1]]]


def inv2(A):
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    if abs(det) < 1e-12:
        raise ValueError("Singular 2x2 matrix")
    return [[A[1][1] / det, -A[0][1] / det], [-A[1][0] / det, A[0][0] / det]]


def sub2(A, B):
    return [
        [A[0][0] - B[0][0], A[0][1] - B[0][1]],
        [A[1][0] - B[1][0], A[1][1] - B[1][1]],
    ]


def spectral_radius2(A):
    tr = A[0][0] + A[1][1]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    disc = tr * tr - 4.0 * det
    if disc >= 0.0:
        s = math.sqrt(disc)
        return max(abs(0.5 * (tr + s)), abs(0.5 * (tr - s)))
    return math.sqrt(max(det, 0.0))


def svd_principal_2x2(M):
    """Return (sigma_max, sigma_min, u_angle_deg) for 2x2 matrix M."""
    MT = transpose2(M)
    S = matmul2(M, MT)
    a, b, d = S[0][0], S[0][1], S[1][1]
    tr = a + d
    diff = a - d
    rad = math.sqrt(diff * diff + 4.0 * b * b)
    lam1 = max(0.5 * (tr + rad), 0.0)
    lam2 = max(0.5 * (tr - rad), 0.0)
    sigma_max = math.sqrt(lam1)
    sigma_min = math.sqrt(lam2)
    if abs(b) > 1e-12:
        vx, vy = lam1 - d, b
    else:
        vx, vy = (1.0, 0.0) if a >= d else (0.0, 1.0)
    angle = math.degrees(math.atan2(vy, vx)) % 180.0
    if angle > 90.0:
        angle -= 180.0
    return sigma_max, sigma_min, angle


def susceptibility_matrix(theta_deg: float, lam_par: float, lam_perp: float):
    R = rot2(theta_deg)
    D = [[lam_par, 0.0], [0.0, lam_perp]]
    return matmul2(matmul2(R, D), transpose2(R))


def run_model_d():
    """Model D: Susceptibility-Tensor Coupling & Co-Generated Joint Direction."""
    theta1, theta2 = 0.0, 60.0
    lam_par = 1.0
    I2 = [[1.0, 0.0], [0.0, 1.0]]

    def eval_point(g: float, lam_perp: float):
        chi1 = susceptibility_matrix(theta1, lam_par, lam_perp)
        chi2 = susceptibility_matrix(theta2, lam_par, lam_perp)
        G12 = [[g * 1.0, g * 0.45], [g * -0.25, g * 1.0]]
        G21 = [[g * 1.0, g * -0.25], [g * 0.45, g * 1.0]]
        loop = matmul2(matmul2(chi1, G12), matmul2(chi2, G21))
        rho = spectral_radius2(loop)
        M12 = matmul2(inv2(sub2(I2, loop)), chi1)
        smax, smin, ang = svd_principal_2x2(M12)
        dev_p1 = abs(ang - theta1)
        dev_p2 = min(abs(ang - theta2), abs(ang - (theta2 - 180.0)))
        anisotropy = smax / smin if smin > 1e-12 else float("inf")
        return {
            "g": g,
            "lam_perp": lam_perp,
            "loop_spectral_radius": round(rho, 6),
            "sigma_max": round(smax, 6),
            "sigma_min": round(smin, 6),
            "anisotropy_ratio": None if math.isinf(anisotropy) else round(anisotropy, 6),
            "joint_principal_angle_deg": round(ang, 4),
            "angular_deviation_from_P1_deg": round(dev_p1, 4),
            "angular_deviation_from_P2_deg": round(dev_p2, 4),
        }

    coupling_scan = [eval_point(g, 0.25) for g in [0.0, 0.30, 0.60, 0.85, 0.95]]
    rigidity_chaos_scan = [eval_point(0.85, lp) for lp in [0.0, 0.05, 0.25, 0.60, 1.00]]
    return {
        "isolated_P1_angle_deg": theta1,
        "isolated_P2_angle_deg": theta2,
        "coupling_scan_at_lam_perp_0_25": coupling_scan,
        "rigidity_to_chaos_scan_at_g_0_85": rigidity_chaos_scan,
    }


def rk4_system(deriv, y0, dt: float, steps: int):
    y = list(y0)
    n = len(y)
    for step in range(steps):
        t = step * dt
        k1 = deriv(t, y)
        k2 = deriv(t + 0.5 * dt, [y[i] + 0.5 * dt * k1[i] for i in range(n)])
        k3 = deriv(t + 0.5 * dt, [y[i] + 0.5 * dt * k2[i] for i in range(n)])
        k4 = deriv(t + dt, [y[i] + dt * k3[i] for i in range(n)])
        y = [y[i] + (dt / 6.0) * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]) for i in range(n)]
    return y


def run_model_e():
    """Model E: Integrable Common Dimension vs. Non-Integrable Field Coherence & Normalization."""
    A_int = [
        [0.0, 2.0, 1.0],
        [1.0, 0.0, 1.0],
        [1.0, 2.0, 0.0],
    ]
    loop_ratio_int = (A_int[0][1] * A_int[1][2] * A_int[2][0]) / (A_int[1][0] * A_int[2][1] * A_int[0][2])

    A_cyc = [
        [0.0, 2.0, 1.0],
        [1.0, 0.0, 2.0],
        [2.0, 1.0, 0.0],
    ]
    loop_ratio_cyc = (A_cyc[0][1] * A_cyc[1][2] * A_cyc[2][0]) / (A_cyc[1][0] * A_cyc[2][1] * A_cyc[0][2])

    d = 4.0

    def sim_e2(b_vec, y0):
        def deriv(_t, x):
            return [
                b_vec[i] - d * x[i] - sum(A_cyc[i][j] * x[j] for j in range(3) if j != i)
                for i in range(3)
            ]
        final = rk4_system(deriv, y0, dt=0.01, steps=2000)
        mean_inv = sum(final) / 3.0
        return {
            "b_vec": b_vec,
            "final_x": [round(v, 6) for v in final],
            "field_normalized_mean": round(mean_inv, 6),
        }

    normalization_tests = [
        sim_e2([7.0, 7.0, 7.0], [0.1, 2.5, -1.0]),
        sim_e2([8.5, 5.5, 7.0], [0.1, 2.5, -1.0]),
        sim_e2([10.0, 4.0, 7.0], [-2.0, 3.0, 0.5]),
    ]

    return {
        "E1_integrable_loop_ratio": round(loop_ratio_int, 6),
        "E1_positive_potential_weights": [1.0, 2.0, 1.0],
        "E2_nonintegrable_loop_ratio": round(loop_ratio_cyc, 6),
        "E2_admits_constant_weight_scalar_potential": False,
        "E2_heterogeneous_background_field_normalization": normalization_tests,
    }


def run_model_f():
    """
    Model F:
      Part 1: Dynamic selective boundary maintenance vs. rigid rule vs. perceptual decoupling.
      Part 2: Embodied position dissolution & functional compensation vs. response-diversity loss.
    """
    gamma = 1.0
    v_bg = 1.0

    def run_boundary_arm(mode: str):
        dt = 0.01
        steps = 4000
        u, m = 1.0, 0.8 if mode != "no_boundary" else 0.0
        u_r1 = 0.0
        for step in range(steps):
            t = step * dt
            env = 1.0 if t < 20.0 else -1.0
            if step == 1999:
                u_r1 = u

            def rhs(u_val, m_val):
                if mode == "no_boundary":
                    du = gamma * (v_bg - u_val)
                    dm = 0.0
                else:
                    flux = 1.6 * m_val * env * (u_val / (0.5 + u_val))
                    du = gamma * (v_bg - u_val) + flux
                    if mode == "rigid_rule":
                        dm = 0.0
                    else:
                        dm = 0.8 * (env - m_val)
                return du, dm

            du1, dm1 = rhs(u, m)
            du2, dm2 = rhs(u + 0.5 * dt * du1, m + 0.5 * dt * dm1)
            du3, dm3 = rhs(u + 0.5 * dt * du2, m + 0.5 * dt * dm2)
            du4, dm4 = rhs(u + dt * du3, m + dt * dm3)
            u += (dt / 6.0) * (du1 + 2.0 * du2 + 2.0 * du3 + du4)
            m += (dt / 6.0) * (dm1 + 2.0 * dm2 + 2.0 * dm3 + dm4)

        return {
            "mode": mode,
            "u_regime1_end": round(u_r1, 6),
            "nonuniformity_regime1": round(u_r1 - v_bg, 6),
            "u_regime2_end": round(u, 6),
            "nonuniformity_regime2": round(u - v_bg, 6),
            "final_rule_m": round(m, 6),
        }

    boundary_arms = [
        run_boundary_arm("no_boundary"),
        run_boundary_arm("rigid_rule"),
        run_boundary_arm("perceptual_decoupling"),
    ]

    def eval_resilience(wA: float, wB: float):
        cap_r1 = wA * 1.0 + wB * 0.4
        cap_r2 = wA * 0.05 + wB * 1.0
        return {
            "weight_PA": wA,
            "weight_PB": wB,
            "regime1_function": round(cap_r1, 6),
            "regime2_response_capacity": round(cap_r2, 6),
        }

    dissolution_comparison = {
        "intact_pair_PA_PB": eval_resilience(1.0, 1.0),
        "PB_dissolved_PA_compensated_for_R1": eval_resilience(1.4, 0.0),
    }

    return {
        "selective_boundary_arms": boundary_arms,
        "position_dissolution_response_diversity": dissolution_comparison,
    }


def main():
    results = {
        "scope": "Isolated exploratory numerical verification for SRT Topic A Round 2 (Gemini); non-canonical, no R5 sealed data.",
        "model_D_susceptibility_coupling": run_model_d(),
        "model_E_field_coherence_vs_dimension": run_model_e(),
        "model_F_boundary_decoupling_and_dissolution": run_model_f(),
    }
    out_path = Path(__file__).resolve().parent / "results_exploratory.json"
    out_path.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path}")
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
