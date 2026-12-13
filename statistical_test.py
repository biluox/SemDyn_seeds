"""Paired per-seed ablation significance test (Junyi, path length l_r = 5).

Reads paired_seeds.csv and runs a two-sided paired t-test (scipy.stats.ttest_rel)
over the per-seed differences SemDyn - w/o RelDiff, for both the updated
12-seed protocol (seeds 10-21) and the original 6-seed protocol.

Usage:
    python statistical_test.py
"""
import csv
import numpy as np
from scipy import stats


def load(path="paired_seeds.csv"):
    updated, original = [], []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            row = [float(r["SemDyn"]), float(r["w_o_RelDiff"])]
            (updated if r["protocol"] == "updated" else original).append(row)
    return np.array(updated), np.array(original)


def report(name, arr):
    semdyn, wo = arr[:, 0], arr[:, 1]
    diff = semdyn - wo
    t, p = stats.ttest_rel(semdyn, wo)
    print(name + " (n = %d):" % len(semdyn))
    print("  SemDyn:      %.4f +/- %.4f" % (semdyn.mean(), semdyn.std(ddof=1)))
    print("  w/o RelDiff: %.4f +/- %.4f" % (wo.mean(), wo.std(ddof=1)))
    print("  mean paired difference: %+.4f +/- %.4f" % (diff.mean(), diff.std(ddof=1)))
    print("  all paired differences positive: %s" % bool((diff > 0).all()))
    print("  two-sided paired t-test: t = %.2f, df = %d, p = %.3g (%s)"
          % (t, len(semdyn) - 1, p, "p < 0.0001" if p < 0.0001 else "not significant"))
    print()


if __name__ == "__main__":
    updated, original = load()
    report("Updated 12-seed paired protocol (Junyi, l_r = 5, seeds 10-21)", updated)
    report("Original 6-seed paired protocol (Junyi, l_r = 5)", original)
