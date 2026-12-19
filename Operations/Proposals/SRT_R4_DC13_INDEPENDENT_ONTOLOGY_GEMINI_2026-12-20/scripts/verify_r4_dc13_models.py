#!/usr/bin/env python3
"""
Deterministic minimal formal model verification for SRT R4 Independent Ontology Research (2026-12-20).

Models verified:
1. Model M-P2 (Anti-Smuggling Dimension Genesis): Reproduces #1238 frozen random-mediator rank-4
   finding on 4-point XOR, then tests distractor-bearing 16-state space + readout-free OOD 3-node
   ring balanced accuracy & separation gap against frozen random and shuffled-feedback controls.
2. Model M-P4 (Centralization & Multidimensional Selection Capacity): Compares Decentralized,
   Monopolistic Centralization, Enabling-Empowering Centralization, Crude Manager Removal, and
   Function-Preserving Monopoly-Stripped Carrier Replacement.
3. Model M-P6 (Homologous Non-Convex Conflict): Zero-epistemic-deficit homologous suitability
   grammar showing non-convex collision inside initial space Sigma_0, created mediator expansion
   to Sigma_1, and irreversible time-window bound.
"""

from __future__ import annotations

import json
from pathlib import Path
import numpy as np


def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-np.clip(z, -30.0, 30.0)))


def fit_logistic_readout(F: np.ndarray, y: np.ndarray, lr: float = 2.0, epochs: int = 1000) -> tuple[np.ndarray, float]:
    w = np.zeros(F.shape[1], dtype=float)
    for _ in range(epochs):
        p = sigmoid(F @ w)
        grad = F.T @ (p - y) / len(y)
        w -= lr * grad
    acc = float(np.mean((sigmoid(F @ w) >= 0.5) == y))
    return w, acc


