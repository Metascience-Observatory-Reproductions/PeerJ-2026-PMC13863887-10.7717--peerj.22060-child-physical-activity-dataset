# Reproducing data in "Correlates of children’s objectively measured physical activity within the family context: the role of parental behaviours" with a random number generator

**Summary**

- 4,035 cells in 20 of the 59 columns of Supplemental Information 1 ("Raw data", 203 child-parent
  dyads) equal the output of NumPy's legacy random-number generator: 2,639 cells in the 13
  participant-characteristic columns A-M from seed 540, and 1,396 cells in seven accelerometer and
  sleep columns from seed 500. A further 25 cells differ from the generated value only in the 15th
  significant digit and are not counted.
- The recipe is simple: `choice` with round probabilities for categories (grade, gender,
  occupation field, shift pattern, transport, school location), `randint(25, 46)` for parent age,
  `normal(480, 60)` and `normal(60, 30)` for work and commute minutes, and `normal(60, 20)`,
  `normal(45, 20)`, `normal(120, 25)` and `normal(7.2, 0.8)` for parent MVPA, child light activity
  and sleep, with parent MVPA shifted by 0.25 or 0.5 times the support score.
- The paper presents the file as its raw data: "203 child-parent dyads wore ActiGraph GT3X+
  accelerometers for seven days" and "Questionnaires assessed parental support, home media, and
  two socioeconomic indicators" (Abstract). No passage describes simulated or randomly generated
  values.
- The file is the one the paper analyses: Table 1, all 288 correlations of Table 2, 14 of 15 rows
  of Table 5 and the final regression model are recomputed from it at the printed precision.

