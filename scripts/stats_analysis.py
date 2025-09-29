#!/usr/bin/env python3
"""
ICSE-SEET maintainability stats pipeline.

Inputs:
  - cc_mi_metrics_latest.xlsx with sheets:
      * metrics
      * summary_by_problem
      * summary_by_difficulty_model

Outputs:
  - icse_seet_full_pairwise.csv
  - icse_seet_pass_rates.csv
  - icse_seet_stats_summary.csv

Methods:
  - Wilson 95% CIs for pass rates (MI >= 70 and CC_max <= 10)
  - Paired Wilcoxon tests on per-problem MI and CC_max (Model A vs Model B)
  - Bootstrap (5,000) percentile CI for median paired differences
  - Cliff's delta effect sizes (paired)
  - Benjamini–Hochberg FDR
  - McNemar exact test for paired pass/fail
  - Spearman correlation between MI and CC_max at artifact level
"""

import math
import numpy as np
import pandas as pd
from itertools import combinations
from pathlib import Path
from scipy import stats

ALPHA = 0.05
N_BOOT = 5000
RNG_SEED = 123

def wilson_ci(k, n, alpha=0.05):
    if n == 0:
        return (float("nan"), float("nan"))
    z = stats.norm.ppf(1 - alpha/2)
    phat = k / n
    denom = 1 + z**2/n
    center = (phat + z**2/(2*n)) / denom
    halfwidth = (z * math.sqrt((phat*(1-phat) + z**2/(4*n))/n)) / denom
    return (center - halfwidth, center + halfwidth)

def bootstrap_ci(data, alpha=0.05, n_boot=5000, random_state=42, statfn=np.median):
    rng = np.random.default_rng(random_state)
    data = np.asarray(data)
    boots = np.empty(n_boot, dtype=float)
    n = len(data)
    for i in range(n_boot):
        idx = rng.integers(0, n, n)
        boots[i] = statfn(data[idx])
    lo = np.percentile(boots, 100*alpha/2)
    hi = np.percentile(boots, 100*(1 - alpha/2))
    return lo, hi

def cliffs_delta(x, y):
    x = np.asarray(x); y = np.asarray(y)
    diff = x - y
    n_pos = np.sum(diff > 0)
    n_neg = np.sum(diff < 0)
    n = len(diff)
    if n == 0:
        return float("nan")
    return (n_pos - n_neg) / n

def bh_adjust(pvals, alpha=0.05):
    pvals = np.asarray(pvals, dtype=float)
    n = len(pvals)
    order = np.argsort(pvals)
    ranked = np.empty_like(order)
    ranked[order] = np.arange(1, n+1)
    adj = np.minimum(1, pvals * n / ranked)
    adj_ordered = adj[order]
    for i in range(n-2, -1, -1):
        adj_ordered[i] = min(adj_ordered[i], adj_ordered[i+1])
    adj[order] = adj_ordered
    reject = adj <= alpha
    return adj, reject

def mcnemar_exact(b, c):
    n = b + c
    if n == 0:
        return float("nan")
    return stats.binomtest(k=min(b, c), n=n, p=0.5, alternative='two-sided').pvalue