def run_model_p2() -> dict:
    X4 = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
    y4 = np.array([0, 1, 1, 0], dtype=float)
    B4 = np.column_stack([np.ones(4), X4])

    X16 = np.array([[int(b) for b in f"{i:04b}"] for i in range(16)], dtype=float)
    y16 = (X16[:, 0] != X16[:, 1]).astype(float)
    B16 = np.column_stack([np.ones(16), X16])

    ring_states = np.array([[int(b) for b in f"{i:03b}"] for i in range(8)], dtype=float)
    ring_edges = [[(s[0], s[1]), (s[1], s[2]), (s[2], s[0])] for s in ring_states]
    ring_y = np.array([0.0 if (s[0] == s[1] == s[2]) else 1.0 for s in ring_states])

    _, acc_lin16 = fit_logistic_readout(B16, y16, lr=0.8, epochs=600)

    # Frozen random mediator control (100 seeds)
    rank4_4pt = 0
    hits_4pt = 0
    accs_16pt = []
    ood_bal_accs = []
    ood_gaps = []
    for seed in range(100):
        rng = np.random.default_rng(seed)
        W4 = rng.normal(0, 0.8, (2, 2))
        b4 = rng.normal(0, 0.2, 2)
        v4 = rng.normal(0, 0.8, 2)
        m4 = sigmoid(X4 @ W4 + b4) @ v4
        F4 = np.column_stack([B4, m4])
        if np.linalg.matrix_rank(F4, tol=1e-4) == 4:
            rank4_4pt += 1
        _, a4 = fit_logistic_readout(F4, y4, lr=2.0, epochs=1000)
        if a4 == 1.0:
            hits_4pt += 1

        W16 = rng.normal(0, 0.8, (4, 2))
        b16 = rng.normal(0, 0.2, 2)
        v16 = rng.normal(0, 0.8, 2)
        m16 = sigmoid(X16 @ W16 + b16) @ v16
        _, a16 = fit_logistic_readout(np.column_stack([B16, m16]), y16, lr=2.0, epochs=1000)
        accs_16pt.append(a16)

        scores = []
        for edges in ring_edges:
            e_arr = np.array(edges, dtype=float)
            edge_probs = sigmoid(sigmoid(e_arr @ W4 + b4) @ v4)
            scores.append(np.max(edge_probs))
        scores_arr = np.array(scores)
        preds = scores_arr >= 0.5
        tpr = float(np.mean(preds[ring_y == 1] == 1))
        tnr = float(np.mean(preds[ring_y == 0] == 0))
        ood_bal_accs.append(0.5 * (tpr + tnr))
        ood_gaps.append(float(np.min(scores_arr[ring_y == 1]) - np.max(scores_arr[ring_y == 0])))

    def train_mediator(seed: int, shuffle_y: bool = False) -> dict:
        rng = np.random.default_rng(seed)
        y_use = y16.copy()
        if shuffle_y:
            rng.shuffle(y_use)
        W = rng.normal(0, 0.8, (4, 2))
        b = rng.normal(0, 0.2, 2)
        v = rng.normal(0, 0.8, 2)
        c = 0.0
        for _ in range(3000):
            h = sigmoid(X16 @ W + b)
            z = h @ v + c
            p = sigmoid(z)
            dz = (p - y_use) / len(y_use)
            dv = h.T @ dz
            dc = float(np.sum(dz))
            dh = np.outer(dz, v) * h * (1.0 - h)
            dW = X16.T @ dh
            db = np.sum(dh, axis=0)
            W -= 0.8 * dW
            b -= 0.8 * db
            v -= 0.8 * dv
            c -= 0.8 * dc
        m = sigmoid(X16 @ W + b) @ v + c
        direct_acc = float(np.mean((sigmoid(m) >= 0.5) == y16))
        _, readout_acc = fit_logistic_readout(np.column_stack([B16, m]), y16, lr=2.0, epochs=1000)
        w_rel = float(np.linalg.norm(W[:2, :]))
        w_dist = float(np.linalg.norm(W[2:, :]))
        scores = []
        for edges in ring_edges:
            e_arr = np.array([[e[0], e[1], 0.0, 0.0] for e in edges], dtype=float)
            edge_probs = sigmoid(sigmoid(e_arr @ W + b) @ v + c)
            scores.append(np.max(edge_probs))
        scores_arr = np.array(scores)
        preds = scores_arr >= 0.5
        tpr = float(np.mean(preds[ring_y == 1] == 1))
        tnr = float(np.mean(preds[ring_y == 0] == 0))
        return {
            "direct_acc": direct_acc,
            "readout_acc": readout_acc,
            "w_rel_norm": w_rel,
            "w_dist_norm": w_dist,
            "ood_bal_acc": 0.5 * (tpr + tnr),
            "ood_sep_gap": float(np.min(scores_arr[ring_y == 1]) - np.max(scores_arr[ring_y == 0])),
        }

    trained = [train_mediator(100 + s, shuffle_y=False) for s in range(20)]
    shuffled = [train_mediator(100 + s, shuffle_y=True) for s in range(20)]

    res = {
        "linear_b16_acc": round(acc_lin16, 4),
        "frozen_random_100_seeds": {
            "xor4_rank4_count": rank4_4pt,
            "xor4_exact100_count": hits_4pt,
            "state16_mean_acc": round(float(np.mean(accs_16pt)), 4),
            "state16_exact100_rate": round(float(np.mean([a == 1.0 for a in accs_16pt])), 4),
            "ood_ring_bal_acc": round(float(np.mean(ood_bal_accs)), 4),
            "ood_ring_sep_gap": round(float(np.mean(ood_gaps)), 4),
        },
        "trained_mediator_20_seeds": {
            "direct_acc": round(float(np.mean([r["direct_acc"] for r in trained])), 4),
            "readout_acc": round(float(np.mean([r["readout_acc"] for r in trained])), 4),
            "ood_ring_bal_acc": round(float(np.mean([r["ood_bal_acc"] for r in trained])), 4),
            "ood_ring_sep_gap": round(float(np.mean([r["ood_sep_gap"] for r in trained])), 4),
            "w_rel_norm": round(float(np.mean([r["w_rel_norm"] for r in trained])), 4),
            "w_dist_norm": round(float(np.mean([r["w_dist_norm"] for r in trained])), 4),
        },
        "shuffled_feedback_20_seeds": {
            "direct_acc": round(float(np.mean([r["direct_acc"] for r in shuffled])), 4),
            "readout_acc": round(float(np.mean([r["readout_acc"] for r in shuffled])), 4),
            "ood_ring_bal_acc": round(float(np.mean([r["ood_bal_acc"] for r in shuffled])), 4),
            "ood_ring_sep_gap": round(float(np.mean([r["ood_sep_gap"] for r in shuffled])), 4),
        },
    }

    assert res["frozen_random_100_seeds"]["xor4_rank4_count"] == 96
    assert res["trained_mediator_20_seeds"]["readout_acc"] > 0.95
    assert res["trained_mediator_20_seeds"]["ood_ring_sep_gap"] > 0.70
    assert res["frozen_random_100_seeds"]["ood_ring_sep_gap"] < 0.05
    assert res["shuffled_feedback_20_seeds"]["ood_ring_sep_gap"] < 0.05
    assert res["trained_mediator_20_seeds"]["w_rel_norm"] > 20.0 * res["trained_mediator_20_seeds"]["w_dist_norm"]
    return res


