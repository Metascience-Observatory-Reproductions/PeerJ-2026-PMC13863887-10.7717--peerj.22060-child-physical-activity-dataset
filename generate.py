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
