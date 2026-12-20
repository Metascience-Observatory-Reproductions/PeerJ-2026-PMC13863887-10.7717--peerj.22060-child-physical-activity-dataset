"""Regenerate 20 columns of Supplemental Information 1 (PeerJ 14:e22060, Sheet1) with NumPy.

Two seeded streams of NumPy's legacy RandomState:
  * seed 540: the 13 participant-characteristic columns A-M (Child_Grade ... School_Location);
  * seed 500: seven accelerometer and sleep columns (Parent.MVPA.*, Child.LPA.Total,
    Child.LPA.weekday, Sleep, Sleep (Including Nap)).

Integer and category columns must equal the generated values exactly. Decimal columns are
stored in the xlsx file with 15 significant digits, so a decimal cell counts as reproduced when
it equals the generated value rounded to 15 significant digits. A cell that differs only by one
unit in the 15th significant digit is listed separately and NOT counted as reproduced. Any
larger difference is a mismatch and makes the script exit with status 1.

Writes compare.csv (published, generated, diff for every cell).
"""
import csv
import sys

import numpy as np

N = 203
DATA = "supplemental_information_1_raw_data.csv"

with open(DATA, newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == N
published = {col: [r[col] for r in rows] for col in rows[0]}

# ---------------------------------------------------------------- seed 540
rng = np.random.RandomState(540)
gen = {}
kind = {}  # "category", "integer" or "decimal"

gen["Child_Grade"] = rng.choice([3, 4, 5], N, p=[0.40, 0.35, 0.25])
kind["Child_Grade"] = "category"

u_age = rng.random_sample(N)
cut = np.where(gen["Child_Grade"] == 3, 0.6, np.where(gen["Child_Grade"] == 4, 0.5, 0.4))
gen["Child_Age"] = np.where(u_age < cut, gen["Child_Grade"] + 5, gen["Child_Grade"] + 6)
kind["Child_Age"] = "integer"

gen["Child_Gender"] = rng.choice([1, 2], N, p=[0.52, 0.48])
kind["Child_Gender"] = "category"
gen["Parent_Gender"] = rng.choice([1, 2], N, p=[0.5, 0.5])
kind["Parent_Gender"] = "category"
gen["Parent_Age"] = rng.randint(25, 46, N)
kind["Parent_Age"] = "integer"
gen["Parent_Occupation_Field"] = rng.choice([1, 2, 3, 4, 5], N, p=[0.20, 0.15, 0.15, 0.30, 0.20])
kind["Parent_Occupation_Field"] = "category"

work_raw = rng.normal(480, 60, N)          # printed as int(), i.e. truncated
gen["Parent_Work_Hours_Minutes"] = work_raw
kind["Parent_Work_Hours_Minutes"] = "truncated"

gen["Parent_Shift_Pattern"] = rng.choice([1, 2, 3, 4], N, p=[0.6, 0.1, 0.2, 0.1])
kind["Parent_Shift_Pattern"] = "category"

commute_raw = rng.normal(60, 30, N)        # clipped at 10, then int()
gen["Commute_Time_Minutes"] = np.clip(commute_raw, 10, None)
kind["Commute_Time_Minutes"] = "truncated"

gen["Structured_PA_Programs"] = rng.choice([1, 2], N, p=[0.35, 0.65])
kind["Structured_PA_Programs"] = "category"
gen["Academic_Tutoring"] = rng.choice([1, 2], N, p=[0.45, 0.55])
kind["Academic_Tutoring"] = "category"
gen["Transportation_Mode"] = rng.choice([1, 2, 3, 4, 5], N, p=[0.10, 0.10, 0.50, 0.25, 0.05])
kind["Transportation_Mode"] = "category"
gen["School_Location"] = rng.choice([1, 2], N, p=[0.85, 0.15])
kind["School_Location"] = "category"

# ---------------------------------------------------------------- seed 500
# Total Support Behavior Score is an input (it is not reproduced): a multiple of 1/7, rows in
# descending order. The file stores it with 15 digits; k/7 is the exact score.
tsbs_k = np.array([round(float(v) * 7) for v in published["Total Support Behavior Score"]])
tsbs = tsbs_k / 7
# the same scores written as run lengths (used in README's program)
levels, counts = np.unique(tsbs_k, return_counts=True)
assert np.array_equal(np.repeat(np.arange(32, 7, -1) / 7, counts[::-1]), tsbs)

rng = np.random.RandomState(500)
mvpa_wd = rng.normal(60, 20, N) + 0.25 * tsbs                  # normal draws 0-202
mvpa_we = np.clip(rng.normal(45, 20, N) + 0.5 * tsbs, 0, None)  # draws 203-405
for block in range(2, 10):                                       # draws 406-2029, not reproduced
    rng.normal(0, 1, N)
lpa_tot = rng.normal(120, 25, N)                                 # draws 2030-2232
lpa_wd = rng.normal(0.6 * lpa_tot, 10)                           # draws 2233-2435
for block in range(12, 16):                                      # draws 2436-3247, not reproduced
    rng.normal(0, 1, N)
sleep = np.clip(rng.normal(7.2, 0.8, N), 5, None)                # draws 3248-3450
nap = sleep + rng.normal(0.5, 0.3, N)                            # draws 3451-3653

for col, v in [("Parent.MVPA.Total", (mvpa_wd + mvpa_we) / 2),
               ("Parent.MVPA.weekday", mvpa_wd), ("Parent.MVPA.weekend", mvpa_we),
               ("Child.LPA.Total", lpa_tot), ("Child.LPA.weekday", lpa_wd),
               ("Sleep", sleep), ("Sleep (Including Nap)", nap)]:
    gen[col] = v
    kind[col] = "decimal"

SEED = {c: 540 for c in list(gen)[:13]}
SEED.update({c: 500 for c in list(gen)[13:]})
ORDER = [c for c in published if c in gen]  # the sheet's own column order


def last_digit_unit(x):
    """One unit in the 15th significant digit of x."""
    return 10.0 ** (np.floor(np.log10(abs(x))) - 14)


def tie_distance(x):
    """How far x is from a rounding tie at the 15th significant digit, in units of that digit."""
    scaled = abs(x) / last_digit_unit(x)
    return abs((scaled - np.floor(scaled)) - 0.5)


reproduced = {}
last_digit = {}
mismatch = {}
at_bound = {}
tie_dist = []
out_cols = ["sheet_row"]
for c in ORDER:
    out_cols += [f"{c}_published", f"{c}_generated", f"{c}_diff"]
table = [[r["sheet_row"]] for r in rows]

for c in ORDER:
    reproduced[c] = last_digit[c] = mismatch[c] = at_bound[c] = 0
    for i in range(N):
        p_text = published[c][i]
        g = gen[c][i]
        if kind[c] in ("category", "integer"):
            ok = int(p_text) == int(g)
            g_text = str(int(g))
            diff = "" if kind[c] == "category" else ("0" if ok else f"{int(p_text) - int(g):.2e}")
            reproduced[c] += ok
            mismatch[c] += not ok
        elif kind[c] == "truncated":
            ok = int(p_text) == int(g)
            g_text = repr(float(g))
            d = float(p_text) - float(g)
            diff = "0" if d == 0 else f"{d:.2e}"
            reproduced[c] += ok
            mismatch[c] += not ok
            at_bound[c] += c == "Commute_Time_Minutes" and commute_raw[i] < 10
        else:
            p = float(p_text)
            g_text = repr(float(g))
            d = p - float(g)
            diff = "0" if d == 0 else f"{d:.2e}"
            if p == float(f"{float(g):.15g}"):
                reproduced[c] += 1
                if (c == "Parent.MVPA.weekend" and p == 0) or (c == "Sleep" and p == 5):
                    at_bound[c] += 1
            elif abs(d) <= 1.0001 * last_digit_unit(g):
                last_digit[c] += 1
                tie_dist.append(tie_distance(float(g)))
            else:
                mismatch[c] += 1
        table[i] += [p_text, g_text, diff]

with open("compare.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(out_cols)
    w.writerows(table)

print("Supplemental Information 1, Sheet1, rows 2-204 (203 dyads)\n")
print(f"{'column':30s} {'seed':>4s} {'reproduced':>10s} {'last digit':>10s} {'mismatch':>8s}  note")
for c in ORDER:
    note = []
    if at_bound[c]:
        note.append(f"{at_bound[c]} held at the bound")
    print(f"{c:30s} {SEED[c]:4d} {reproduced[c]:10d} {last_digit[c]:10d} {mismatch[c]:8d}  {'; '.join(note)}")

n_rep = sum(reproduced.values())
n_last = sum(last_digit.values())
n_bad = sum(mismatch.values())
n_540 = sum(reproduced[c] for c in ORDER if SEED[c] == 540)
n_500 = sum(reproduced[c] for c in ORDER if SEED[c] == 500)
print(f"\nseed 540: {n_540} cells; seed 500: {n_500} cells")
if n_last:
    print(f"{n_last} decimal cells differ from the generated value by one unit in the 15th "
          f"significant digit (not counted); the generated value of each lies within "
          f"{max(tie_dist):.2f} units of a rounding tie at that digit.")
print("wrote compare.csv")
if n_bad:
    print(f"{n_bad} cells do not match")
    sys.exit(1)
claimed = n_rep
print(f"{claimed} of {claimed} claimed cells reproduced at the file's stored precision "
      f"({20 * N - claimed} more of the {20 * N} cells in these 20 columns differ only in the 15th significant digit)")