def run_model_p4() -> dict:
    N = 4
    T = 60
    rng_base = np.random.default_rng(20261220)
    phase_noise = rng_base.normal(0, 0.22, (T, N))
    motif_signal = np.zeros((T, N))
    motif_signal[20:, 0] = 1.0

    def simulate_regime(mode: str) -> dict:
        phi = np.array([0.4, -0.3, 0.2, -0.5], dtype=float)
        expr = np.zeros(N, dtype=float)
        center_phi = 0.0
        center_expr = 0.0
        sync_errors = []
        adapt_scores = []

        for t in range(T):
            if mode == "R1_decentralized":
                b_dir = 0.35
                phi = phi + 0.25 * (np.mean(phi) - phi) + phase_noise[t]
                sensed_0 = b_dir * motif_signal[t, 0]
                expr[0] += 0.35 * (sensed_0 - expr[0])
                expr = expr + 0.10 * (np.mean(expr) - expr)
            elif mode == "R2_monopolistic_central":
                phi = phi + 0.85 * (center_phi - phi) + phase_noise[t]
                expr = expr + 0.85 * (0.0 - expr)
            elif mode == "R3_empowering_central":
                b_dir = 0.85
                phi = phi + 0.85 * (center_phi - phi) + phase_noise[t]
                sensed_0 = b_dir * motif_signal[t, 0]
                expr[0] += 0.45 * (sensed_0 - expr[0])
                center_expr += 0.40 * (np.max(expr) - center_expr)
                expr[1:] += 0.55 * (center_expr - expr[1:])
            elif mode == "R4a_crude_removal_at_t30":
                if t < 30:
                    b_dir = 0.85
                    phi = phi + 0.85 * (center_phi - phi) + phase_noise[t]
                    sensed_0 = b_dir * motif_signal[t, 0]
                    expr[0] += 0.45 * (sensed_0 - expr[0])
                    center_expr += 0.40 * (np.max(expr) - center_expr)
                    expr[1:] += 0.55 * (center_expr - expr[1:])
                else:
                    b_dir = 0.35
                    phi = phi + 0.15 * (np.mean(phi) - phi) + phase_noise[t]
                    sensed_0 = b_dir * motif_signal[t, 0]
                    expr[0] += 0.35 * (sensed_0 - expr[0])
                    expr = expr + 0.08 * (np.mean(expr) - expr)
            elif mode == "R4b_carrier_replace_no_monopoly":
                b_dir = 0.85
                phi = phi + 0.85 * (center_phi - phi) + phase_noise[t]
                sensed_0 = b_dir * motif_signal[t, 0]
                expr[0] += 0.45 * (sensed_0 - expr[0])
                expr[1:] += 0.35 * (expr[0] - expr[1:])

            sync_errors.append(float(np.std(phi)))
            if t >= 40:
                adapt_scores.append(float(np.mean(expr)))

        return {
            "mean_sync_err_late": round(float(np.mean(sync_errors[40:])), 4),
            "joint_motif_adapt_late": round(float(np.mean(adapt_scores)), 4),
            "locus0_expr_final": round(float(expr[0]), 4),
            "others_expr_final": round(float(np.mean(expr[1:])), 4),
        }

    modes = [
        "R1_decentralized",
        "R2_monopolistic_central",
        "R3_empowering_central",
        "R4a_crude_removal_at_t30",
        "R4b_carrier_replace_no_monopoly",
    ]
    res = {m: simulate_regime(m) for m in modes}

    assert res["R3_empowering_central"]["mean_sync_err_late"] < res["R1_decentralized"]["mean_sync_err_late"]
    assert res["R3_empowering_central"]["joint_motif_adapt_late"] > 4.0 * res["R1_decentralized"]["joint_motif_adapt_late"]
    assert res["R2_monopolistic_central"]["joint_motif_adapt_late"] == 0.0
    assert res["R4a_crude_removal_at_t30"]["mean_sync_err_late"] > res["R3_empowering_central"]["mean_sync_err_late"]
    assert res["R4b_carrier_replace_no_monopoly"]["joint_motif_adapt_late"] == res["R3_empowering_central"]["joint_motif_adapt_late"]
    return res