**Paper.** Yiqing Xie, Yemin Han, Kai Xu. "Correlates of children’s objectively measured physical
activity within the family context: the role of parental behaviours." *PeerJ* 2026; 14: e22060.
[doi:10.7717/peerj.22060](https://doi.org/10.7717/peerj.22060) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13863887).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download Supplemental Information 1, `peerj-14-22060-s001.xlsx`
   ("Raw data"), from the article's supplementary files
   ([doi:10.7717/peerj.22060/supp-1](https://doi.org/10.7717/peerj.22060/supp-1), also listed on
   the article page at [doi:10.7717/peerj.22060](https://doi.org/10.7717/peerj.22060)). Open sheet
   `Sheet1`. The reproduced cells are rows 2-204 of columns A-M (`Child_Grade` to
   `School_Location`), AB-AD (`Parent.MVPA.Total`, `Parent.MVPA.weekday`, `Parent.MVPA.weekend`),
   AQ-AR (`Child.LPA.Total`, `Child.LPA.weekday`) and AZ-BA (`Sleep`, `Sleep (Including Nap)`).
   `supplemental_information_1_raw_data.csv` in this repository is a transcription of all 59
   columns and 203 data rows of that sheet, with the sheet row number in the first column.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/PeerJ-2026-PMC13863887-10.7717--peerj.22060-child-physical-activity-dataset.git
   cd PeerJ-2026-PMC13863887-10.7717--peerj.22060-child-physical-activity-dataset
   ```
3. **Install.** Python 3 and NumPy:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy
   versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
Supplemental Information 1, Sheet1, rows 2-204 (203 dyads)

column                         seed reproduced last digit mismatch  note
Child_Grade                     540        203          0        0  
Child_Age                       540        203          0        0  
Child_Gender                    540        203          0        0  
Parent_Gender                   540        203          0        0  
Parent_Age                      540        203          0        0  
Parent_Occupation_Field         540        203          0        0  
Parent_Work_Hours_Minutes       540        203          0        0  
Parent_Shift_Pattern            540        203          0        0  
Commute_Time_Minutes            540        203          0        0  16 held at the bound
Structured_PA_Programs          540        203          0        0  
Academic_Tutoring               540        203          0        0  
Transportation_Mode             540        203          0        0  
School_Location                 540        203          0        0  
Parent.MVPA.Total               500        194          9        0  
Parent.MVPA.weekday             500        200          3        0  
Parent.MVPA.weekend             500        198          5        0  2 held at the bound
Child.LPA.Total                 500        201          2        0  
Child.LPA.weekday               500        203          0        0  
Sleep                           500        199          4        0  1 held at the bound
Sleep (Including Nap)           500        201          2        0  

seed 540: 2639 cells; seed 500: 1396 cells
25 decimal cells differ from the generated value by one unit in the 15th significant digit (not counted); the generated value of each lies within 0.12 units of a rounding tie at that digit.
wrote compare.csv
4035 of 4035 claimed cells reproduced at the file's stored precision (25 more of the 4060 cells in these 20 columns differ only in the 15th significant digit)
   ```
   Success is the last line `4035 of 4035 claimed cells reproduced ...` and exit status 0. The
   script writes `compare.csv` with the published value, the generated value and their
   difference for every cell of the 20 columns.
5. **Check it by hand, without this repository's code.** Paste into a Python session:
   ```python
import numpy as np
rng = np.random.RandomState(540)
grade = rng.choice([3, 4, 5], 203, p=[0.40, 0.35, 0.25])
print("Child_Grade, rows 2-6:", grade[:5])
z = np.random.RandomState(500).standard_normal(2035)   # draws 0-2034
for v in 120 + 25 * z[2030:2035]:                     # draws 2030-2034
    print("Child.LPA.Total:", f"{v:.15g}")
   ```
   It prints:
   ```
   Child_Grade, rows 2-6: [4 4 3 4 5]
   Child.LPA.Total: 120.552574329523
   Child.LPA.Total: 152.746692681554
   Child.LPA.Total: 146.82564090982
   Child.LPA.Total: 107.111599771856
   Child.LPA.Total: 133.531134763352
   ```
   These equal `Sheet1` cells A2:A6 (`Child_Grade` 4, 4, 3, 4, 5) and AQ2:AQ6 (`Child.LPA.Total`
   120.552574329523, 152.746692681554, 146.82564090982, 107.111599771856, 133.531134763352).

## Dataset

Supplemental Information 1 is captioned "Raw data". Its `Sheet1` has one row per child-parent
dyad (203 rows) and 59 columns: participant characteristics (columns A-N), parental support and
home-environment questionnaire scores (O-AA), accelerometer minutes for parent and child (AB-AY),
sleep (AZ-BA) and parent-child contact time (BB-BG). A second sheet is the categorical codebook.

What the paper says about these data:

- Abstract: "203 child-parent dyads wore ActiGraph GT3X+ accelerometers for seven days.
  Questionnaires assessed parental support, home media, and two socioeconomic indicators
  (education and occupation)."
- Study design and ethics: "This cross-sectional study was conducted in Shanghai from November to
  December 2025."
- Participants: "a total of 203 valid child–parent dyads with both questionnaire data and
  accelerometer data were included in the final analysis."
- Objective physical activity measurement: "All accelerometer data were processed and variables
  were calculated using ActiLife 6.13.4"; "Sleep time, identified by parent-reported bedtimes and
  wake times, was removed from the analysis."
- Statistical analysis: "All analyses were conducted in R 4.3.1".
- Data Availability: "The data are available from the Supplemental Files."

The only random procedures the article mentions are the random selection of districts, schools
and classes (Participants) and "the Hartigan-Wong algorithm was employed with 25 random starts"
(Statistical analysis). No passage mentions simulated, synthetic or randomly generated data.

## Finding

This program generates every reproduced cell (it is also committed as `generate.py`):

```python
import csv
import numpy as np

N = 203  # child-parent dyads, one row each

# ---- Participant characteristics, columns A-M: seed 540 ----
rng = np.random.RandomState(540)

# Child_Grade: grade 3, 4 or 5
grade = rng.choice([3, 4, 5], N, p=[0.40, 0.35, 0.25])

# Child_Age: grade + 5, or grade + 6; the share of older children falls with grade
u = rng.random_sample(N)
cut = np.where(grade == 3, 0.6, np.where(grade == 4, 0.5, 0.4))
child_age = np.where(u < cut, grade + 5, grade + 6)

# Child_Gender and Parent_Gender: 1 = male, 2 = female
child_gender = rng.choice([1, 2], N, p=[0.52, 0.48])
parent_gender = rng.choice([1, 2], N, p=[0.5, 0.5])
# Parent_Age: whole years 25-45
parent_age = rng.randint(25, 46, N)
# Parent_Occupation_Field: codes 1-5
occupation_field = rng.choice([1, 2, 3, 4, 5], N, p=[0.20, 0.15, 0.15, 0.30, 0.20])

# Parent_Work_Hours_Minutes: normal, mean 480, SD 60, cut to a whole number
work_minutes = rng.normal(480, 60, N).astype(int)

# Parent_Shift_Pattern: codes 1-4
shift = rng.choice([1, 2, 3, 4], N, p=[0.6, 0.1, 0.2, 0.1])
# Commute_Time_Minutes: normal, mean 60, SD 30, at least 10, cut to a whole number
commute = np.clip(rng.normal(60, 30, N), 10, None).astype(int)

# Structured_PA_Programs, Academic_Tutoring: 1 = yes, 2 = no
structured_pa = rng.choice([1, 2], N, p=[0.35, 0.65])
tutoring = rng.choice([1, 2], N, p=[0.45, 0.55])
# Transportation_Mode: codes 1-5
transport = rng.choice([1, 2, 3, 4, 5], N, p=[0.10, 0.10, 0.50, 0.25, 0.05])

# School_Location: 1 = urban, 2 = suburban
location = rng.choice([1, 2], N, p=[0.85, 0.15])
# ---- Accelerometer and sleep columns: seed 500 ----
# Total Support Behavior Score is taken from the file as it stands (it is not
# reproduced). It is a multiple of 1/7 and the rows are sorted from 32/7 down to 8/7;
# these are the numbers of rows at each score.
rows_per_score = [2, 5, 2, 2, 3, 5, 12, 5, 17, 5, 6, 9, 17,
                  9, 17, 20, 16, 10, 9, 12, 6, 6, 4, 2, 2]
support = np.repeat(np.arange(32, 7, -1) / 7, rows_per_score)

rng = np.random.RandomState(500)

# Parent.MVPA.weekday: normal, mean 60, SD 20, plus 0.25 x support score
parent_mvpa_weekday = rng.normal(60, 20, N) + 0.25 * support

# Parent.MVPA.weekend: normal, mean 45, SD 20, plus 0.5 x support score, at least 0
parent_mvpa_weekend = np.clip(rng.normal(45, 20, N) + 0.5 * support, 0, None)

# Eight more blocks of 203 normal draws follow (draws 406-2029). The columns
# Parent.LPA.*, Parent.sedentary.* and Child.MVPA.* correlate with them, but
# their values are not reproduced.
for block in range(8):
    rng.normal(0, 1, N)

# Child.LPA.Total: normal, mean 120, SD 25
child_lpa_total = rng.normal(120, 25, N)

# Child.LPA.weekday: normal, mean 0.6 x Child.LPA.Total, SD 10
child_lpa_weekday = rng.normal(0.6 * child_lpa_total, 10)

# Four more blocks of 203 normal draws (draws 2436-3247), not reproduced; the
# columns Child.LPA.weekend and Child.sedentary.* correlate with them.
for block in range(4):
    rng.normal(0, 1, N)

# Sleep: normal, mean 7.2 h, SD 0.8 h, at least 5 h
sleep = np.clip(rng.normal(7.2, 0.8, N), 5, None)

# Sleep (Including Nap): Sleep plus a normal nap, mean 0.5 h, SD 0.3 h
sleep_with_nap = sleep + rng.normal(0.5, 0.3, N)

# Parent.MVPA.Total: the mean of weekday and weekend
parent_mvpa_total = (parent_mvpa_weekday + parent_mvpa_weekend) / 2

# ---- Write the 20 columns ----
columns = {
    "Child_Grade": grade, "Child_Age": child_age, "Child_Gender": child_gender,
    "Parent_Gender": parent_gender, "Parent_Age": parent_age,
    "Parent_Occupation_Field": occupation_field, "Parent_Work_Hours_Minutes": work_minutes,
    "Parent_Shift_Pattern": shift, "Commute_Time_Minutes": commute,
    "Structured_PA_Programs": structured_pa, "Academic_Tutoring": tutoring,
    "Transportation_Mode": transport, "School_Location": location,
    "Parent.MVPA.Total": parent_mvpa_total, "Parent.MVPA.weekday": parent_mvpa_weekday,
    "Parent.MVPA.weekend": parent_mvpa_weekend, "Child.LPA.Total": child_lpa_total,
    "Child.LPA.weekday": child_lpa_weekday, "Sleep": sleep, "Sleep (Including Nap)": sleep_with_nap,
}
with open("generated.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(columns)
    for i in range(N):
        writer.writerow([f"{columns[name][i]:.15g}" for name in columns])
```

- **Seed 540, columns A-M**, in the sheet's column order, one call per column. Categories come
  from `choice` with round probabilities; the probabilities shown are the roundest values whose
  cumulative boundaries separate the draws (any probabilities with the same boundaries give the
  same cells). `Child_Age` is grade + 5 or grade + 6 from one uniform draw per row with a cut of
  0.6, 0.5 or 0.4 by grade. `Parent_Work_Hours_Minutes` is `normal(480, 60)` cut to an integer
  (range 336-647). `Commute_Time_Minutes` is `normal(60, 30)` raised to at least 10 and cut to an
  integer; 16 rows sit at 10.
- **Seed 500, accelerometer and sleep columns.** Each column takes a block of 203 normal draws.
  `Parent.MVPA.weekday` and `Parent.MVPA.weekend` add 0.25 and 0.5 times the row's Total Support
  Behavior Score to `normal(60, 20)` and `normal(45, 20)`; two weekend values are negative and
  are printed as 0. `Parent.MVPA.Total` is the plain mean of the two, from the unrounded values.
  `Child.LPA.weekday` is a normal draw centred on 0.6 x `Child.LPA.Total`. `Sleep` is
  `normal(7.2, 0.8)` raised to at least 5 (one row), and `Sleep (Including Nap)` adds a
  `normal(0.5, 0.3)` nap to it.
- Draws 406-2029 and 2436-3247 are skipped by the program: the columns that use them are not
  reproduced (see "Not explained").
- `Season` (column N) is 1 in every row and takes no draws.
- The paper does not say that any of these values were simulated.

How to run and check it: see "How to reproduce" above.

## Published vs generated values

Generated values are shown as the file stores them (integers cut from the generated value; decimals
at 15 significant digits). All rows are in `compare.csv`.

Seed 540 (five of the 13 columns):

<table>
<tr><th rowspan="2">sheet row</th><th colspan="2"><code>Child_Grade</code></th><th colspan="2"><code>Child_Age</code></th><th colspan="2"><code>Parent_Age</code></th><th colspan="2"><code>Parent_Work_Hours_Minutes</code></th><th colspan="2"><code>Commute_Time_Minutes</code></th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>4</td><td>4</td><td>9</td><td>9</td><td>39</td><td>39</td><td>522</td><td>522</td><td>96</td><td>96</td></tr>
<tr><td>3</td><td>4</td><td>4</td><td>9</td><td>9</td><td>36</td><td>36</td><td>490</td><td>490</td><td>10</td><td>10</td></tr>
<tr><td>4</td><td>3</td><td>3</td><td>8</td><td>8</td><td>25</td><td>25</td><td>620</td><td>620</td><td>78</td><td>78</td></tr>
<tr><td>5</td><td>4</td><td>4</td><td>9</td><td>9</td><td>26</td><td>26</td><td>492</td><td>492</td><td>59</td><td>59</td></tr>
<tr><td>6</td><td>5</td><td>5</td><td>11</td><td>11</td><td>31</td><td>31</td><td>475</td><td>475</td><td>96</td><td>96</td></tr>
<tr><td colspan="11">(rows 7-201 in <code>compare.csv</code>)</td></tr>
<tr><td>202</td><td>3</td><td>3</td><td>9</td><td>9</td><td>36</td><td>36</td><td>512</td><td>512</td><td>17</td><td>17</td></tr>
<tr><td>203</td><td>3</td><td>3</td><td>8</td><td>8</td><td>36</td><td>36</td><td>576</td><td>576</td><td>46</td><td>46</td></tr>
<tr><td>204</td><td>3</td><td>3</td><td>8</td><td>8</td><td>42</td><td>42</td><td>483</td><td>483</td><td>55</td><td>55</td></tr>
</table>

Seed 500 (four of the seven columns). Row 203 of `Child.LPA.Total` is one of the 25 cells that
differ in the 15th significant digit:

<table>
<tr><th rowspan="2">sheet row</th><th colspan="2"><code>Parent.MVPA.weekday</code></th><th colspan="2"><code>Parent.MVPA.weekend</code></th><th colspan="2"><code>Child.LPA.Total</code></th><th colspan="2"><code>Sleep</code></th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>53.5955855282304</td><td>53.5955855282304</td><td>75.7123616863984</td><td>75.7123616863984</td><td>120.552574329523</td><td>120.552574329523</td><td>7.77025583905329</td><td>7.77025583905329</td></tr>
<tr><td>3</td><td>64.4780354903966</td><td>64.4780354903966</td><td>44.0376189222645</td><td>44.0376189222645</td><td>152.746692681554</td><td>152.746692681554</td><td>6.96980050980476</td><td>6.96980050980476</td></tr>
<tr><td>4</td><td>74.7631903685659</td><td>74.7631903685659</td><td>41.2635608935779</td><td>41.2635608935779</td><td>146.82564090982</td><td>146.82564090982</td><td>7.45229536609006</td><td>7.45229536609006</td></tr>
<tr><td>5</td><td>99.5347183217743</td><td>99.5347183217743</td><td>50.544130939473</td><td>50.544130939473</td><td>107.111599771856</td><td>107.111599771856</td><td>8.4489932282297</td><td>8.4489932282297</td></tr>
<tr><td>6</td><td>57.1664069388524</td><td>57.1664069388524</td><td>26.5934439097491</td><td>26.5934439097491</td><td>133.531134763352</td><td>133.531134763352</td><td>7.21474853636852</td><td>7.21474853636852</td></tr>
<tr><td colspan="9">(rows 7-201 in <code>compare.csv</code>)</td></tr>
<tr><td>202</td><td>74.8169145504394</td><td>74.8169145504394</td><td>38.7218662677842</td><td>38.7218662677842</td><td>129.425863661364</td><td>129.425863661364</td><td>7.28550524516866</td><td>7.28550524516866</td></tr>
<tr><td>203</td><td>69.6103890652453</td><td>69.6103890652453</td><td>0</td><td>0</td><td>130.020788730762</td><td>130.020788730763</td><td>7.06582132970147</td><td>7.06582132970147</td></tr>
<tr><td>204</td><td>22.6231573076003</td><td>22.6231573076003</td><td>59.7893634086297</td><td>59.7893634086297</td><td>125.130408953825</td><td>125.130408953825</td><td>6.32267706465017</td><td>6.32267706465017</td></tr>
</table>

## Blocks by seed

Two seeds of NumPy's legacy `RandomState` produce the reproduced columns; table built from
`replay.py`'s column-to-seed map and its counts.

| seed | generator | blocks | cells reproduced | draws used | where |
|---|---|---|---|---|---|
| 540 | NumPy legacy `RandomState`: `choice`, `random_sample`, `randint`, `normal` | 13 (one call per column) | 2,639 | the first 13 calls after seeding, in column order | columns A-M (`Child_Grade` to `School_Location`), rows 2-204 |
| 500 | NumPy legacy `RandomState`: `normal` | 6 blocks of 203 (+1 derived column) | 1,396 | normal draws 0-405, 2030-2435, 3248-3653 | `Parent.MVPA.weekday`, `.weekend`, `.Total`, `Child.LPA.Total`, `.weekday`, `Sleep`, `Sleep (Including Nap)`, rows 2-204 |
| **total** | | | **4,035** | | 20 of the sheet's 59 columns |

The seed-500 stream is laid out in blocks of 203 draws, one block per column. Blocks 2-9 (draws
406-2029) and 12-15 (draws 2436-3247) are not used by any reproduced column; 17 of the 19
accelerometer columns that are not reproduced correlate with these blocks (observation in "Not
explained").

## Supporting observations (`python checks.py`)

1. **Table 1 is computed from this file.** Child age 9.44 (1.00), parent age 35.19 (5.86), sleep
   7.25 (0.84), sleep including nap 7.75 (0.87), work hours 486.6 (61.9) and commute time 58.8
   (30.3) all equal Table 1, as do all category counts (for example boys 106, girls 97; grades
   77, 70, 56; occupation field 53, 24, 26, 61, 39). Table 1 labels work hours "minutes/week".
2. **Row order.** The 203 rows are in descending order of Total Support Behavior Score (25
   distinct values). The generated seed-500 values are in this same row order.
3. **Support score.** Total Support Behavior Score equals (2 x Instrumental + 3 x Emotional + Role
   Model + On_site Participation) / 7 in all 203 rows.
4. **Parent MVPA total.** `Parent.MVPA.Total` equals the plain mean of weekday and weekend in all
   203 rows, not the 5:2 day-weighted mean (0 rows).
5. **TPA is not LPA + MVPA.** Table 2 defines TPA as "total physical activity (LPA + MVPA)". In
   the file, TPA equals LPA + MVPA (to 0.01 min) in 0 of 203 rows for each of the six TPA columns;
   for example `Child.TPA.Total` - (`Child.LPA.Total` + `Child.MVPA.Total`) ranges from -87.4 to
   54.4 minutes.
6. **Totals outside their parts.** A total that is an average of weekday and weekend values lies
   between the two. That holds in all 203 rows for parent MVPA, but `Child.LPA.Total` lies between
   `Child.LPA.weekday` and `Child.LPA.weekend` in 1 of 203 rows, `Child.TPA.Total` in 2 and
   `Parent.sedentary.Total` in 7.
7. **Zeros.** Accelerometer columns hold exact zeros: 11 in `Child.MVPA.weekend`, 3 in
   `Child.MVPA.weekday`, 2 in `Parent.MVPA.weekend` and `Child.LPA.weekend`, and 1 each in
   `Parent.LPA.weekend`, `Parent.sedentary.weekday`, `Child.MVPA.Total` and
   `Child.sedentary.weekend`. The Methods define "A valid day" as "at least 8 h of wear time".
8. **Duplicate columns.** `Device Availability` = `Number of Devices` + 1 in all rows; the three
   `ContactTime.weekday*` columns are identical, as are the three `ContactTime.weekend*` columns;
   `Season` is 1 in all rows.
9. **Table 2** — all 288 correlations recomputed from the file equal the printed values.
10. **Regression.** The six-predictor model recomputed from the file gives total support B = 9.19,
    parent weekend MVPA B = 0.33, parent weekend sedentary B = -0.05, media environment B = -7.45,
    child gender B = -8.84, R² = 0.125, F(6, 196) = 4.675; the Results report the same B values,
    "12.5% of the variance" and F(6, 196) = 4.68.
11. **Table 5** — 14 of 15 rows (n, mean, SD, SE of child MVPA by group) equal the file; the
    Father_Son SE is 4.1751 in the file and 4.17 in the table.

So the paper's descriptive and inferential results for the reproduced columns (sleep, work hours,
commute time, grade, gender, occupation field, parent weekend MVPA) are computed from generated
values.

## No figure comparison

The article's only figure (Figure 1) is a forest plot of the regression coefficients, not of the
file's values, so there is no overlay; the coefficients are rechecked in observation 10.

## Not explained

- **39 other columns.** `Season` (constant 1), the support and home-environment scores (O-AA),
  the parent LPA, TPA and sedentary columns, the child MVPA, TPA and sedentary columns,
  `Child.LPA.weekend` and the contact-time columns are not reproduced. `rngdetect screen` (CPU, main index: 1,105 seeds, 34,246 streams; ordered, sorted and trend passes) on 32 of them, in the 11 CSV
  files under `screen/`, found no match (0 hits; output in `screen/out/`). The other seven are
  `Season`, `Total Support Behavior Score`, `Device Availability` (= `Number of Devices` + 1) and
  the four `ContactTime.*.Coding*` copies of the contact-time columns.
- **Partial links to the seed-500 stream** (`python partial_matches.py`). 17 of the 19
  accelerometer columns that are not reproduced correlate with one or two of the skipped seed-500
  blocks. The other two, `Child.TPA.Total` and `Child.TPA.weekday`, correlate most with block 10
  (`Child.LPA.Total`, r = 0.864 and 0.713) and at most 0.175 and 0.281 with any skipped block.
  Examples of the 17: `Parent.LPA.weekday` with block 2 (r = 0.947), `Parent.LPA.weekend` with
  block 3 (r = 0.949), `Child.MVPA.weekend` with block 9 (r = 0.877) and `Child.sedentary.weekend`
  with block 15 (r = 0.825). The largest |r| of the same columns with blocks 20-39 is 0.228. No
  linear fit on those blocks and the support score reproduces any row, so a further step
  (unknown) changed these columns after drawing.
- **Last digit.** 25 decimal cells (9 in `Parent.MVPA.Total`, 3, 5, 2, 4 and 2 in the other seed-500
  columns) differ from the generated value by one unit in the 15th significant digit. In every
  case the generated value lies close to halfway between two 15-digit numbers (within 0.12 of a
  unit of the tie), where a slightly different order of arithmetic or decimal conversion can flip
  the last digit. They are not counted as reproduced.
- **Total Support Behavior Score** enters the parent MVPA recipe, but its own values are not
  reproduced.

## Open checks

- The Data Availability statement also names deposits on OSF and Zenodo
  (doi:10.5281/zenodo.24141083); they were not downloaded or compared with Supplemental
  Information 1.
- No earlier version (preprint or thesis) of this work was found or checked.
- The probabilities and cut points shown are the roundest consistent with the draws; the authors'
  exact constants, and the code that sorted rows by support score, are unknown.

## Technical notes

- `numpy.random.RandomState(seed).choice(options, n, p=p)` draws `n` uniform doubles and maps each
  through the cumulative probabilities; `normal` uses the legacy polar method, and the cached
  second normal carries over between calls, so successive `normal(…, 203)` calls form one
  continuous stream of normal draws.
- The screen indexed `Parent_Work_Hours_Minutes` at normal position 882 of the stream with one
  uniform draw first (`numpy_legacy:normal:odd`), `Parent_Occupation_Field` at uniform position
  964 and `Commute_Time_Minutes` at normal position 1256. These are the same draws as the single
  program above, counted in the screen's own units after the earlier `choice` and `randint` calls.
- The screen matched `Parent.MVPA.weekday` and `.weekend` as 21 short blocks with intercepts that
  change in steps of 1/28; the steps are 0.25 and 0.5 times the support score, which changes in
  steps of 1/7 down the sorted rows.
- The xlsx file stores decimals with 15 significant digits; `replay.py` compares at that precision.
- In "Generator details" below, block F2B2 (`Parent_Occupation_Field`) is the screen's straight-line
  fit to uniform draws, which reproduces 160 of its 181 cells. The column is a `choice` with
  probabilities, which maps uniform draws to codes by cut points, not by a straight line; with
  that call (`replay.py`) all 203 cells reproduce. The kit's other blocks are the per-block form
  of the same seed-500 and seed-540 draws.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(120, 25, 2233)` | — | 2030–2232 | 203 of 203 |
| F1B2 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(7.2, 0.8, 3451)` | — | 3248–3450 | 202 of 202 |
| F1B3 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(60.607142857, 20, 136)` | — | 116–135 | 20 of 20 |
| F1B4 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(46.214285714, 20, 339)` | — | 319–338 | 20 of 20 |
| F1B5 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(60.85714286, 20, 53)` | — | 36–52 | 17 of 17 |
| F1B6 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(60.714285714, 20, 90)` | — | 73–89 | 17 of 17 |
| F1B7 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(60.642857143, 20, 116)` | — | 99–115 | 17 of 17 |
| F1B8 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(46.714285714, 20, 256)` | — | 239–255 | 17 of 17 |
| F1B9 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(46.42857143, 20, 293)` | — | 276–292 | 17 of 17 |
| F1B10 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(46.285714286, 20, 319)` | — | 302–318 | 17 of 17 |
| F1B11 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(60.57142857, 20, 152)` | — | 136–151 | 16 of 16 |
| F1B12 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(46.142857143, 20, 355)` | — | 339–354 | 16 of 16 |
| F1B13 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(60.92857143, 20, 31)` | — | 19–30 | 12 of 12 |
| F1B14 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(60.464285714, 20, 183)` | — | 171–182 | 12 of 12 |
| F1B15 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(46.85714286, 20, 234)` | — | 222–233 | 12 of 12 |
| F1B16 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(45.928571429, 20, 386)` | — | 374–385 | 12 of 12 |
| F1B17 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(60.535714286, 20, 162)` | — | 152–161 | 10 of 10 |
| F1B18 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(46.07142857, 20, 365)` | — | 355–364 | 10 of 10 |
| F1B19 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(60.5, 20, 171)` | — | 162–170 | 9 of 9 |
| F1B20 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(46.5, 20, 276)` | — | 267–275 | 9 of 9 |
| F1B21 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(500)`, then `np.random.normal(46.357142857, 20, 302)` | — | 293–301 | 9 of 9 |
| F2B1 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(540)`, then `np.random.random_sample()`, then `np.random.normal(480, 60, 1085)` | — | 882–1084 | 203 of 203 |
| F2B2 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(540)`, then `0.7364892581259702 + 4.904660852512269 * np.random.random_sample(1166)` | `rng(540)`, then `0.7364892581259702 + 4.904660852512269 * rand(1166, 1)` | 964–1165 | 160 of 181 |
| F2B3 | peerj-14-22060-s001.xlsx [Sheet1] | `np.random.seed(540)`, then `np.random.normal(60, 30, 1458)` | — | 1256–1457 | 170 of 170 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this file |
| `supplemental_information_1_raw_data.csv` | Supplemental Information 1, `Sheet1`, transcribed (203 rows, 59 columns, sheet row first) |
| `table2_published.csv`, `table5_published.csv` | Tables 2 and 5 transcribed from the article |
| `replay.py` | regenerates the 20 columns with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated and diff for every cell of the 20 columns |
| `generate.py` | the program in "Finding"; writes `generated.csv` (not committed) |
| `checks.py` | generator-free checks: Tables 1, 2, 5, regression, column relations |
| `partial_matches.py` | correlations of the non-reproduced accelerometer columns with the seed-500 blocks |
| `screen/` | the CSVs screened with `rngdetect screen` and its output (`screen/out/`) |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python partial_matches.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "The authors received no funding for this work."
