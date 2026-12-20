"""Consistency checks on Supplemental Information 1 that need no random-number generator.

Recomputes the paper's Table 1, Table 2, Table 5 and regression model from the file, and
checks how the file's columns relate to each other.
"""
import csv
import re

import numpy as np

with open("supplemental_information_1_raw_data.csv", newline="") as f:
    rows = list(csv.DictReader(f))
N = len(rows)


def col(name):
    return np.array([float(r[name]) for r in rows])


def ms(x, d):
    return f"{x.mean():.{d}f} ({x.std(ddof=1):.{d}f})"


obs = 0


def say(text):
    global obs
    obs += 1
    print(f"\n{obs}. {text}")


# ------------------------------------------------------------------ Table 1
say("Table 1 recomputed from the file (published values in brackets).")
for name, d, pub in [("Child_Age", 2, "9.44 (1.00), range 8-11"),
                     ("Parent_Age", 2, "35.19 (5.86), range 25-45"),
                     ("Sleep", 2, "7.25 (0.84)"),
                     ("Sleep (Including Nap)", 2, "7.75 (0.87)"),
                     ("Parent_Work_Hours_Minutes", 1, "486.6 (61.9)"),
                     ("Commute_Time_Minutes", 1, "58.8 (30.3)")]:
    x = col(name)
    rng_txt = f", range {x.min():.0f}-{x.max():.0f}" if name.endswith("Age") else ""
    print(f"   {name:28s} {ms(x, d)}{rng_txt}   [{pub}]")
for name, pub in [("Child_Gender", "106, 97"), ("Parent_Gender", "98, 105"),
                  ("Child_Grade", "77, 70, 56"), ("Parent_Occupation_Field", "53, 24, 26, 61, 39"),
                  ("School_Location", "165, 38"), ("Parent_Shift_Pattern", "113, 21, 45, 24"),
                  ("Structured_PA_Programs", "73, 130"), ("Academic_Tutoring", "92, 111"),
                  ("Transportation_Mode", "12, 28, 94, 61, 8"),
                  ("Parental Education Level", "13, 38, 32, 93, 27"),
                  ("Parental Occupation", "10, 18, 73, 17, 69, 16")]:
    v, c = np.unique(col(name), return_counts=True)
    print(f"   {name:28s} counts {', '.join(str(k) for k in c)}   [{pub}]")

# ------------------------------------------------------------------ structure
tsbs = col("Total Support Behavior Score")
say("Row order: the 203 rows are in descending order of Total Support Behavior Score: "
    f"{bool(np.all(np.diff(tsbs) <= 0))}. Number of distinct scores: {len(np.unique(tsbs.round(9)))}.")
k = (col("Instrumental Support") * 2 + col("Emotional Support") * 3
     + col("Role Model") + col("On_site Participation"))
say("Total Support Behavior Score equals (2 x Instrumental + 3 x Emotional + Role Model + "
    f"On_site Participation) / 7 in {int(np.sum(np.abs(k / 7 - tsbs) < 1e-9))} of {N} rows.")

wd, we, tot = col("Parent.MVPA.weekday"), col("Parent.MVPA.weekend"), col("Parent.MVPA.Total")
say("Parent.MVPA.Total equals the plain mean (weekday + weekend) / 2 to 1e-9 in "
    f"{int(np.sum(np.abs((wd + we) / 2 - tot) < 1e-9))} of {N} rows; the 5:2 day-weighted mean "
    f"(5 x weekday + 2 x weekend) / 7 in {int(np.sum(np.abs((5 * wd + 2 * we) / 7 - tot) < 1e-6))} rows.")

lines = []
for who in ("Parent", "Child"):
    for per in ("Total", "weekday", "weekend"):
        lpa, mvpa, tpa = (col(f"{who}.{a}.{per}") for a in ("LPA", "MVPA", "TPA"))
        n_eq = int(np.sum(np.abs(lpa + mvpa - tpa) < 0.01))
        lines.append(f"   {who}.TPA.{per}: equals LPA + MVPA (to 0.01 min) in {n_eq} of {N} rows; "
                     f"TPA - (LPA + MVPA) ranges {np.min(tpa - lpa - mvpa):.1f} to {np.max(tpa - lpa - mvpa):.1f}")
say("Table 2's footnote defines TPA as \"total physical activity (LPA + MVPA)\". In the file:\n"
    + "\n".join(lines))

lines = []
for who in ("Parent", "Child"):
    for a in ("MVPA", "LPA", "TPA", "sedentary"):
        t, d, e = (col(f"{who}.{a}.{p}") for p in ("Total", "weekday", "weekend"))
        n_between = int(np.sum((t >= np.minimum(d, e) - 1e-9) & (t <= np.maximum(d, e) + 1e-9)))
        lines.append(f"   {who}.{a}: Total lies between weekday and weekend in {n_between} of {N} rows")
say("Total versus weekday and weekend values of the same measure:\n" + "\n".join(lines))

say("Zeros in accelerometer columns (minutes per day): " + ", ".join(
    f"{c} {int(np.sum(col(c) == 0))}" for c in rows[0]
    if (c.startswith("Parent.") or c.startswith("Child.")) and np.sum(col(c) == 0) > 0) + ".")