def run_model_p6() -> dict:
    def joint_suitability(xA: float, xB: float, m: float, alpha: float = 0.8, c_m: float = 0.2, lam_col: float = 0.75) -> float:
        coh = -(1.0 - xA**2) ** 2 - (1.0 - xB**2) ** 2
        diff_sq = ((xA - xB) ** 2) / 4.0
        collision = -lam_col * ((1.0 - m) ** 2) * diff_sq
        synergy = alpha * (m**2) * diff_sq
        cost = -c_m * (m**2)
        return float(coh + collision + synergy + cost)

    u_comp = joint_suitability(0.0, 0.0, m=0.0)
    u_clash = joint_suitability(-1.0, 1.0, m=0.0)
    u_yield = joint_suitability(-1.0, -1.0, m=0.0)
    u_created = joint_suitability(-1.0, 1.0, m=1.0)

    ms = np.linspace(0.0, 1.0, 1001)
    us = np.array([joint_suitability(-1.0, 1.0, float(m)) for m in ms])
    m_star = float(ms[int(np.argmax(us >= 0.0))])
    r_build = 0.05
    t_cross = int(np.ceil(m_star / r_build))

    u_short_win = joint_suitability(-1.0, 1.0, 6 * r_build)
    u_long_win = joint_suitability(-1.0, 1.0, 1.0)

    res = {
        "sigma0_compromise_0_0": round(u_comp, 4),
        "sigma0_head_on_clash": round(u_clash, 4),
        "sigma0_one_yields": round(u_yield, 4),
        "sigma1_created_mediator": round(u_created, 4),
        "mediator_threshold_m_star": round(m_star, 4),
        "min_creation_steps_t_cross": t_cross,
        "short_window_dt6_max_u": round(u_short_win, 4),
        "long_window_dt20_max_u": round(u_long_win, 4),
    }

    assert u_comp < u_clash < u_yield < u_created
    assert u_short_win < u_yield < u_long_win
    return res


def main() -> None:
    results = {
        "baseline_commit": "d8c678d95d21ca2e988abff4585ce246dfc1b431",
        "model_m_p2_anti_smuggling_frozen_control": run_model_p2(),
        "model_m_p4_centralization_monopoly_ablation": run_model_p4(),
        "model_m_p6_homologous_nonconvex_conflict": run_model_p6(),
        "all_assertions_passed": True,
    }
    out_path = Path(__file__).resolve().parent.parent / "results" / "verification_results.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2, ensure_ascii=False))
    print("\nVERIFICATION PASS")


if __name__ == "__main__":
    main()
