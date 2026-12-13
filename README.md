# Reproducibility — Ablation Study (Table 5 / Tables R1–R2)

This repository provides the per-seed results and the statistical testing script
used to compute the ablation significance statements in the revised manuscript
(Section 5.7, Table 5) and in the rebuttal (Tables R1–R2).

## Directory layout

| Path | Description |
| --- | --- |
| `paired_seeds.csv` | Paired run-level results of the full model (SemDyn) versus w/o RelDiff at Junyi path length `l_r = 5` (Table R2), for both the original six-seed run and the updated twelve-seed run. |
| `statistical_test.py` | Two-sided paired t-test script (`scipy.stats.ttest_rel`) that reproduces the significance statements. |
| `results_all_seeds.csv` | Per-seed learning effectiveness `E_p` of all five variants across Junyi / ASSIST09 and `l_r = 5 / 10 / 20` (Table 5 / Table R1), seeds 10–21. |
| `per_seed_tables/` | One Word document per seed (`Seed_10.docx` … `Seed_21.docx`) with the same per-seed ablation results in table form. |

## Comparators

- **SemDyn (full model)** — the complete model, comprising the multi-attribute
  semantic enhancement, the knowledge-structure enhancement, the
  learner-specific relative-difficulty offset `Δd_s,ij` (Eqs. 13–14 of the revised
  manuscript), and the difficulty-fluctuation reward `R_d` (Eq. 19).

- **w/o RelDiff** — the ablation variant obtained from the full model by removing
  the relative-difficulty offset component, so that the concept difficulty
  reduces to the fixed concept difficulty `d_j` (Eq. 12). All other components
  (semantic enhancement, knowledge-structure enhancement, and the difficulty
  reward) are identical to the full model.

## Paired protocol

Both variants are trained and evaluated under the same paired protocol: at each
seed they share the same students, initial interaction logs, learning targets,
and per-seed evaluation set of 25,600 episodes.

## Data

`paired_seeds.csv` contains the per-seed learning effectiveness `E_p` of the full
model versus w/o RelDiff at Junyi path length 5:

- `updated` — the twelve-seed paired protocol (seeds 10–21) reported in Table R2.
- `original` — the original six-seed run of the previous submission, as discussed
  in the response to the reviewer.

## Running the test

```bash
python statistical_test.py
```

Expected output (updated 12-seed protocol):

```
SemDyn:      0.3464 +/- 0.0036
w/o RelDiff: 0.3382 +/- 0.0024
mean paired difference: +0.0082 +/- 0.0041
all paired differences positive: True
two-sided paired t-test: t = 6.90, df = 11, p = 2.59e-05 (p < 0.0001)
```

Dependencies: `numpy`, `scipy`.
