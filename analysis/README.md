# ICSE-SEET Maintainability Stats

This repo-ready script reproduces the analysis for maintainability metrics from `cc_mi_metrics_latest.xlsx`.

## What it computes
- **Wilson 95% CIs** for pass rates (gate: `MI ≥ 70` and `CC_max ≤ 10`)
- **Paired Wilcoxon** tests on per-problem **MI** and **CC_max**
- **Bootstrap (5,000)** percentile **95% CIs** for **median paired differences**
- **Cliff’s δ** (effect size) on paired comparisons
- **Benjamini–Hochberg** FDR correction (`α = .05`) per difficulty
- **McNemar (exact)** test for the maintainability gate (paired outcomes)
- **Spearman** correlation between **MI** and **CC_max** across artifacts

## Usage
```bash
python3 analysis_icse_seet.py --xlsx cc_mi_metrics_latest.xlsx --out outdir
```

Outputs:
- `icse_seet_full_pairwise.csv` — Wilcoxon, bootstrap CIs, Cliff’s δ, McNemar, BH p_adj per difficulty & pair
- `icse_seet_pass_rates.csv` — per-model pass rates with Wilson 95% CIs (overall and by difficulty)
- `icse_seet_stats_summary.csv` — the tiny table for quick inclusion
- `icse_seet_spearman.csv` — Spearman ρ and p-value

## Statistical details

### Wilson 95% CI (pass rates)
For `k` passes out of `n`, the two-sided **Wilson** interval with `z = 1.96` is:

\[
\hat{p}_\mathrm{W} = \frac{\hat{p} + \frac{z^2}{2n}}{1+\frac{z^2}{n}},\quad
\mathrm{halfwidth} = \frac{z \sqrt{\frac{\hat{p}(1-\hat{p})}{n} + \frac{z^2}{4n^2}}}{1+\frac{z^2}{n}},\quad
\mathrm{CI}_{95\%} = \hat{p}_\mathrm{W} \pm \mathrm{halfwidth}
\]

### Bootstrap CI for median paired difference
For a paired difference vector \( d = x - y \), we resample with replacement **within pairs** and compute the **median** per bootstrap; CI is the 2.5/97.5 percentiles over **5,000** resamples (seed=123).

### Wilcoxon signed-rank (paired)
Nonparametric, two-sided test on matched problems. We report **p-values** and BH-adjust them **per difficulty**.

### Cliff’s δ (paired)
Computed on the sign of paired differences: \( \delta = (n_+ - n_-)/N \). Magnitudes: ~0.147 small, ~0.33 medium, ~0.474 large (Romano et al.).

### McNemar exact
For discordant counts \( b = A=1,B=0 \) and \( c = A=0,B=1 \), we run a **two-sided exact binomial** test on \( \min(b,c) \) with \( n=b+c \), \( p=0.5 \).

### Spearman
Rank correlation between **MI** and **CC_max** across all artifacts (`metrics` sheet).

---

License: MIT