say("Duplicated columns: Device Availability = Number of Devices + 1 in "
    f"{int(np.sum(col('Device Availability') == col('Number of Devices') + 1))} of {N} rows; "
    "ContactTime.weekday, .weekday.Coding and .weekday.Coding.MissingFilled identical in "
    f"{int(np.sum((col('ContactTime.weekday') == col('ContactTime.weekday.Coding')) & (col('ContactTime.weekday') == col('ContactTime.weekday.Coding.MissingFilled'))))} rows; "
    "weekend versions identical in "
    f"{int(np.sum((col('ContactTime.weekend') == col('ContactTime.weekend.Coding')) & (col('ContactTime.weekend') == col('ContactTime.weekend.Coding.MissingFilled'))))} rows. "
    f"Season is 1 in {int(np.sum(col('Season') == 1))} of {N} rows.")

say("Child_Age minus Child_Grade: " + ", ".join(
    f"{int(v)} in {int(c)} rows" for v, c in zip(*np.unique(col("Child_Age") - col("Child_Grade"), return_counts=True))) + ".")

# ------------------------------------------------------------------ Table 2
def norm(s):
    return re.sub(r"[^a-z]", "", s.lower())


file_cols = {norm(c): c for c in rows[0]}
with open("table2_published.csv", newline="") as f:
    t2 = list(csv.reader(f))
head = t2[0][1:]
n_cells = n_same = 0
worst = (0, "")
for r in t2[1:]:
    pv = file_cols[norm(r[0])]
    for h, cell in zip(head, r[1:]):
        cv = file_cols[norm(h)]
        pub = float(cell.replace("−", "-").replace("*", ""))
        dec = len(cell.replace("*", "").split(".")[-1]) if "." in cell else 0
        rr = np.corrcoef(col(pv), col(cv))[0, 1]
        n_cells += 1
        if round(rr, max(dec, 1) if dec else 0) == pub or abs(rr - pub) <= 0.5 * 10 ** -max(dec, 1) + 1e-12:
            n_same += 1
        elif abs(rr - pub) > worst[0]:
            worst = (abs(rr - pub), f"{pv} x {cv}: file {rr:.3f}, Table 2 {cell}")
say(f"Table 2: {n_same} of {n_cells} Pearson correlations recomputed from the file equal the "
    f"printed value at its printed precision. Largest difference: {worst[1] or 'none'}.")

# ------------------------------------------------------------------ regression
y = col("Child.MVPA.Total")
X = np.column_stack([np.ones(N), col("Child_Age"), col("Child_Gender"), col("Media Environment"),
                     tsbs, col("Parent.MVPA.weekend"), col("Parent.sedentary.weekend")])
names = ["intercept", "child age", "child gender", "media environment", "total support",
         "parent weekend MVPA", "parent weekend sedentary"]
b, *_ = np.linalg.lstsq(X, y, rcond=None)
res = y - X @ b
r2 = 1 - res @ res / np.sum((y - y.mean()) ** 2)
F = (r2 / 6) / ((1 - r2) / (N - 7))
say("Regression of Child.MVPA.Total on the six predictors of the final model (Results): "
    + ", ".join(f"{n} B = {v:.2f}" for n, v in zip(names[1:], b[1:]))
    + f"; R^2 = {r2:.3f}, F(6, {N - 7}) = {F:.3f}. Published: total support B = 9.19, parent "
    "weekend MVPA B = 0.33, parent weekend sedentary B = -0.05, media environment B = -7.45, "
    "child gender B = -8.84; R^2 12.5%, F(6, 196) = 4.68.")

# ------------------------------------------------------------------ Table 5
with open("table5_published.csv", newline="") as f:
    t5 = list(csv.reader(f))[1:]
gender_dyad = {"Father_Daughter": (1, 2), "Father_Son": (1, 1), "Mother_Daughter": (2, 2), "Mother_Son": (2, 1)}
n_ok = 0
lines = []
for factor, group, n_pub, m_pub, sd_pub, se_pub in t5:
    if factor == "Gender dyad":
        pg, cg = gender_dyad[group]
        mask = (col("Parent_Gender") == pg) & (col("Child_Gender") == cg)
    else:
        name = "Parental Occupation" if factor.startswith("Occupation") else "Parental Education Level"
        mask = col(name) == float(group.split()[0])
    x = y[mask]
    got = (str(mask.sum()), f"{x.mean():.2f}", f"{x.std(ddof=1):.2f}", f"{x.std(ddof=1) / np.sqrt(len(x)):.2f}")
    same = got == (n_pub, m_pub, sd_pub, se_pub)
    n_ok += same
    if not same:
        lines.append(f"   {factor} {group}: file n={got[0]} mean {got[1]} SD {got[2]} SE {got[3]} "
                     f"(unrounded SE {x.std(ddof=1) / np.sqrt(len(x)):.4f}); "
                     f"Table 5 n={n_pub} mean {m_pub} SD {sd_pub} SE {se_pub}")
say(f"Table 5 (child MVPA by group): {n_ok} of {len(t5)} rows (n, mean, SD, SE) recomputed from "
    "Child.MVPA.Total equal the printed row." + ("\n" + "\n".join(lines) if lines else ""))