def main(xlsx_path: str, out_dir: str = "."):
    xl = pd.ExcelFile(xlsx_path)
    metrics = xl.parse("metrics")
    summary_by_problem = xl.parse("summary_by_problem")
    summary = summary_by_problem.rename(columns={"CC_max_mean":"CC_max","MI_mean":"MI"}).copy()

    # gate
    summary["Pass"] = ((summary["MI"] >= 70.0) & (summary["CC_max"] <= 10.0)).astype(int)

    # Wilson pass rates
    pass_rows = []
    def add_pass_rows(df, dlabel):
        for m in sorted(df["Model"].unique().tolist()):
            tmp = df[df["Model"] == m]
            n = tmp.shape[0]
            k = int(tmp["Pass"].sum())
            lo, hi = wilson_ci(k, n, alpha=ALPHA)
            pass_rows.append({"Difficulty": dlabel, "Model": m, "n": n, "k_pass": k,
                              "pass_rate": k/n if n>0 else float("nan"),
                              "ci95_lo": lo, "ci95_hi": hi})
    add_pass_rows(summary, "All Difficulties")
    for d in ["Easy Problem", "Medium Problem", "Hard Problem"]:
        add_pass_rows(summary[summary["Difficulty"] == d], d)

    pass_df = pd.DataFrame(pass_rows)
    Path(out_dir, "icse_seet_pass_rates.csv").write_text(pass_df.to_csv(index=False))

    # Pairwise per difficulty
    pair_rows = []
    for d in ["Easy Problem", "Medium Problem", "Hard Problem"]:
        df_d = summary[summary["Difficulty"] == d]
        mi_piv = df_d.pivot_table(index="Problem", columns="Model", values="MI", aggfunc="mean")
        cc_piv = df_d.pivot_table(index="Problem", columns="Model", values="CC_max", aggfunc="mean")
        pass_piv = df_d.pivot_table(index="Problem", columns="Model", values="Pass", aggfunc="max")
        models = sorted(df_d["Model"].unique().tolist())
        for a, b in combinations(models, 2):
            mi_ab = mi_piv[[a, b]].dropna()
            cc_ab = cc_piv[[a, b]].dropna()
            pass_ab = pass_piv[[a, b]].dropna()
            # MI
            if mi_ab.shape[0]>0:
                mi_diff = (mi_ab[a] - mi_ab[b]).to_numpy()
                try:
                    _, mi_p = stats.wilcoxon(mi_ab[a], mi_ab[b], zero_method="wilcox")
                except ValueError:
                    mi_p = float("nan")
                mi_med = float(np.median(mi_diff))
                mi_lo, mi_hi = bootstrap_ci(mi_diff, alpha=ALPHA, n_boot=N_BOOT, random_state=RNG_SEED, statfn=np.median)
                mi_delta = float(cliffs_delta(mi_ab[a].to_numpy(), mi_ab[b].to_numpy()))
            else:
                mi_med = mi_lo = mi_hi = mi_p = mi_delta = float("nan")
            # CC
            if cc_ab.shape[0]>0:
                cc_diff = (cc_ab[a] - cc_ab[b]).to_numpy()
                try:
                    _, cc_p = stats.wilcoxon(cc_ab[a], cc_ab[b], zero_method="wilcox")
                except ValueError:
                    cc_p = float("nan")
                cc_med = float(np.median(cc_diff))
                cc_lo, cc_hi = bootstrap_ci(cc_diff, alpha=ALPHA, n_boot=N_BOOT, random_state=RNG_SEED, statfn=np.median)
                cc_delta = float(cliffs_delta(cc_ab[a].to_numpy(), cc_ab[b].to_numpy()))
            else:
                cc_med = cc_lo = cc_hi = cc_p = cc_delta = float("nan")
            # McNemar
            if pass_ab.shape[0]>0:
                a_only = int(((pass_ab[a] == 1) & (pass_ab[b] == 0)).sum())
                b_only = int(((pass_ab[a] == 0) & (pass_ab[b] == 1)).sum())
                mc_p = float(mcnemar_exact(a_only, b_only))
                n_pairs = int(pass_ab.shape[0])
            else:
                a_only = b_only = n_pairs = 0
                mc_p = float("nan")
            pair_rows.append({
                "Difficulty": d,
                "Model_A": a, "Model_B": b,
                "N_common_problems_MI": int(mi_ab.shape[0]),
                "MI_median_delta_A_minus_B": mi_med,
                "MI_CI95_lo": mi_lo, "MI_CI95_hi": mi_hi,
                "MI_Wilcoxon_p": mi_p, "MI_Cliffs_delta": mi_delta,
                "N_common_problems_CC": int(cc_ab.shape[0]),
                "CC_median_delta_A_minus_B": cc_med,
                "CC_CI95_lo": cc_lo, "CC_CI95_hi": cc_hi,
                "CC_Wilcoxon_p": cc_p, "CC_Cliffs_delta": cc_delta,
                "N_pairs_gate": n_pairs,
                "McNemar_a_only": a_only, "McNemar_b_only": b_only,
                "McNemar_p": mc_p
            })
    pair_df = pd.DataFrame(pair_rows)

    # BH correction per difficulty
    pair_df["MI_p_adj"] = np.nan
    pair_df["CC_p_adj"] = np.nan
    pair_df["McNemar_p_adj"] = np.nan

    for d in ["Easy Problem", "Medium Problem", "Hard Problem"]:
        mask = pair_df["Difficulty"] == d
        mi_ps = pair_df.loc[mask, "MI_Wilcoxon_p"].fillna(1.0).to_numpy()
        cc_ps = pair_df.loc[mask, "CC_Wilcoxon_p"].fillna(1.0).to_numpy()
        mc_ps = pair_df.loc[mask, "McNemar_p"].fillna(1.0).to_numpy()
        pair_df.loc[mask, "MI_p_adj"] = bh_adjust(mi_ps, alpha=ALPHA)[0]
        pair_df.loc[mask, "CC_p_adj"] = bh_adjust(cc_ps, alpha=ALPHA)[0]
        pair_df.loc[mask, "McNemar_p_adj"] = bh_adjust(mc_ps, alpha=ALPHA)[0]

    Path(out_dir, "icse_seet_full_pairwise.csv").write_text(pair_df.to_csv(index=False))

    # Spearman (artifact level)
    metrics_clean = xl.parse("metrics").dropna(subset=["MI","CC_max"])
    rho, p = stats.spearmanr(metrics_clean["MI"], metrics_clean["CC_max"])
    corr = pd.DataFrame([{"Spearman_rho_MI_vs_CCmax": rho, "p_value": p}])
    Path(out_dir, "icse_seet_spearman.csv").write_text(corr.to_csv(index=False))

    # Tiny summary (Hard only, selected pairs)
    tiny_rows = []
    for (a, b) in [("DeepSeek", "Claude"), ("DeepSeek", "ChatGPT"), ("Claude", "ChatGPT"), ("DeepSeek", "Meta")]:
        row = pair_df[(pair_df.Difficulty=="Hard Problem") & (pair_df.Model_A==a) & (pair_df.Model_B==b)]
        if row.empty:
            continue
        r = row.iloc[0]
        tiny_rows.append({"Pair (Hard)": f"{a} - {b}", "Metric":"MI",
                          "Median Δ (A−B)": round(r["MI_median_delta_A_minus_B"], 2),
                          "95% CI": f"[{round(r['MI_CI95_lo'],2)}, {round(r['MI_CI95_hi'],2)}]",
                          "Wilcoxon p_adj": round(r["MI_p_adj"], 4),
                          "Cliff’s δ": round(r["MI_Cliffs_delta"], 2)})
        tiny_rows.append({"Pair (Hard)": f"{a} - {b}", "Metric":"CC_max",
                          "Median Δ (A−B)": round(r["CC_median_delta_A_minus_B"], 2),
                          "95% CI": f"[{round(r['CC_CI95_lo'],2)}, {round(r['CC_CI95_hi'],2)}]",
                          "Wilcoxon p_adj": round(r["CC_p_adj"], 4),
                          "Cliff’s δ": round(r["CC_Cliffs_delta"], 2)})
    tiny = pd.DataFrame(tiny_rows)
    Path(out_dir, "icse_seet_stats_summary.csv").write_text(tiny.to_csv(index=False))

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--xlsx", default="cc_mi_metrics_latest.xlsx")
    parser.add_argument("--out", default=".")
    args = parser.parse_args()
    main(args.xlsx, args.out)
