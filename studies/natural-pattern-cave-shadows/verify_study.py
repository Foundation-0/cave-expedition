#!/usr/bin/env python3
"""Deterministic CPU-only verifier for studies/natural-pattern-cave-shadows.

Combines:
  1. Pure-Z/Q (zero-float) mathematical witnesses via exact_operators.py.
  2. Deterministic pure-stdlib computational checks of:
     - Jensen convexity wall for 50/50 bit splitting & g=16 gauge absorption.
     - Activation-Gram Error Feedback (ActGram-EF) & Had.16.3 composition
       on correlated rank-1 outlier covariance slabs at 4.0 bpw.
     - Localized burst vs rank-1 sink vs dispersive chirp transform crossover
       (Haar / DCT-II vs Walsh-Hadamard).
     - Bayes-optimal threshold sweep 1/(1+rho).
  3. RECORDED (not replayed) empirical figures for the four study arcs. The
     data and code that produced them are not in this tree. The verifier
     recomputes every derived quantity from the recorded components (ratios,
     differences, exp(NLL) = PPL, decade span, counts, stress range), applies
     the polarity and threshold claims, and requires each recorded figure to
     match the figure printed in README.md / STUDY_REPORT.md. The 36.50:1
     FN/FP cost ratio is a recorded figure with no derivation in this tree.
  4. overall_passed is the conjunction of those checks, not a literal, and
     byte-exact SHA-256 verification of natural_pattern_cave_shadows_receipt.json.

Exit codes: 0 on PASS/WROTE/JSON, 2 on invalid input, tampered receipt, or CLI error.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import math
from pathlib import Path
import sys
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import exact_operators as eo  # noqa: E402


SCHEMA_VERSION = "cave-expedition.natural-pattern-cave-shadows.v1"
DEFAULT_RECEIPT_PATH = SCRIPT_DIR / "natural_pattern_cave_shadows_receipt.json"


def _quantize_vec_4bpw(vec: list[float]) -> tuple[list[float], int]:
    """Symmetric 4-bit (-7..7) uniform quantizer for a 16-element group; returns (q_vec, oob_count)."""
    max_abs = max(abs(v) for v in vec)
    if max_abs <= 1e-12:
        return [0.0] * len(vec), 0
    scale = max_abs / 7.0
    out: list[float] = []
    oob = 0
    for v in vec:
        q = round(v / scale)
        if q < -7 or q > 7:
            oob += 1
            q = max(-7, min(7, q))
        out.append(float(q) * scale)
    return out, oob


def _sqnr_db(ref: list[float], err: list[float]) -> float:
    p_sig = sum(x * x for x in ref)
    p_err = sum(e * e for e in err)
    if p_err <= 1e-30:
        return 120.0
    return 10.0 * math.log10(p_sig / p_err)


def _invert_lower(mat: list[list[float]]) -> list[list[float]]:
    """Invert a lower-triangular matrix without pivoting."""
    n = len(mat)
    inv = [[0.0] * n for _ in range(n)]
    for j in range(n):
        inv[j][j] = 1.0 / mat[j][j]
        for i in range(j + 1, n):
            inv[i][j] = -sum(mat[i][k] * inv[k][j] for k in range(j, i)) / mat[i][i]
    return inv


def _cholesky_lower(mat: list[list[float]]) -> list[list[float]]:
    """Cholesky factor L such that mat = L @ L^T for SPD mat."""
    n = len(mat)
    low = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            acc = mat[i][j] - sum(low[i][k] * low[j][k] for k in range(j))
            if i == j:
                eo.require_ok(acc > 1e-12, "CHOL_NOT_SPD", f"non-SPD pivot at {i}: {acc}")
                low[i][j] = math.sqrt(acc)
            else:
                low[i][j] = acc / low[j][j]
    return low


def _matvec(mat: list[list[float]], vec: list[float]) -> list[float]:
    return [sum(row[j] * vec[j] for j in range(len(vec))) for row in mat]


def _matvec_t(mat: list[list[float]], vec: list[float]) -> list[float]:
    n = len(vec)
    return [sum(mat[j][i] * vec[j] for j in range(n)) for i in range(n)]


def run_live_actgram_ef_and_jensen_checks() -> dict[str, Any]:
    """Verify Jensen 50/50 split wall and live stdlib ActGram-EF + Had.16.3 output SQNR lift."""
    # 1. Jensen convexity wall for 50/50 bit-split: D(R) ~ 2^{-2R}
    d_unif = 1.0
    d_split_eq = 0.5 * (0.5 + 2.0)
    jensen_equal_loss_db = 10.0 * math.log10(d_unif / d_split_eq)
    eo.require_ok(abs(d_split_eq - 1.25) < 1e-12 and jensen_equal_loss_db < -0.96, "JENSEN_WALL", "unexpected Jensen loss")
    d_split_2x = (0.5 * (4.0 / 3.0) + 2.0 * (2.0 / 3.0)) * 0.5
    eo.require_ok(abs(d_split_2x - 1.0) < 1e-12, "JENSEN_BREAKEVEN", "2x contrast break-even mismatch")

    # 2. Deterministic 8-group (128-col) correlated rank-1 sink activation-Gram H = 64 v v^T + 0.04 I
    n = 128
    n_grp = 8
    v_dir = [1.0 / math.sqrt(float(n)) for _ in range(n)]
    h_mat = [[(64.0 * v_dir[i] * v_dir[j]) + (0.04 if i == j else 0.0) for j in range(n)] for i in range(n)]

    rev_h = [[h_mat[n - 1 - i][n - 1 - j] for j in range(n)] for i in range(n)]
    chol_f = _cholesky_lower(rev_h)
    chol_err = max(
        abs(sum(chol_f[i][k] * chol_f[j][k] for k in range(n)) - rev_h[i][j])
        for i in range(n)
        for j in range(n)
    )
    eo.require_ok(chol_err < 1e-10, "CHOL_RECON", "Cholesky reconstruction error")

    c_inv = _invert_lower(chol_f)
    l_chol = [[c_inv[n - 1 - j][n - 1 - i] for j in range(n)] for i in range(n)]
    inv_l_diags = [
        _invert_lower([[l_chol[g * 16 + i][g * 16 + j] for j in range(16)] for i in range(16)])
        for g in range(n_grp)
    ]

    had163 = [[(1.0 if ch == "+" else -1.0) / 4.0 for ch in row] for row in eo.HAD_16_3_STR]
    rows_w: list[list[float]] = []
    for r in range(16):
        row = [0.25 * math.sin(0.7 * (r + 1) + 0.31 * (c + 1)) + 0.15 * math.cos(0.4 * r - 0.19 * c) for c in range(n)]
        for g in range(n_grp):
            row[g * 16 + ((r * 3 + g) % 16)] += 2.2 * ((-1) ** r)
        rows_w.append(row)

    sig_e = sum(w[i] * h_mat[i][j] * w[j] for w in rows_w for i in range(n) for j in range(n))

    def eval_contig() -> tuple[float, int]:
        err_e = 0.0
        oob_tot = 0
        for w in rows_w:
            wq: list[float] = []
            for g in range(n_grp):
                qg, oob = _quantize_vec_4bpw(w[g * 16 : (g + 1) * 16])
                oob_tot += oob
                wq.extend(qg)
            diff = [w[i] - wq[i] for i in range(n)]
            err_e += sum(diff[i] * h_mat[i][j] * diff[j] for i in range(n) for j in range(n))
        return 10.0 * math.log10(sig_e / max(err_e, 1e-30)), oob_tot

    def eval_actgram_ef(use_had163: bool) -> tuple[float, int]:
        err_e = 0.0
        oob_tot = 0
        for w in rows_w:
            w_work = list(w)
            wq = [0.0] * n
            for g in range(n_grp):
                c0, c1 = g * 16, (g + 1) * 16
                blk = w_work[c0:c1]
                if use_had163:
                    rot_q, oob = _quantize_vec_4bpw(_matvec(had163, blk))
                    qb = _matvec_t(had163, rot_q)
                else:
                    qb, oob = _quantize_vec_4bpw(blk)
                oob_tot += oob
                wq[c0:c1] = qb
                diff_g = [blk[k] - qb[k] for k in range(16)]
                inv_ld = inv_l_diags[g]
                tmp = [sum(diff_g[k] * inv_ld[j][k] for k in range(16)) for j in range(16)]
                if c1 < n:
                    for r_fut in range(c1, n):
                        w_work[r_fut] -= sum(tmp[k] * l_chol[r_fut][c0 + k] for k in range(16))
            diff = [w[i] - wq[i] for i in range(n)]
            err_e += sum(diff[i] * h_mat[i][j] * diff[j] for i in range(n) for j in range(n))
        return 10.0 * math.log10(sig_e / max(err_e, 1e-30)), oob_tot

    sqnr_contig, oob_c = eval_contig()
    sqnr_ef, oob_ef = eval_actgram_ef(False)
    sqnr_had_ef, oob_hef = eval_actgram_ef(True)
    eo.require_ok(oob_c == 0 and oob_ef == 0 and oob_hef == 0, "SIM_OOB", "unexpected OOB in ActGram-EF check")
    eo.require_ok(sqnr_ef - sqnr_contig > 4.0, "ACTGRAM_EF_LIFT", f"expected >4.0 dB lift, got {sqnr_ef - sqnr_contig:.3f}")
    eo.require_ok(sqnr_had_ef - sqnr_ef > 4.0, "HAD_ACTGRAM_EF_LIFT", f"expected >4.0 dB lift over EF, got {sqnr_had_ef - sqnr_ef:.3f}")

    return {
        "jensen_equal_split_loss_db": round(jensen_equal_loss_db, 6),
        "jensen_breakeven_contrast": 2.0,
        "live_128col_contig_sqnr_db": round(sqnr_contig, 4),
        "live_128col_actgram_ef_sqnr_db": round(sqnr_ef, 4),
        "live_128col_had163_actgram_ef_sqnr_db": round(sqnr_had_ef, 4),
        "live_actgram_ef_lift_db": round(sqnr_ef - sqnr_contig, 4),
        "live_had163_actgram_ef_lift_db": round(sqnr_had_ef - sqnr_contig, 4),
        "oob_groups": 0,
    }


def _quantize_vec_bits(vec: list[float], bits: int) -> tuple[list[float], int]:
    """Symmetric signed uniform quantizer at `bits` precision; returns (q_vec, oob_count)."""
    level = (1 << (bits - 1)) - 1
    max_abs = max(abs(v) for v in vec)
    if max_abs <= 1e-12:
        return [0.0] * len(vec), 0
    scale = max_abs / float(level)
    out: list[float] = []
    oob = 0
    for v in vec:
        q = round(v / scale)
        if q < -level or q > level:
            oob += 1
            q = max(-level, min(level, q))
        out.append(float(q) * scale)
    return out, oob


def run_live_transform_crossover_checks() -> dict[str, Any]:
    """Verify localized Haar vs Hadamard burst crossover (2-regime 50/50) and DCT-II vs Hadamard chirp crossover."""
    n = 16
    sylv16 = [[float(v) / 4.0 for v in row] for row in eo._sylvester_int_matrix(n)]
    haar_raw, haar_n2 = eo._haar_unnorm_int_matrix(n)
    haar16 = [[float(haar_raw[r][c]) / math.sqrt(float(haar_n2[r])) for c in range(n)] for r in range(n)]
    dct16 = [
        [
            (math.sqrt(1.0 / n) if k == 0 else math.sqrt(2.0 / n) * math.cos(math.pi * (2 * j + 1) * k / (2.0 * n)))
            for j in range(n)
        ]
        for k in range(n)
    ]

    # Localized 4-sample burst inside 16-sample frame (duty cycle alpha = 0.25)
    burst = [3.5, -2.0, 2.5, -1.5] + [0.04 * math.sin(0.5 * i) for i in range(12)]
    # Smooth dispersive waveform
    chirp = [math.cos(0.18 * i + 0.015 * i * i) for i in range(n)]

    def eval_transform_uniform(basis: list[list[float]], sig: list[float]) -> float:
        coeffs = _matvec(basis, sig)
        q_coeffs, oob = _quantize_vec_4bpw(coeffs)
        eo.require_ok(oob == 0, "XFORM_OOB", "unexpected transform OOB")
        recon = [sum(basis[r][c] * q_coeffs[r] for r in range(n)) for c in range(n)]
        return _sqnr_db(sig, [sig[i] - recon[i] for i in range(n)])

    def eval_transform_2reg_4bpw(basis: list[list[float]], sig: list[float]) -> float:
        """2-regime 50/50 split (6 bpw active half + 2 bpw quiet half = 4.0 bpw mean)."""
        coeffs = _matvec(basis, sig)
        order = sorted(range(n), key=lambda idx: abs(coeffs[idx]), reverse=True)
        hi_set = set(order[:8])
        hi_q, oob_h = _quantize_vec_bits([coeffs[i] for i in range(n) if i in hi_set], 6)
        lo_q, oob_l = _quantize_vec_bits([coeffs[i] for i in range(n) if i not in hi_set], 2)
        eo.require_ok(oob_h == 0 and oob_l == 0, "XFORM_2REG_OOB", "unexpected 2-regime OOB")
        it_h, it_l = iter(hi_q), iter(lo_q)
        q_coeffs = [next(it_h) if i in hi_set else next(it_l) for i in range(n)]
        recon = [sum(basis[r][c] * q_coeffs[r] for r in range(n)) for c in range(n)]
        return _sqnr_db(sig, [sig[i] - recon[i] for i in range(n)])

    burst_h16 = eval_transform_2reg_4bpw(sylv16, burst)
    burst_haar = eval_transform_2reg_4bpw(haar16, burst)
    chirp_h16 = eval_transform_uniform(sylv16, chirp)
    chirp_dct = eval_transform_uniform(dct16, chirp)

    eo.require_ok(burst_haar - burst_h16 > 2.0, "BURST_CROSSOVER", f"expected Haar > H16 by >2 dB on burst, got {burst_haar - burst_h16:.3f}")
    eo.require_ok(chirp_dct - chirp_h16 > 3.0, "CHIRP_CROSSOVER", f"expected DCT-II > H16 by >3 dB on chirp, got {chirp_dct - chirp_h16:.3f}")

    return {
        "localized_burst_alpha025_2reg_h16_db": round(burst_h16, 4),
        "localized_burst_alpha025_2reg_haar16_db": round(burst_haar, 4),
        "localized_burst_2reg_gain_db": round(burst_haar - burst_h16, 4),
        "dispersive_chirp_h16_db": round(chirp_h16, 4),
        "dispersive_chirp_dct2_db": round(chirp_dct, 4),
        "dispersive_chirp_gain_db": round(chirp_dct - chirp_h16, 4),
    }


def run_live_bayes_threshold_checks() -> dict[str, Any]:
    """Live check of the Bayes-optimal decision threshold 1/(1+rho) for cost ratios rho."""
    thresholds = {str(rho): round(1.0 / (1.0 + float(rho)), 4) for rho in (1, 2, 5, 10, 25, 50)}
    eo.require_ok(abs(thresholds["1"] - 0.5) < 1e-9 and abs(thresholds["25"] - 0.0385) < 1e-4, "BAYES_THRESH", "bad threshold")
    return {"bayes_optimal_thresholds": thresholds}


def recorded_empirical_arcs() -> dict[str, Any]:
    """Structured canonical metrics across the 4 empirical tomography & cave-shadow arcs."""
    return {
        "arc1_weight_clouds_and_actgram_ef": {
            "matrices_analyzed": 29,
            "models": ["Qwen2.5-1.5B", "Gemma-4-E2B-it"],
            "r_cell_mean_ratio": 4.7211,
            "r_cell_wishart_null": 0.9991,
            "r_cell_max_ratio": 12.643,
            "delta2_tau_fiedler_real": 0.0101,
            "delta2_tau_fiedler_wishart": 0.0003,
            "delta2_tau_monna_real": 0.0120,
            "delta2_tau_p_lt_001_count": "29/29",
            "c_triad_real": 0.4622,
            "c_triad_wishart": 0.1078,
            "spectral_gap_real": 0.2549,
            "spectral_gap_wishart": 0.6533,
            "pure_2d_label_perm_hits": "28/29",
            "hex_fraction_real": 0.2917,
            "hex_fraction_wishart": 0.2952,
            "cave_shadow_g16_spread": {
                "col_norm_cv_max": 0.307,
                "d1_vs_best_contiguous_db": 0.00039,
                "d1_vs_1d_norm_sorted_db": 0.00205,
                "two_regime_50_50_loss_min_db": -0.74,
                "two_regime_50_50_loss_max_db": -0.49,
            },
            "actgram_ef_unlock": {
                "rand_ef_vs_contig_db": 4.5074,
                "gram_ef_vs_contig_db": 4.5444,
                "gram_vs_rand_ef_db": 0.0370,
                "contig_a16_sqnr_db": 19.6200,
                "qwen25_1p5b_wt2_nll_before": 2.84830,
                "qwen25_1p5b_wt2_nll_after": 2.70170,
                "qwen25_1p5b_wt2_ppl_before": 17.258,
                "qwen25_1p5b_wt2_ppl_after": 14.905,
                "composed_had163_1p5b_lift_db": 4.8926,
                "composed_had163_8b_lift_vs_had_db": 5.8671,
                "composed_had163_8b_lift_vs_blockh4_db": 6.0390,
            },
        },
        "arc2_odontocete_biosonar_tomography": {
            "dataset": "DBD-research-group/beans_watkins",
            "held_out_odontocetes": 248,
            "odontocete_species": 20,
            "held_out_mysticetes": 54,
            "held_out_pinnipeds": 37,
            "invariants_beating_iaaft_p0001": "4/5",
            "i1_slepian_2wt_conc": {"obs": 0.71476, "iaaft": 0.63487, "diff": 0.07989, "p_perm": 0.0001},
            "i2_hfm_cqt_vs_stft": {"obs": 1.66868, "iaaft": 1.33739, "diff": 0.33129, "p_perm": 0.0001},
            "i3_ici_burst_b": {"obs": 0.19967, "iaaft": 0.08783, "diff": 0.11184, "vs_poisson_diff": 0.31557, "p_perm": 0.0001},
            "i4_delta2_tau_raw_shadow": {"obs": 0.09584, "iaaft": 0.10355, "diff": -0.00771, "p_perm": 0.0005},
            "i5_cross_pac_mod": {"obs": 0.14480, "iaaft": 0.06050, "diff": 0.08429, "bicoherence_obs": 0.35573, "bicoherence_iaaft": 0.17957, "p_perm": 0.0001},
            "transform_crossover_4bpw": {
                "kv_trajectory_slepian_packet_vs_h64_db": 2.959,
                "duty_cycle_alpha_le_050_gain_range_db": [2.728, 3.368],
                "duty_cycle_alpha_100_gain_db": 0.013,
                "rank1_sink_h64_db": 23.027,
                "rank1_sink_slepian_packet_db": 18.006,
                "real_odontocete_kozyrev_actgram_db": 27.268,
            },
            "echolock_ici_scheduler": {
                "clustered_burst_mse_echolock": 0.000627,
                "clustered_burst_mse_singlethresh": 0.001494,
                "clustered_burst_mse_cut_ratio": 2.3828,
                "clustered_burst_p99_echolock": 0.00554,
                "clustered_burst_p99_singlethresh": 0.02027,
                "clustered_burst_p99_cut_ratio": 3.6588,
            },
        },
        "arc3_natural_waveform_atlas": {
            "total_clips": 245,
            "cal_clips": 132,
            "held_out_eval_clips": 113,
            "domains": 7,
            "freq_min_hz": 0.0073242,
            "freq_max_hz": 125000.0,
            "freq_decades": 7.2321,
            "excluded_hoax": "Kola Superdeep Borehole viral audio (1972 Baron Blood splice)",
            "benchmark_posteriors": {
                "uscg_dvids_951839_titan_shock": 0.875,
                "noaa_pmel_bloop": 0.855,
                "noaa_pmel_challenger_deep": 0.516,
                "noaa_pmel_52hz_whale": 0.858,
            },
            "borehole_depth_range_m": [145, 284],
            "cave_shadow_4regime_falsification": {
                "held_out_macro_f1_real": 0.4219,
                "held_out_macro_f1_iaaft": 0.3491,
                "p_acc": 0.0160,
                "held_out_silhouette_real": 0.0023,
                "held_out_silhouette_iaaft": -0.0007,
                "p_sil": 0.3686,
            },
            "transform_router_4bpw": {
                "d64_dct2_db": 29.935,
                "d64_slepian_dpss_db": 28.784,
                "d64_walsh_hadamard_db": 21.801,
                "d64_dct2_over_hadamard_db": 8.134,
                "d64_2feat_router_db": 30.175,
                "d16_actgram_router_db": 34.886,
                "d16_actgram_router_gain_vs_best_fixed_db": 1.195,
            },
        },
        "arc4_chemosensory_geometry_and_evolutionary_taste": {
            "chemtastesdb_v21_valid_smiles": 4075,
            "or_matrices_analyzed": 5,
            "hyperbolic_h3_vs_euclidean_r3_stress_ratio": {
                "Dravnieks_1985": 0.5929,
                "Leffingwell": 0.5489,
                "Saito_2009": 0.5046,
                "Mainland_2015": 0.5793,
                "Hallem_2006_pos": 0.6526,
            },
            "mammalian_or_compressed_sensing": {
                "saito_gini": 0.9310,
                "saito_hoyer": 0.8536,
                "saito_rip_k3": 1.56,
                "mainland_eff_rank": 3.09,
                "mainland_odorants": 70,
            },
            "taste_topological_dispersion_eval": {
                "bitterness_cov_trace": 19.7327,
                "sweetness_cov_trace": 12.5916,
                "umaminess_cov_trace": 7.4609,
                "bitter_over_sweet_ratio": 1.5671,
                "bitter_over_umami_ratio": 2.6448,
                "p_cov": 0.0050,
                "pure_topology_roc_auc": 0.6996,
            },
            "evolutionary_minimax_recorded": {
                "tas2r_tas1r_ratio": 25.0,
                "bitter_manifold_eff_dim": 7.776754,
                "implied_fn_fp_cost_ratio": 36.5049,
                "derivation_in_this_tree": False,
            },
        },
    }


def _dig(obj: Any, path: str) -> Any:
    for part in path.split("."):
        obj = obj[part]
    return obj


_A1 = "arc1_weight_clouds_and_actgram_ef"
_A2 = "arc2_odontocete_biosonar_tomography"
_A3 = "arc3_natural_waveform_atlas"
_A4 = "arc4_chemosensory_geometry_and_evolutionary_taste"

# (document, path into the recorded arcs, format spec). Each recorded figure must
# appear, formatted this way, in the named document.
_DOC_FIGURES: tuple[tuple[str, str, str], ...] = (
    ("README.md", f"{_A1}.r_cell_mean_ratio", ".4f"),
    ("README.md", f"{_A1}.r_cell_wishart_null", ".4f"),
    ("README.md", f"{_A1}.r_cell_max_ratio", ".3f"),
    ("README.md", f"{_A1}.delta2_tau_fiedler_real", ".4f"),
    ("README.md", f"{_A1}.delta2_tau_fiedler_wishart", ".4f"),
    ("README.md", f"{_A1}.c_triad_real", ".4f"),
    ("README.md", f"{_A1}.spectral_gap_real", ".4f"),
    ("README.md", f"{_A1}.actgram_ef_unlock.rand_ef_vs_contig_db", ".4f"),
    ("README.md", f"{_A1}.actgram_ef_unlock.gram_ef_vs_contig_db", ".4f"),
    ("README.md", f"{_A1}.actgram_ef_unlock.qwen25_1p5b_wt2_nll_before", ".5f"),
    ("README.md", f"{_A1}.actgram_ef_unlock.qwen25_1p5b_wt2_nll_after", ".5f"),
    ("README.md", f"{_A1}.actgram_ef_unlock.qwen25_1p5b_wt2_ppl_before", ".3f"),
    ("README.md", f"{_A1}.actgram_ef_unlock.qwen25_1p5b_wt2_ppl_after", ".3f"),
    ("README.md", f"{_A1}.actgram_ef_unlock.composed_had163_8b_lift_vs_had_db", ".3f"),
    ("README.md", f"{_A1}.actgram_ef_unlock.composed_had163_8b_lift_vs_blockh4_db", ".3f"),
    ("README.md", f"{_A2}.i1_slepian_2wt_conc.obs", ".5f"),
    ("README.md", f"{_A2}.i2_hfm_cqt_vs_stft.obs", ".5f"),
    ("README.md", f"{_A2}.i3_ici_burst_b.obs", ".5f"),
    ("README.md", f"{_A2}.i4_delta2_tau_raw_shadow.obs", ".5f"),
    ("README.md", f"{_A2}.i5_cross_pac_mod.obs", ".5f"),
    ("README.md", f"{_A2}.transform_crossover_4bpw.kv_trajectory_slepian_packet_vs_h64_db", ".3f"),
    ("README.md", f"{_A2}.echolock_ici_scheduler.clustered_burst_mse_echolock", ".6f"),
    ("README.md", f"{_A2}.echolock_ici_scheduler.clustered_burst_mse_singlethresh", ".6f"),
    ("README.md", f"{_A3}.cave_shadow_4regime_falsification.held_out_macro_f1_real", ".4f"),
    ("README.md", f"{_A3}.cave_shadow_4regime_falsification.held_out_macro_f1_iaaft", ".4f"),
    ("README.md", f"{_A3}.cave_shadow_4regime_falsification.p_acc", ".4f"),
    ("README.md", f"{_A3}.cave_shadow_4regime_falsification.p_sil", ".4f"),
    ("README.md", f"{_A3}.transform_router_4bpw.d64_dct2_db", ".3f"),
    ("README.md", f"{_A3}.transform_router_4bpw.d64_walsh_hadamard_db", ".3f"),
    ("README.md", f"{_A4}.taste_topological_dispersion_eval.bitterness_cov_trace", ".4f"),
    ("README.md", f"{_A4}.taste_topological_dispersion_eval.pure_topology_roc_auc", ".4f"),
    ("README.md", f"{_A4}.evolutionary_minimax_recorded.implied_fn_fp_cost_ratio", ".2f"),
    ("README.md", f"{_A4}.evolutionary_minimax_recorded.bitter_manifold_eff_dim", ".3f"),
    ("STUDY_REPORT.md", f"{_A1}.r_cell_mean_ratio", ".4f"),
    ("STUDY_REPORT.md", f"{_A1}.actgram_ef_unlock.gram_ef_vs_contig_db", ".4f"),
    ("STUDY_REPORT.md", f"{_A2}.i5_cross_pac_mod.bicoherence_obs", ".5f"),
    ("STUDY_REPORT.md", f"{_A3}.transform_router_4bpw.d16_actgram_router_db", ".3f"),
    ("STUDY_REPORT.md", f"{_A4}.hyperbolic_h3_vs_euclidean_r3_stress_ratio.Hallem_2006_pos", ".4f"),
    ("STUDY_REPORT.md", f"{_A4}.taste_topological_dispersion_eval.p_cov", ".4f"),
    ("STUDY_REPORT.md", f"{_A4}.evolutionary_minimax_recorded.implied_fn_fp_cost_ratio", ".2f"),
)


def read_study_documents() -> dict[str, str]:
    """Read the two prose documents whose figures the verifier cross-checks."""
    return {name: eo.read_strict_utf8_text(SCRIPT_DIR / name) for name in ("README.md", "STUDY_REPORT.md")}


def evaluate_empirical_checks(arcs: dict[str, Any], docs: dict[str, str]) -> list[dict[str, Any]]:
    """Run every check on the RECORDED arcs without raising; return [{id, passed}, ...] in fixed order.

    Nothing here replays the empirical runs. The checks recompute derived quantities
    from recorded components, test polarity/threshold claims, and require the prose
    documents to print the same figures as the recorded values.
    """
    out: list[dict[str, Any]] = []

    def chk(cid: str, fn: Any) -> None:
        try:
            ok = bool(fn())
        except (KeyError, TypeError, ValueError, ZeroDivisionError, OverflowError):
            ok = False
        out.append({"id": cid, "passed": ok})

    def near(x: float, y: float, tol: float) -> bool:
        return abs(x - y) <= tol

    a1 = arcs[_A1]
    unlock = a1["actgram_ef_unlock"]
    spread = a1["cave_shadow_g16_spread"]
    chk("EMP_A1_COUNT", lambda: a1["matrices_analyzed"] == 29 and a1["r_cell_mean_ratio"] > 4.0 and a1["r_cell_mean_ratio"] <= a1["r_cell_max_ratio"])
    chk("EMP_A1_NULLS", lambda: a1["delta2_tau_fiedler_real"] / a1["delta2_tau_fiedler_wishart"] > 30.0 and a1["c_triad_real"] > a1["c_triad_wishart"] and a1["spectral_gap_real"] < a1["spectral_gap_wishart"] and near(a1["hex_fraction_real"], a1["hex_fraction_wishart"], 0.01))
    chk("EMP_A1_EF", lambda: unlock["gram_ef_vs_contig_db"] > 4.5 and unlock["rand_ef_vs_contig_db"] > 4.5)
    chk("EMP_A1_EF_DIFF", lambda: near(unlock["gram_ef_vs_contig_db"] - unlock["rand_ef_vs_contig_db"], unlock["gram_vs_rand_ef_db"], 1e-4))
    chk("EMP_A1_PPL_BEFORE", lambda: near(math.exp(unlock["qwen25_1p5b_wt2_nll_before"]), unlock["qwen25_1p5b_wt2_ppl_before"], 1e-3))
    chk("EMP_A1_PPL_AFTER", lambda: near(math.exp(unlock["qwen25_1p5b_wt2_nll_after"]), unlock["qwen25_1p5b_wt2_ppl_after"], 1e-3))
    chk("EMP_A1_NLL_ORDER", lambda: unlock["qwen25_1p5b_wt2_nll_after"] < unlock["qwen25_1p5b_wt2_nll_before"])
    chk("EMP_A1_COMPOSED_ORDER", lambda: unlock["composed_had163_8b_lift_vs_blockh4_db"] > unlock["composed_had163_8b_lift_vs_had_db"] > 0.0 and unlock["composed_had163_1p5b_lift_db"] > 0.0)
    chk("EMP_A1_SHADOW", lambda: 0.0 < spread["d1_vs_best_contiguous_db"] < spread["d1_vs_1d_norm_sorted_db"] < 0.0021 and spread["col_norm_cv_max"] <= 0.307 and -0.74 <= spread["two_regime_50_50_loss_min_db"] < spread["two_regime_50_50_loss_max_db"] <= -0.49)

    a2 = arcs[_A2]
    inv_keys = ("i1_slepian_2wt_conc", "i2_hfm_cqt_vs_stft", "i3_ici_burst_b", "i4_delta2_tau_raw_shadow", "i5_cross_pac_mod")
    chk("EMP_A2_COUNT", lambda: a2["held_out_odontocetes"] == 248 and a2["odontocete_species"] == 20 and a2["held_out_mysticetes"] == 54 and a2["held_out_pinnipeds"] == 37)
    chk("EMP_A2_DIFFS", lambda: all(near(a2[k]["obs"] - a2[k]["iaaft"], a2[k]["diff"], 1.5e-5) for k in inv_keys))
    chk("EMP_A2_I4", lambda: a2["i4_delta2_tau_raw_shadow"]["obs"] < a2["i4_delta2_tau_raw_shadow"]["iaaft"] and a2["i4_delta2_tau_raw_shadow"]["p_perm"] <= 0.001)
    chk("EMP_A2_BEATS_IAAFT", lambda: f"{sum(1 for k in inv_keys if a2[k]['diff'] > 0.0 and a2[k]['p_perm'] <= 0.0001)}/{len(inv_keys)}" == a2["invariants_beating_iaaft_p0001"] == "4/5")
    chk("EMP_A2_ICI", lambda: near(a2["echolock_ici_scheduler"]["clustered_burst_mse_singlethresh"] / a2["echolock_ici_scheduler"]["clustered_burst_mse_echolock"], a2["echolock_ici_scheduler"]["clustered_burst_mse_cut_ratio"], 0.001))
    chk("EMP_A2_P99", lambda: near(a2["echolock_ici_scheduler"]["clustered_burst_p99_singlethresh"] / a2["echolock_ici_scheduler"]["clustered_burst_p99_echolock"], a2["echolock_ici_scheduler"]["clustered_burst_p99_cut_ratio"], 0.001))
    xo = a2["transform_crossover_4bpw"]
    chk("EMP_A2_CROSSOVER", lambda: xo["rank1_sink_h64_db"] > xo["rank1_sink_slepian_packet_db"] and xo["duty_cycle_alpha_le_050_gain_range_db"][0] < xo["kv_trajectory_slepian_packet_vs_h64_db"] < xo["duty_cycle_alpha_le_050_gain_range_db"][1] and xo["duty_cycle_alpha_100_gain_db"] < xo["duty_cycle_alpha_le_050_gain_range_db"][0])

    a3 = arcs[_A3]
    fal = a3["cave_shadow_4regime_falsification"]
    tr = a3["transform_router_4bpw"]
    chk("EMP_A3_CLIPS", lambda: a3["cal_clips"] + a3["held_out_eval_clips"] == a3["total_clips"] == 245)
    chk("EMP_A3_DECADES", lambda: near(math.log10(a3["freq_max_hz"] / a3["freq_min_hz"]), a3["freq_decades"], 0.001))
    chk("EMP_A3_F1", lambda: fal["held_out_macro_f1_real"] > fal["held_out_macro_f1_iaaft"] and fal["p_acc"] < 0.05)
    chk("EMP_A3_SIL", lambda: fal["held_out_silhouette_real"] > fal["held_out_silhouette_iaaft"] and fal["p_sil"] > 0.05)
    chk("EMP_A3_DCT_GAP", lambda: near(tr["d64_dct2_db"] - tr["d64_walsh_hadamard_db"], tr["d64_dct2_over_hadamard_db"], 1e-3))
    chk("EMP_A3_ROUTER_ORDER", lambda: tr["d64_dct2_db"] > tr["d64_slepian_dpss_db"] > tr["d64_walsh_hadamard_db"] and tr["d64_2feat_router_db"] > tr["d64_dct2_db"])

    a4 = arcs[_A4]
    t = a4["taste_topological_dispersion_eval"]
    stress = a4["hyperbolic_h3_vs_euclidean_r3_stress_ratio"]
    mm = a4["evolutionary_minimax_recorded"]
    chk("EMP_A4_COUNTS", lambda: a4["chemtastesdb_v21_valid_smiles"] == 4075 and a4["or_matrices_analyzed"] == 5 == len(stress))
    chk("EMP_A4_BS", lambda: near(t["bitterness_cov_trace"] / t["sweetness_cov_trace"], t["bitter_over_sweet_ratio"], 1e-3))
    chk("EMP_A4_BU", lambda: near(t["bitterness_cov_trace"] / t["umaminess_cov_trace"], t["bitter_over_umami_ratio"], 1e-3))
    chk("EMP_A4_TASTE", lambda: t["p_cov"] < 0.01 and t["pure_topology_roc_auc"] > 0.5)
    chk("EMP_A4_STRESS_RANGE", lambda: all(0.0 < v < 1.0 for v in stress.values()) and f"{min(stress.values()):.4f}\u2013{max(stress.values()):.4f}" in docs["README.md"])
    chk("EMP_A4_MINIMAX_BOUND", lambda: mm["derivation_in_this_tree"] is False and mm["implied_fn_fp_cost_ratio"] > mm["tas2r_tas1r_ratio"] == 25.0 and mm["bitter_manifold_eff_dim"] > 7.0)

    for idx, (doc, path, fmt) in enumerate(_DOC_FIGURES):
        chk(f"EMP_DOC_{idx:02d}", lambda doc=doc, path=path, fmt=fmt: f"{_dig(arcs, path):{fmt}}" in docs[doc])
    return out


def verify_empirical_consistency(arcs: dict[str, Any], docs: dict[str, str] | None = None) -> list[dict[str, Any]]:
    """Fail closed on the first failing recorded-figure check; return the full passing list otherwise."""
    results = evaluate_empirical_checks(arcs, read_study_documents() if docs is None else docs)
    for res in results:
        eo.require_ok(res["passed"], res["id"], "recorded-figure check failed (recorded values, derived values, or README/STUDY_REPORT disagree)")
    return results


def build_receipt() -> dict[str, Any]:
    """Compute exact witnesses, live stdlib checks, recorded-figure checks, and seal SHA-256 digests.

    overall_passed is derived from the checks; a failing check raises before sealing.
    """
    exact = eo.run_all_exact_witnesses(run_tamper_controls=True)
    actgram_live = run_live_actgram_ef_and_jensen_checks()
    xform_live = run_live_transform_crossover_checks()
    bayes_live = run_live_bayes_threshold_checks()
    arcs = recorded_empirical_arcs()
    emp_checks = verify_empirical_consistency(arcs)
    overall = bool(emp_checks) and all(c["passed"] for c in emp_checks) and exact["pure_q_zero_float"] is True and exact["r5_tamper_kills_count"] == 6

    core: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "study_slug": "natural-pattern-cave-shadows",
        "execution_profile": "cpu_only_stdlib_offline",
        "exact_q_witnesses": exact,
        "live_stdlib_checks": {
            "actgram_ef_and_jensen": actgram_live,
            "transform_crossover": xform_live,
            "bayes_threshold_sweep": bayes_live,
        },
        "empirical_arcs_status": "recorded_source_claims_not_replayable_from_this_tree",
        "empirical_arcs": arcs,
        "empirical_checks": emp_checks,
        "overall_passed": overall,
    }
    payload_sha = eo.sha256_bytes(eo.canonical_json_bytes(core))
    sealed = dict(core)
    sealed["payload_sha256"] = payload_sha
    sealed["certificate_sha256"] = eo.sha256_bytes(eo.canonical_json_bytes(sealed))
    return sealed


def validate_receipt(receipt: Any) -> None:
    """Validate receipt schema, SHA-256 chain, invariants, and exact recomputation parity."""
    eo.require_ok(isinstance(receipt, dict), "RECEIPT_TYPE", "receipt must be JSON object")
    eo.require_ok(receipt.get("schema_version") == SCHEMA_VERSION, "RECEIPT_SCHEMA", "schema_version mismatch")
    eo.require_ok(receipt.get("overall_passed") is True, "RECEIPT_OVERALL", "overall_passed must be True")

    payload_sha = receipt.get("payload_sha256")
    cert_sha = receipt.get("certificate_sha256")
    eo.require_ok(eo.is_hex64(payload_sha), "RECEIPT_PAYLOAD_HEX", "payload_sha256 must be 64-hex")
    eo.require_ok(eo.is_hex64(cert_sha), "RECEIPT_CERT_HEX", "certificate_sha256 must be 64-hex")

    unsigned = {k: v for k, v in receipt.items() if k not in ("payload_sha256", "certificate_sha256")}
    eo.require_ok(payload_sha == eo.sha256_bytes(eo.canonical_json_bytes(unsigned)), "RECEIPT_PAYLOAD_SHA", "payload_sha256 mismatch")
    with_payload = dict(unsigned)
    with_payload["payload_sha256"] = payload_sha
    eo.require_ok(cert_sha == eo.sha256_bytes(eo.canonical_json_bytes(with_payload)), "RECEIPT_CERT_SHA", "certificate_sha256 mismatch")

    recomputed = build_receipt()
    eo.require_ok(
        eo.canonical_json_bytes(receipt) == eo.canonical_json_bytes(recomputed),
        "RECEIPT_DRIFT",
        "on-disk receipt diverges from fresh deterministic recomputation",
    )


def format_canonical_receipt_json(receipt: dict[str, Any]) -> str:
    """Format validated receipt deterministically with 2-space indent and LF ending."""
    validate_receipt(receipt)
    return json_dumps_pretty(receipt)


def json_dumps_pretty(obj: dict[str, Any]) -> str:
    import json
    return json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n"


def check_receipt_file(cert_path: Path) -> dict[str, Any]:
    """Read, parse, and validate on-disk receipt via hardened O_NOFOLLOW I/O."""
    raw_text = eo.read_strict_utf8_text(cert_path)
    loaded = eo.strict_json_loads(raw_text)
    validate_receipt(loaded)
    eo.require_ok(raw_text == format_canonical_receipt_json(loaded), "RECEIPT_FORMAT", "receipt JSON formatting is not canonical")
    return loaded


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify natural-pattern-cave-shadows exact operators and empirical receipts."
    )
    mode = parser.add_mutually_exclusive_group(required=False)
    mode.add_argument("--check", action="store_true", help="Validate on-disk receipt against fresh recomputation.")
    mode.add_argument("--write", action="store_true", help="Recompute and write canonical receipt JSON.")
    mode.add_argument("--json", action="store_true", help="Print canonical receipt JSON to stdout.")
    parser.add_argument("--cert-path", type=Path, default=DEFAULT_RECEIPT_PATH, help="Receipt file path.")
    args = parser.parse_args(argv)

    try:
        if args.write:
            receipt = build_receipt()
            formatted = format_canonical_receipt_json(receipt)
            args.cert_path.write_text(formatted, encoding="utf-8", newline="\n")
            print(f"WROTE {args.cert_path.name} certificate_sha256={receipt['certificate_sha256']}")
            return 0
        if args.json:
            receipt = build_receipt()
            sys.stdout.write(format_canonical_receipt_json(receipt))
            return 0
        receipt = check_receipt_file(args.cert_path)
        print(f"PASS {args.cert_path.name} certificate_sha256={receipt['certificate_sha256']}")
        return 0
    except eo.StudyError as exc:
        sys.stderr.write(f"FAIL {exc.code}: {exc.message}\n")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
