"""Columns of Sheet1 that are NOT reproduced, compared with the seed-500 stream (NumPy only).

replay.py draws seed 500's standard-normal stream in 18 blocks of 203 (block j = draws
203*j to 203*j + 202). It uses blocks 0, 1, 10, 11, 16 and 17 and skips blocks 2-9 and 12-15.
This script prints, for every accelerometer column that replay.py does not reproduce, the two
blocks of draws (out of the first 40 blocks) with which it correlates most strongly, and how
well a least-squares fit on those blocks plus Total Support Behavior Score matches the values.
For reference it also prints the largest |r| between any of these columns and blocks 20-39,
which lie beyond the last block replay.py uses (block 17).
"""
import csv

import numpy as np

N = 203
with open("supplemental_information_1_raw_data.csv", newline="") as f:
    rows = list(csv.DictReader(f))


def col(name):
    return np.array([float(r[name]) for r in rows])


z = np.random.RandomState(500).standard_normal(40 * N)
blocks = [z[N * j: N * (j + 1)] for j in range(40)]
tsbs = col("Total Support Behavior Score")

cols = [c for c in rows[0] if (c.startswith("Parent.") or c.startswith("Child."))
        and c not in ("Parent.MVPA.Total", "Parent.MVPA.weekday", "Parent.MVPA.weekend",
                      "Child.LPA.Total", "Child.LPA.weekday")]
print(f"{'column':26s} {'block':>5s} {'r':>6s} {'block':>5s} {'r':>6s}  fit on both blocks + TSBS: "
      "R^2, median |residual|, rows within 1e-6")
for c in cols:
    y = col(c)
    r = np.array([np.corrcoef(y, b)[0, 1] for b in blocks])
    top = np.argsort(-np.abs(r))[:2]
    X = np.column_stack([np.ones(N), blocks[top[0]], blocks[top[1]], tsbs])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ coef
    r2 = 1 - res.var() / y.var()
    print(f"{c:26s} {top[0]:5d} {r[top[0]]:6.3f} {top[1]:5d} {r[top[1]]:6.3f}  "
          f"{r2:.3f}, {np.median(np.abs(res)):.2f} min, {int(np.sum(np.abs(res) < 1e-6))} rows")

null = max(abs(np.corrcoef(col(c), blocks[j])[0, 1]) for c in cols for j in range(20, 40))
print(f"\nlargest |r| between these {len(cols)} columns and blocks 20-39: {null:.3f}")
