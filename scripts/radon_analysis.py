#!/usr/bin/env python3
"""
Radon batch exporter:
- Recursively scans:
    Easy Problem/WC*/ *.py
    Medium Problem/WC*/ *.py
    Hard Problem/WC*/ *.py
- Computes:
    * Cyclomatic Complexity (per function) via radon.complexity.cc_visit
      -> reports per-file CC_min/CC_avg/CC_max + CC_sum (module total)
    * Maintainability Index (per file) via radon.metrics.mi_visit
    * SLOC via radon.raw.analyze
- Maps file names to models: 1.py→ChatGPT, 2.py→Claude, 3.py→Meta, 4.py→DeepSeek
- Exports to Excel with a raw sheet and two helpful summaries.

Usage:
    python radon_export.py --root "." --out "cc_mi_metrics.xlsx"
"""

import argparse
from pathlib import Path
import math
import traceback
import pandas as pd

from radon.complexity import cc_visit, cc_rank
from radon.metrics import mi_visit, mi_rank
from radon.raw import analyze as raw_analyze

DIFFICULTY_DIRS = {"Easy Problem", "Medium Problem", "Hard Problem"}

MODEL_MAP = {
    "chatgpt": "ChatGPT",
    "claude": "Claude",
    "llama": "Meta",
    "deepseek": "DeepSeek"  # adjust if you use something else for 4.py
}

def model_from_filename(name: str) -> str:
    stem = Path(name).stem
    return MODEL_MAP.get(stem, stem)

def analyze_file(path: Path):
    """Return dict of metrics for a single .py file using radon."""
    code = path.read_text(encoding="utf-8", errors="ignore")

    # CC per function/method
    blocks = cc_visit(code)
    cc_values = [b.complexity for b in blocks]
    if cc_values:
        cc_min = min(cc_values)
        cc_avg = sum(cc_values) / len(cc_values)
        cc_max = max(cc_values)
        cc_sum = sum(cc_values)  # often used as "module complexity" penalty in MI
        cc_rank_max = cc_rank(cc_max)
    else:
        # no functions/methods found: treat complexity as 1
        cc_min = cc_avg = cc_max = cc_sum = 1
        cc_rank_max = cc_rank(cc_max)

    # Maintainability Index (file-level)
    mi = mi_visit(code, multi=False)
    mi_r = mi_rank(mi)

    # Raw metrics: SLOC, etc.
    raw = raw_analyze(code)
    sloc = raw.sloc

    return {
        "CC_min": cc_min,
        "CC_avg": round(cc_avg, 3),
        "CC_max": cc_max,
        "CC_rank(max)": cc_rank_max,
        "CC_sum": cc_sum,
        "SLOC": sloc,
        "MI": round(mi, 2),
        "MI_rank": mi_r,
    }

def walk_repo(root: Path):
    rows = []
    for diff_name in DIFFICULTY_DIRS:
        diff_dir = root / diff_name
        if not diff_dir.exists():
            continue
        for wc_dir in sorted(diff_dir.glob("WC*")):
            if not wc_dir.is_dir():
                continue
            for py in sorted(wc_dir.glob("*.py")):
                try:
                    m = analyze_file(py)
                except Exception:
                    # keep going; record the error row
                    err = traceback.format_exc(limit=2)
                    m = {
                        "CC_min": None, "CC_avg": None, "CC_max": None,
                        "CC_rank(max)": None, "CC_sum": None,
                        "SLOC": None, "MI": None, "MI_rank": None,
                        "Error": err.splitlines()[-1],
                    }
                rows.append({
                    "Difficulty": diff_name,
                    "Problem": wc_dir.name,
                    "File": py.name,
                    "Model": model_from_filename(py.name),
                    **m,
                    "Path": str(py),
                })
    return pd.DataFrame(rows)

def add_summary_sheets(df: pd.DataFrame, writer):
    # Summary by (Difficulty, Problem, Model)
    by_problem = (
        df.groupby(["Difficulty", "Problem", "Model"], dropna=False)
          .agg(CC_max_mean=("CC_max", "mean"),
               CC_sum=("CC_sum", "sum"),
               MI_mean=("MI", "mean"),
               Files=("File", "count"))
          .reset_index()
          .sort_values(["Difficulty", "Problem", "Model"])
    )
    by_problem.to_excel(writer, index=False, sheet_name="summary_by_problem")

    # Summary by (Difficulty, Model)
    by_diff_model = (
        df.groupby(["Difficulty", "Model"], dropna=False)
          .agg(CC_max_mean=("CC_max", "mean"),
               CC_sum=("CC_sum", "sum"),
               MI_mean=("MI", "mean"),
               Files=("File", "count"))
          .reset_index()
          .sort_values(["Difficulty", "Model"])
    )
    by_diff_model.to_excel(writer, index=False, sheet_name="summary_by_difficulty_model")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=str, default=".", help="Root containing the problem folders")
    ap.add_argument("--out", type=str, default="cc_mi_metrics.xlsx", help="Output Excel path")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    df = walk_repo(root)

    with pd.ExcelWriter(args.out, engine="openpyxl") as writer:
        df.sort_values(["Difficulty", "Problem", "File"]).to_excel(writer, index=False, sheet_name="metrics")
        add_summary_sheets(df, writer)

    print(f"✓ Wrote {args.out}")
    # quick counts
    print(df.groupby("Difficulty")["File"].count())

if __name__ == "__main__":
    main()
