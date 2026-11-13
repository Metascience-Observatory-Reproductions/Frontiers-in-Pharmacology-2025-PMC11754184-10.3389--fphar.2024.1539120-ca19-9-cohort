"""Regenerate Supplementary Table S1 (Age, Sex, Grade, CA19-9) with NumPy only.

One program, one seed: np.random.RandomState(42), drawn in this order

    age_all = randint(40, 85, 108)            # rows pt1..pt55 are age_all[53:108]
    sex     = choice(['M', 'F'], 55)          # consumes 55 words (one per draw)
    (302 words consumed by draws that are not in the table)
    grade   = choice([...4 grades...], 55)    # rows pt1..pt30 are used; pt31..pt55 are blank
    ca199   = uniform(10, 2100, 30)           # pt1..pt30, printed to 2 decimals

Writes compare.csv (published, generated, diff) and exits non-zero if any claimed cell
does not equal the published value. Run: python replay.py
"""
import csv
import sys

import numpy as np

TABLE = "supplementary_table_s1.csv"
GRADES = ["low", "low-moderate", "moderate", "high-moderate"]

with open(TABLE, newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 55

rs = np.random.RandomState(42)

rs53 = np.random.RandomState(42)
rs53.randint(40, 85, 53)
words_before_ages = rs53.get_state()[2]   # 32-bit words used by the first 53 age draws
age_all = rs.randint(40, 85, 108)
age = age_all[53:]
assert rs.get_state()[2] == 159          # 108 age draws used 159 32-bit words

sex = rs.choice(["M", "F"], 55)
assert rs.get_state()[2] == 214

rs.randint(0, 2**16, 302)                # 302 words, not identified (see README, Not explained)
assert rs.get_state()[2] == 516

grade = rs.choice(GRADES, 55)
assert rs.get_state()[2] == 571          # the CA19-9 block starts at word 571

ca199 = rs.uniform(10, 2100, 30)


def diff_text(d):
    return "0" if d == 0 else f"{d:.2e}"


ok = {"Age": 0, "Sex": 0, "Grade": 0, "CA19-9 (U/ml)*": 0}
bad = []
header = ["ID"]
for col in ok:
    header += [f"{col}_published", f"{col}_generated", f"{col}_diff"]

out = []
for i, r in enumerate(rows):
    line = [r["ID"]]
    # Age: integer
    p, g = int(r["Age"]), int(age[i])
    line += [p, g, diff_text(p - g)]
    if p == g:
        ok["Age"] += 1
    else:
        bad.append((r["ID"], "Age", p, g))
    # Sex: text
    p, g = r["Sex"], str(sex[i])
    line += [p, g, ""]
    if p == g:
        ok["Sex"] += 1
    else:
        bad.append((r["ID"], "Sex", p, g))
    # Grade: only the 30 patients have a published grade
    if r["Grade"]:
        p, g = r["Grade"], str(grade[i])
        line += [p, g, ""]
        if p == g:
            ok["Grade"] += 1
        else:
            bad.append((r["ID"], "Grade", p, g))
    else:
        line += ["", "", ""]
    # CA19-9: only the 30 patients are claimed
    if i < 30:
        p, g = float(r["CA19-9 (U/ml)*"]), float(ca199[i])
        line += [r["CA19-9 (U/ml)*"], repr(g), diff_text(p - g)]
        if abs(round(g, 2) - p) < 1e-9:
            ok["CA19-9 (U/ml)*"] += 1
        else:
            bad.append((r["ID"], "CA19-9", p, g))
    else:
        line += [r["CA19-9 (U/ml)*"], "", ""]
    out.append(line)

with open("compare.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(header)
    w.writerows(out)

claimed = {"Age": 55, "Sex": 55, "Grade": 30, "CA19-9 (U/ml)*": 30}
for col, n in claimed.items():
    print(f"{col}: {ok[col]} of {n} cells reproduced")
for b in bad:
    print("MISMATCH", b)
print(f"stream (32-bit words): the 53 age draws before pt1 use words 0-{words_before_ages - 1}; "
      f"pt1-pt55 ages use {words_before_ages}-158, sex 159-213, unidentified 214-515, "
      "grade 516-570, CA19-9 571-630")
tot_ok, tot = sum(ok.values()), sum(claimed.values())
print(f"{tot_ok} of {tot} claimed cells reproduced.")
sys.exit(0 if tot_ok == tot and not bad else 1)
