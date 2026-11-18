# Reproducing data in "Integrating traditional machine learning with qPCR validation to identify solid drug targets in pancreatic cancer: a 5-gene signature study" with a random number generator

**Summary**

- 170 cells of Supplementary Table S1 (the clinical characteristics of the 55 participants of the qPCR validation cohort) are reproduced exactly by one seeded NumPy program: Age (55 of 55), Sex (55 of 55), Grade (30 of 30) and CA19-9 (U/ml) of the 30 patients (30 of 30).
- The recipe is `np.random.seed(42)` followed by `randint(40, 85)`, `choice(['M','F'])`, `choice` over four grades and `uniform(10, 2100)`, drawn in that order from one stream.
- The paper presents these as the characteristics of "55 participants" recruited in 2023. It does not say the values were simulated.
- Five of the 30 patients are older than 75, although the Methods give "age between 18-75 years" as an inclusion criterion. The CA19-9 values of the 25 controls are not reproduced.

## Paper

Xiaoyan Wang, Pengcheng Yu, Wei Jia, Bingbing Wan, Zhougui Ling, Yangyang Tang. "Integrating traditional machine learning with qPCR validation to identify solid drug targets in pancreatic cancer: a 5-gene signature study". *Frontiers in Pharmacology* 15, article 1539120 (published 2025). DOI: [10.3389/fphar.2024.1539120](https://doi.org/10.3389/fphar.2024.1539120). Europe PMC: [PMC11754184](https://europepmc.org/article/PMC/PMC11754184).

## Dataset

The values are in the supplementary spreadsheet `Table1.xlsx`, sheet "Supplementary Table1", cells A3:E57 (transcribed in `supplementary_table_s1.csv`). Its caption is "Supplementary Table 1. Clinical characteristics of pancreatic cancer patients and healthy controls in the validation cohort". Columns: ID (pt1-pt55), Age, Sex, Grade (patients only) and "CA19-9 (U/ml)*".

What the paper says about these participants:

- Abstract: "To further validate its clinical relevance, we analyzed 55 peripheral blood samples from pancreatic cancer patients and healthy controls using qPCR."
- Section 2.2: "Between January 2023 and December 2023, we recruited 55 participants for this study. The study group comprised 30 patients with histologically confirmed pancreatic ductal adenocarcinoma and 25 healthy controls (Supplementary Table S1)."
- Section 2.2: "Inclusion criteria for pancreatic cancer patients included: age between 18–75 years" and "Healthy controls were age- and gender-matched individuals with no history of cancer or chronic diseases."
- Data availability statement: "The datasets presented in this study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found in the article/ Supplementary Material."

The paper does not say that any of these values were simulated, randomly assigned or illustrative.

## Finding

Seeding NumPy's legacy generator with 42 and drawing in the order below reproduces every claimed cell:

```python
import numpy as np
np.random.seed(42)
age_all = np.random.randint(40, 85, 108)           # pt1..pt55 are age_all[53:]
sex     = np.random.choice(['M', 'F'], 55)         # pt1..pt55
#  (302 further 32-bit words are consumed by draws that do not appear in the sheet)
grade   = np.random.choice(['low', 'low-moderate', 'moderate', 'high-moderate'], 55)  # pt1..pt30 are printed
ca199   = np.random.uniform(10, 2100, 30)          # pt1..pt30, printed to 2 decimals
```

- **Age**: integers 40-84. The 55 printed ages equal draws 53 to 107 (counting from 0) of `randint(40, 85)`, for patients and controls alike.
- **Sex**: the 55 printed values equal the next 55 draws of a two-way choice, with `M` and `F` assigned to the two outcomes in that order.
- **Grade**: the 30 patient grades equal the first 30 of 55 draws of a four-way choice. The grade list order above is the order that fits, and the 25 control rows are blank in the sheet.
- **CA19-9**: the 30 patient values equal `10 + 2090 * u` rounded to 2 decimals (4 values lose a trailing zero, e.g. 1132.5). All 30 lie in the range 10-2100; the smallest is 91.16 and the largest 2062.05.
- All four blocks fall on consecutive stream positions of one seed (see Technical notes), so one program drew them in this order.
- The paper does not say the values were simulated.

Run `python replay.py`. It writes `compare.csv` and prints:

```
Age: 55 of 55 cells reproduced
Sex: 55 of 55 cells reproduced
Grade: 30 of 30 cells reproduced
CA19-9 (U/ml)*: 30 of 30 cells reproduced
170 of 170 claimed cells reproduced.
```

## Published vs generated values

Built from `compare.csv` (CA19-9 generated values are shown rounded to 2 decimals as printed; the exact generated values and differences are in `compare.csv`).

<table>
<tr><th rowspan="2">ID</th><th colspan="2">Age</th><th colspan="2">Sex</th><th colspan="2">Grade</th><th colspan="2">CA19-9 (U/ml)*</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>pt1</td><td>74</td><td>74</td><td>F</td><td>F</td><td>high-moderate</td><td>high-moderate</td><td>695.84</td><td>695.84</td></tr>
<tr><td>pt2</td><td>53</td><td>53</td><td>M</td><td>M</td><td>low-moderate</td><td>low-moderate</td><td>334.04</td><td>334.04</td></tr>
<tr><td>pt3</td><td>56</td><td>56</td><td>M</td><td>M</td><td>high-moderate</td><td>high-moderate</td><td>2062.05</td><td>2062.05</td></tr>
<tr><td>pt4</td><td>75</td><td>75</td><td>F</td><td>F</td><td>low-moderate</td><td>low-moderate</td><td>1763.37</td><td>1763.37</td></tr>
<tr><td>pt5</td><td>79</td><td>79</td><td>F</td><td>F</td><td>high-moderate</td><td>high-moderate</td><td>1808.25</td><td>1808.25</td></tr>
<tr><td colspan="9">...</td></tr>
<tr><td>pt29</td><td>63</td><td>63</td><td>M</td><td>M</td><td>low</td><td>low</td><td>179.02</td><td>179.02</td></tr>
<tr><td>pt30</td><td>65</td><td>65</td><td>M</td><td>M</td><td>high-moderate</td><td>high-moderate</td><td>905.18</td><td>905.18</td></tr>
<tr><td colspan="9">controls (pt31-pt55): Age and Sex reproduced; Grade is blank; CA19-9 not reproduced</td></tr>
<tr><td>pt31</td><td>64</td><td>64</td><td>F</td><td>F</td><td></td><td></td><td>8</td><td></td></tr>
<tr><td>pt32</td><td>84</td><td>84</td><td>M</td><td>M</td><td></td><td></td><td>0.3</td><td></td></tr>
<tr><td>pt54</td><td>78</td><td>78</td><td>M</td><td>M</td><td></td><td></td><td>9</td><td></td></tr>
<tr><td>pt55</td><td>80</td><td>80</td><td>M</td><td>M</td><td></td><td></td><td>32</td><td></td></tr>
</table>

## Supporting observations

`python checks.py` prints these (numbers below are its output):

1. Group sizes match the text: 30 patients (the only rows with a grade) and 25 controls.
2. Inclusion criterion: the paper gives "age between 18–75 years" for patients. Five patients are older than 75: pt5 (79), pt9 (81), pt14 (83), pt24 (79) and pt27 (84). All 55 ages lie in 40-84, matching the `randint(40, 85)` bounds.
3. "Age- and gender-matched": mean age is 62.07 (SD 12.97) in patients and 63.36 (SD 15.14) in controls. Patients are 18 M and 12 F; controls 16 M and 9 F.
4. Printed precision of CA19-9: none of the 30 patient values is a whole number, and they carry 1 or 2 decimals. Of the 25 control values, 12 are whole numbers and the others have 1 decimal.
5. CA19-9 ranges: patients 91.16-2062.05 (mean 971.9, median 856.6); controls 0.1-32.0 (mean 7.8, median 4.0). The ranges do not overlap. Patient values in five equal-width bins between 10 and 2100: 8, 7, 5, 3, 7.
6. Patient grades: low 5, low-moderate 11, moderate 8, high-moderate 6.
7. Chance of an exact match at a known stream position (naive, no search correction): Age 10^-90.9, Sex 10^-16.6, Grade 10^-18.1.
8. The article text reports no age, sex or CA19-9 summary or test, so there is nothing in the text to recompute from these columns.

## Not explained

- **CA19-9 of the 25 controls (pt31-pt55)**: not reproduced. `rngdetect screen --deep` over every indexed generator and seed found no match for this column alone (`screen/ca199_controls.csv`, output in `screen/out/`). 12 of the 25 values are whole numbers, whereas none of the 30 patient values is; the origin of the control values is not established.
- **The first 53 draws of `randint(40, 85)`** (words 0-83) precede pt1's age. Nothing in the sheet or paper accounts for them.
- **302 words (stream words 214-515)** between the Sex and Grade blocks. They are consistent with other columns that are not in the sheet (the sheet has no qPCR values), but this is not tested.
- **The 25 grade draws for the controls** (words 546-570) are inferred from the position of the CA19-9 block (word 571); the controls' grades are blank in the sheet, so they cannot be compared.
- The mapping of grade names and of M/F to the draw outcomes is whichever order fits; the data cannot show the authors' own labelling.
- The Methods criterion "age between 18–75 years" for patients is not met by five patients (observation 2). Possible explanations include a typo in the criterion or a different age source.

## Open checks

- The qPCR values behind Figure 3 (the in-house validation AUC of 0.83) are not in the supplement, so they could not be screened.
- No earlier version (preprint, thesis) was searched for.
- Whether the sheet was ever intended as a placeholder is unknown; the authors have not been asked.

## Technical notes

- NumPy's legacy `RandomState` (MT19937, `np.random.seed`). `randint` and `choice` over a small range take one 32-bit word per accepted draw (masked rejection sampling for ranges that are not powers of two, so the 108 age draws use 159 words); a double from `uniform` takes two words.
- Word positions: 53 earlier age draws 0-83, ages of pt1-pt55 84-158, sex 159-213, an unidentified block 214-515, grade 516-570, CA19-9 571-630. `replay.py` asserts these offsets.
- `rngdetect` names the CA19-9 stream `numpy_legacy:uniform:w1`, seed 42, stream position 285: one word skipped, then 285 doubles, which is word 571.
- The detector's screen flagged only the CA19-9 column. The ages, sex and grade were found afterwards by searching `randint` streams of seed 42 for the printed sequences, and are verified by `replay.py`.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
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
| F1B1 | Table1.xlsx [Supplementary Table1], column 'CA19-9 (U/ml)*' | `np.random.seed(42)`, then `np.random.randint(0, 2**16)`, then `10 + 2090 * np.random.random_sample(315)` | — | 285–314 | 30 of 30 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `supplementary_table_s1.csv` | Supplementary Table S1 transcribed from `Table1.xlsx` |
| `replay.py` | NumPy replay; writes `compare.csv`; exits non-zero on any mismatch |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | published, generated and diff for every cell |
| `screen/` | inputs and saved output of `rngdetect screen` on the control CA19-9, all CA19-9 and Age columns |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) declare that financial support was received for the research, authorship, and/or publication of this article. This work was supported by the National Key Research and Development Program of China (Grant no. 2022YFC2407003), Interdisciplinary Program of Shanghai Jiao Tong University (YG2022QN015). Liuzhou Science and Technology Program (No.2024YB0103B002)."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
