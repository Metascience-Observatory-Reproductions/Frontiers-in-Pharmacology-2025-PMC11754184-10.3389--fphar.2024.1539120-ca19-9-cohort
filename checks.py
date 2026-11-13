"""Consistency checks on Supplementary Table S1 that need no random-number generator.

Run: python checks.py
"""
import csv
import math
import statistics as st

with open("supplementary_table_s1.csv", newline="") as f:
    rows = list(csv.DictReader(f))
pat, ctl = rows[:30], rows[30:]
CA = "CA19-9 (U/ml)*"

print("1. Group sizes (paper, 2.2: 30 patients and 25 healthy controls)")
print(f"   rows {len(rows)}; rows with a grade {sum(1 for r in rows if r['Grade'])}; "
      f"patients pt1-pt30 = {len(pat)}, controls pt31-pt55 = {len(ctl)}")
print(f"   rows with a published grade are exactly pt1-pt30: "
      f"{all(bool(r['Grade']) == (i < 30) for i, r in enumerate(rows))}")

print("2. Age against the stated inclusion criterion (paper, 2.2: patients 'age between 18-75 years')")
pa = [int(r["Age"]) for r in pat]
ca = [int(r["Age"]) for r in ctl]
over = [(r["ID"], r["Age"]) for r in pat if int(r["Age"]) > 75]
print(f"   patient ages {min(pa)}-{max(pa)}; patients older than 75: {len(over)} of 30 {over}")
print(f"   control ages {min(ca)}-{max(ca)}; all 55 ages within 40-84: "
      f"{all(40 <= int(r['Age']) <= 84 for r in rows)}")

print("3. 'Age- and gender-matched' controls (paper, 2.2)")
print(f"   mean age patients {st.mean(pa):.2f} (SD {st.stdev(pa):.2f}), controls {st.mean(ca):.2f} (SD {st.stdev(ca):.2f})")
for name, grp in (("patients", pat), ("controls", ctl)):
    m = sum(r["Sex"] == "M" for r in grp)
    print(f"   {name}: {m} M, {len(grp) - m} F")
print(f"   all 55 ages: counts per decade 40s/50s/60s/70s/80s = "
      f"{[sum(1 for r in rows if int(r['Age']) // 10 == d) for d in (4, 5, 6, 7, 8)]}")

print("4. Printed precision of CA19-9")
def dec(s):
    return len(s.split(".")[1]) if "." in s else 0
pv = [r[CA] for r in pat]
cv = [r[CA] for r in ctl]
print(f"   patients: {sum(dec(s) == 0 for s in pv)} of 30 whole numbers; decimals printed: "
      f"{sorted(set(dec(s) for s in pv))}")
print(f"   controls: {sum(dec(s) == 0 for s in cv)} of 25 whole numbers; decimals printed: "
      f"{sorted(set(dec(s) for s in cv))}")
print(f"   patient values printed with 1 decimal (a trailing zero dropped from 2): "
      f"{[s for s in pv if dec(s) == 1]}")

print("5. CA19-9 spread")
p = [float(s) for s in pv]
c = [float(s) for s in cv]
print(f"   patients: min {min(p)}, max {max(p)}, mean {st.mean(p):.1f}, median {st.median(p):.1f}")
print(f"   controls: min {min(c)}, max {max(c)}, mean {st.mean(c):.1f}, median {st.median(c):.1f}")
print(f"   ranges overlap: {min(p) <= max(c)}")
edges = [10 + 2090 * k / 5 for k in range(6)]
print("   patients in 5 equal-width bins between 10 and 2100: "
      f"{[sum(1 for v in p if edges[k] <= v < edges[k + 1]) for k in range(5)]} (bin width 418)")
print(f"   patients in the bottom tenth of the range (<219): {sum(v < 219 for v in p)}; "
      f"smallest patient value is {min(p)}")

print("6. Grades of the 30 patients")
for g in ("low", "low-moderate", "moderate", "high-moderate"):
    print(f"   {g}: {sum(r['Grade'] == g for r in pat)}")

print("7. Chance of an exact match at one known stream position (naive, no search correction)")
print(f"   Age, 55 values on 45 possible ages: 10^{-55 * math.log10(45):.1f}")
print(f"   Sex, 55 values on 2 possible: 10^{-55 * math.log10(2):.1f}")
print(f"   Grade, 30 values on 4 possible: 10^{-30 * math.log10(4):.1f}")
print(f"   CA19-9, 30 values each within +-0.005 of the 10-2100 range (width 2090): "
      f"10^{30 * math.log10(0.01 / 2090):.1f}")

print("8. Paper's own statistics")
print("   The article text reports no age, sex or CA19-9 summary and no test on these columns,")
print("   so there is nothing in the text to recompute from them (searched the article XML for age, sex, grade and CA19-9;")
print("   CA19-9 appears only in the Discussion, as a comparison biomarker).")
