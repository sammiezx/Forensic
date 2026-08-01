# FSMS SI-1 &middot; Unit-IV: Laboratory Management System & Forensic Statistics

**Teaching Hours:** 15

> **Exam note:** the statistics half is **numerical** — you cannot revise it by reading. Work
> every solved example below with a pen, then redo it without looking. Bayes' theorem and the
> chi-square test are the two most commonly set numerical questions; mean/median/mode and
> standard deviation appear as easy marks you must not drop.

---

## Syllabus Coverage Checklist

- [ ] Laboratory Information Management System (LIMS)
- [ ] Chain of custody of samples covered by LAN system
- [ ] Security system, validation and safety equipment
- [ ] Types of data
- [ ] Basic concept of frequency distribution
- [ ] Measures of central value: mean, median, mode
- [ ] Measures of dispersion: range, mean deviation, standard deviation
- [ ] Probability: theory and classical definition
- [ ] Bayes theorem of probability
- [ ] Conditional probability and coincidence probability
- [ ] Chi-square test

---

# Part A — Laboratory Management

## 1. Laboratory Information Management System (LIMS)

**Definition.** A LIMS is a software system that manages samples, associated data, workflow and
reporting in a laboratory — the electronic backbone that replaces paper registers.

**Core functions**

| Function | What it does |
|---|---|
| **Sample login / accessioning** | Registers each exhibit on receipt with a unique barcode/laboratory number, the forwarding authority, FIR details and seal condition |
| **Workflow allocation** | Assigns exhibits to divisions and analysts; tracks turnaround time and pendency |
| **Chain of custody tracking** | Logs every transfer, with user, date, time and purpose — automatically and untamperably |
| **Instrument integration** | Captures raw data directly from GC-MS, HPLC, sequencers, etc., avoiding transcription error |
| **QC/QA management** | Stores calibration records, control charts, proficiency test results, method validation files |
| **Report generation** | Produces standardised reports with controlled templates and authorised digital signatures |
| **Audit trail** | Records every creation, modification and deletion with user identity and timestamp — a legal requirement |
| **Inventory and equipment** | Reagent stock, expiry dates, service and calibration schedules |
| **Statistics and MIS** | Case load, disposal rate, backlog, discipline-wise output for administrative reporting |

**Benefits:** eliminates transcription errors; enforces the workflow; makes pendency visible;
guarantees traceability; supports ISO/IEC 17025 accreditation; enables secure remote access to
case status by the investigating officer.

**Requirements for forensic use:** role-based access control, an immutable audit trail,
electronic signatures compliant with the **Information Technology Act, 2000**, data backup and
disaster recovery, and validation of the software itself before deployment.

## 2. Chain of Custody and the LAN System

**Chain of custody** is the **chronological documentation of the seizure, custody, control,
transfer, analysis and disposition** of an exhibit. Its purpose is to prove to the court that the
item examined is the same item seized and that it was not altered or substituted.

**Documented at every transfer:** exhibit description and unique number; the person releasing
and the person receiving (name, designation, signature); date and time; purpose of transfer;
condition of seals; and storage location.

**Physical safeguards:** tamper-evident packaging; sealing with the seizing officer's seal, with
a **specimen seal impression** sent separately; a *Form 26* / forwarding letter listing exhibits;
storage in a secure exhibit room with restricted access; separate storage for biological
(refrigerated/frozen), chemical and firearms exhibits.

**The LAN-based system.** Networking the exhibit room, each division and the reporting office
over a local area network — with barcode/RFID scanning at every hand-over — means custody entries
are made once, at the point of transfer, and cannot be back-dated. Benefits:

- Real-time location of any exhibit; no "missing exhibit" disputes.
- Automatic alerts when an exhibit is held beyond a permitted period or stored at the wrong
  temperature.
- Complete custody history printable as a court exhibit.
- Integration with **CCTNS** so the investigating officer can see case status without visiting.

**Breaks in the chain of custody** are the most common and most effective defence attack: an
unexplained gap, a broken seal, a missing signature, or an exhibit whose description in the
seizure memo does not match the laboratory register can destroy an otherwise sound scientific
result.

## 3. Security, Validation and Safety

### 3.1 Laboratory security

Perimeter and access control (ID cards, biometrics, visitor registers); CCTV of the exhibit room,
corridors and analytical areas; restricted-entry zones for DNA, narcotics and firearms; secure
storage of narcotics, explosives and firearms in strongrooms with double locks and a register;
network/cyber security (firewalls, encrypted backups, controlled USB use); and disposal
procedures for exhibits and hazardous waste.

### 3.2 Validation

**Validation** is documented evidence that a method is **fit for its intended purpose**.
Parameters to be established:

| Parameter | Meaning |
|---|---|
| **Accuracy** | Closeness to the true value |
| **Precision** | Closeness of repeated measurements to each other (repeatability, reproducibility) |
| **Specificity/selectivity** | Ability to measure the analyte in the presence of interferences |
| **Limit of detection (LOD)** | Lowest amount detectable (commonly S/N ≥ 3) |
| **Limit of quantitation (LOQ)** | Lowest amount quantifiable with acceptable precision (S/N ≥ 10) |
| **Linearity and range** | Proportionality of response over the working range |
| **Robustness/ruggedness** | Tolerance of small deliberate changes in conditions |
| **Uncertainty of measurement** | The quantified doubt about the result — must be reported for quantitative work |

**Related concepts:** *verification* (confirming a validated method works in your laboratory),
*calibration* (against traceable standards), **internal quality control** (positive, negative and
reagent blank controls with every batch), **proficiency testing** (external, blind), and
**method SOPs** under document control.

### 3.3 Safety equipment and practice

- **Engineering controls:** fume hoods, biosafety cabinets (Class II for biological work), laminar
  flow, eyewash stations, emergency showers, fire extinguishers (correct class), fire blankets,
  spill kits, first-aid kits, gas detectors, and proper ventilation.
- **PPE:** laboratory coat/gown, nitrile gloves, safety goggles/face shield, mask/N95, shoe covers,
  and disposable suits for scene work.
- **Biosafety levels** BSL-1 to BSL-4; forensic biology is normally **BSL-2**, treating every
  biological exhibit as potentially infectious (**universal precautions** — HIV, HBV, HCV,
  tuberculosis).
- **Chemical safety:** MSDS/SDS for every chemical; segregated storage of acids, bases, flammables
  and oxidisers; labelled containers; no mouth pipetting.
- **Waste management:** colour-coded biomedical waste bags, sharps containers, autoclaving of
  infectious waste, and licensed disposal of chemical waste.
- **Records:** accident/incident register, training records, immunisation (Hepatitis B) records,
  and periodic safety audits.

---

# Part B — Forensic Statistics

## 4. Types of Data

| Classification | Types |
|---|---|
| **By nature** | **Qualitative (categorical)** — blood group, hair colour, fibre type. **Quantitative (numerical)** — height, refractive index, drug concentration |
| **Quantitative subtypes** | **Discrete** (countable: number of ridge minutiae, number of cartridge cases) and **Continuous** (measurable on a scale: weight, RI, time since death) |
| **By measurement scale** | **Nominal** (categories with no order — blood group), **Ordinal** (ordered but unequal intervals — burn degree, injury severity), **Interval** (equal intervals, no true zero — temperature in °C), **Ratio** (true zero — mass, length, concentration) |
| **By source** | **Primary** (collected first-hand) and **Secondary** (from records, published data, databases) |

Knowing the scale matters because it determines the permissible statistic: a mean is meaningless
for nominal data (the "average blood group" is nonsense) — use the mode instead.

## 5. Frequency Distribution

A **frequency distribution** is a tabulation of values with the number of times each occurs.

**Terms:** *class interval*, *class limits* (lower/upper), *class boundaries*, *class mark/mid-point*
(= (lower + upper)/2), *class width*, *frequency (f)*, *cumulative frequency*, *relative
frequency* (f/N), *percentage frequency*.

**Construction:** find the range, decide the number of classes (commonly 5–15; **Sturges' rule**:
k ≈ 1 + 3.322 log₁₀N), compute the class width = range/k, and tally.

**Graphical representation:** histogram, frequency polygon, **ogive** (cumulative frequency
curve), bar diagram (for categorical data), pie chart.

**Shapes:** symmetric (normal/bell-shaped), positively skewed (tail to the right; mean > median >
mode), negatively skewed (tail to the left; mean < median < mode), bimodal.

> **Forensic use:** frequency distributions of population data — allele frequencies, refractive
> index of window glass, fibre colour frequencies — are what convert a "match" into a
> statement of evidential weight.

## 6. Measures of Central Tendency

### 6.1 Arithmetic mean

```
     Σxᵢ                          Σ fᵢxᵢ
x̄ = ─────        (grouped)   x̄ = ───────
      n                            Σ fᵢ
```

*Merits:* uses every observation; algebraically tractable; basis of further statistics.
*Demerits:* **strongly affected by extreme values**; cannot be computed for open-ended classes;
meaningless for nominal data.

### 6.2 Median

The middle value when data are arranged in order.

- If **n is odd**: the ((n+1)/2)ᵗʰ observation.
- If **n is even**: the mean of the (n/2)ᵗʰ and (n/2 + 1)ᵗʰ observations.
- Grouped data: `Median = L + [(N/2 − C) / f] × h`, where L = lower boundary
  of the median class, C = cumulative frequency before it, f = its frequency, h = class width.

*Merit:* **not affected by extreme values** — the right choice for skewed forensic data such as
drug concentrations or post-mortem intervals.

### 6.3 Mode

The most frequently occurring value. Grouped:
`Mode = L + [(f₁ − f₀) / (2f₁ − f₀ − f₂)] × h`.

*Merit:* the only measure usable for **nominal** data (the most common blood group, the commonest
fingerprint pattern — the loop, at ~60–65 %).

**Empirical relationship (moderately skewed data):** **Mode ≈ 3 Median − 2 Mean**.

> ### Solved example 1
> Refractive index measurements on seven glass fragments:
> 1.5185, 1.5182, 1.5187, 1.5185, 1.5190, 1.5185, 1.5183
>
> **Mean** = (1.5185+1.5182+1.5187+1.5185+1.5190+1.5185+1.5183)/7 = 10.6297/7 = **1.51853**
> **Median** — ordered: 1.5182, 1.5183, 1.5185, **1.5185**, 1.5185, 1.5187, 1.5190 → 4th value = **1.5185**
> **Mode** = **1.5185** (occurs three times)
>
> The three agree closely, indicating a symmetric distribution — consistent with all fragments
> originating from one source.

## 7. Measures of Dispersion

Dispersion tells you how *reliable* the average is. Two datasets can share a mean and be entirely
different.

### 7.1 Range

**Range = Largest − Smallest.** Simple; uses only two values; highly sensitive to outliers.
*Coefficient of range* = (L − S)/(L + S).

### 7.2 Mean deviation

```
      Σ |xᵢ − x̄|
MD = ────────────
          n
```

Uses absolute deviations (signs ignored, since Σ(x − x̄) = 0). May be taken about the mean,
median (where it is minimum) or mode.

### 7.3 Variance and standard deviation

```
       Σ (xᵢ − x̄)²                    ______________
σ²  = ─────────────        σ  =  √  Σ (xᵢ − x̄)² / n
            n
```

For a **sample**, divide by **(n − 1)** — Bessel's correction — giving the unbiased estimate `s`.

**Coefficient of variation** `CV = (σ / x̄) × 100 %` — a *relative* measure,
used to compare precision between methods or between analytes measured in different units. In
forensic analytical work a CV under ~5 % is generally acceptable for quantitation.

**The normal distribution:** ~**68.27 %** of values lie within **x̄ ± 1σ**, **95.45 %** within
**±2σ**, **99.73 %** within **±3σ**. This underlies control charts (warning limits at ±2σ, action
limits at ±3σ) and the reporting of measurement uncertainty.

> ### Solved example 2
> Five determinations of ethanol in blood (mg/100 ml): 82, 85, 88, 84, 86.
>
> Mean = 425/5 = **85**
> Deviations: −3, 0, +3, −1, +1 → squares: 9, 0, 9, 1, 1 → Σ = 20
> Sample SD: s = √(20/4) = √5 = **2.24 mg/100 ml**
> CV = (2.24/85) × 100 = **2.63 %** — acceptable precision.
> Reported: 85 ± 2.24 mg/100 ml (1 SD).

## 8. Probability

### 8.1 Classical (a priori) definition

```
         Number of favourable outcomes
P(A) = ──────────────────────────────────────
       Total number of equally likely outcomes
```

Requires that outcomes be **equally likely, mutually exclusive and exhaustive**.
**0 ≤ P(A) ≤ 1**; P(impossible) = 0; P(certain) = 1; **P(A′) = 1 − P(A)**.

**Empirical (relative frequency) definition:** P(A) = lim(n→∞) (number of times A occurs)/n —
this is what population databases (allele frequencies, glass RI frequencies) actually provide.
**Subjective probability** expresses a degree of belief.

### 8.2 The two rules

**Addition rule** — for *either* event:
- Mutually exclusive: **P(A ∪ B) = P(A) + P(B)**
- Not mutually exclusive: **P(A ∪ B) = P(A) + P(B) − P(A ∩ B)**

**Multiplication rule** — for *both* events:
- Independent: **P(A ∩ B) = P(A) × P(B)** — the **product rule**, the basis of DNA profile
  frequency calculation across independent loci.
- Dependent: **P(A ∩ B) = P(A) × P(B|A)**

### 8.3 Conditional probability

```
           P(A ∩ B)
P(A|B) = ────────────,      P(B) ≠ 0
             P(B)
```

Read as "the probability of A **given that** B has occurred". Forensically, almost every question
is conditional: *given* that the suspect is the source, what is the probability of seeing this
evidence?

### 8.4 Coincidence probability (random match probability)

The **coincidence probability** is the probability that a **randomly selected unrelated person**
from the relevant population would share the observed characteristic — i.e. that the match arose
by chance.

- For a DNA profile, the frequencies at independent loci multiply:
  RMP = f₁ × f₂ × … × fₙ, giving figures such as 1 in 10⁹.
- **Hardy–Weinberg** gives genotype frequency from allele frequencies: p² for a homozygote,
  2pq for a heterozygote.
- For a **blood group** match: if 32 % of the population is group A, the coincidence probability
  is 0.32 — weak evidence. This is why serology gives class-level information and DNA gives
  individualisation.
- Report as "the probability of observing this profile in a randomly selected unrelated
  individual is 1 in X", **never** as "the probability that the suspect is innocent is 1 in X" —
  that inversion is the **prosecutor's fallacy**.

> ### Solved example 3
> A blood stain is group **B** (population frequency 0.28) and PGM type **2-1** (frequency 0.36).
> Assuming independence:
> Coincidence probability = 0.28 × 0.36 = **0.1008 ≈ 10 %**, i.e. about **1 in 10** unrelated
> people would match — evidence of only modest weight.

### 8.5 Bayes' theorem

```
           P(E|H) · P(H)
P(H|E) = ─────────────────        where  P(E) = Σᵢ P(E|Hᵢ) · P(Hᵢ)
                P(E)
```

- **P(H)** = *prior* probability of the hypothesis, before the evidence.
- **P(E|H)** = the *likelihood* — what the forensic scientist actually measures.
- **P(H|E)** = *posterior* probability, after the evidence — what the court wants.

**Odds form (the form used in forensic reporting):**

```
  P(Hp | E)         P(E | Hp)         P(Hp)
 ───────────  =   ───────────   ×   ───────
  P(Hd | E)         P(E | Hd)         P(Hd)

 posterior odds  = likelihood ratio ×  prior odds
```

The scientist supplies **only the likelihood ratio**; the prior odds belong to the court. A
likelihood ratio of 1000 means the evidence is 1000 times more probable if the prosecution
proposition is true than if the defence proposition is true.

> ### Solved example 4 — Bayes' theorem
> A presumptive test for blood is positive in **99 %** of true blood stains (sensitivity) and
> gives a false positive in **5 %** of non-blood stains. In the material submitted, **20 %** of
> stains are actually blood. A stain tests positive — what is the probability it is blood?
>
> Let B = blood, + = positive.
> P(B) = 0.20, P(+|B) = 0.99, P(+|B′) = 0.05, P(B′) = 0.80
>
> P(+) = (0.99 × 0.20) + (0.05 × 0.80) = 0.198 + 0.040 = 0.238
>
> **P(B|+) = 0.198 / 0.238 = 0.832 ≈ 83 %**
>
> Despite a "99 % accurate" test, one positive in six is wrong — because the **prior** matters.
> This is exactly why presumptive tests must be confirmed.

## 9. Chi-square (χ²) Test

**Purpose.** A **non-parametric** test for **categorical** data, used to compare **observed**
frequencies with **expected** frequencies.

```
        (O − E)²
χ² = Σ ──────────
            E
```

**Two applications**

1. **Goodness of fit** — does the observed distribution fit a theoretical one (e.g. Mendelian
   3:1 ratio, Hardy–Weinberg equilibrium)? **df = k − 1** (k = number of categories).
2. **Test of independence** (contingency table) — are two attributes associated? For an r × c
   table, **df = (r − 1)(c − 1)**, and E for each cell = (row total × column total)/grand total.

**Procedure**

1. State H₀ (no difference / independence) and H₁.
2. Choose the significance level α (usually **0.05**).
3. Compute the expected frequencies and then χ².
4. Compare with the critical value from the χ² table at the given df and α.
5. **If χ²_calculated > χ²_table → reject H₀** (the difference is significant).

**Conditions:** data must be **frequencies, not percentages**; observations independent; sample
reasonably large; **expected frequency in each cell ideally ≥ 5** (use **Yates' correction** for
a 2 × 2 table with small frequencies, subtracting 0.5 from |O − E| before squaring).

**Common critical values (α = 0.05):** df 1 → **3.84**; df 2 → **5.99**; df 3 → **7.81**;
df 4 → **9.49**; df 5 → **11.07**.

> ### Solved example 5 — goodness of fit
> Fingerprint patterns observed in 200 individuals: loops 130, whorls 50, arches 20.
> Expected on the classical 60 : 30 : 10 ratio → 120, 60, 20.
>
> | Pattern | O | E | (O−E) | (O−E)²/E |
> |---|---|---|---|---|
> | Loops | 130 | 120 | +10 | 100/120 = 0.833 |
> | Whorls | 50 | 60 | −10 | 100/60 = 1.667 |
> | Arches | 20 | 20 | 0 | 0 |
> | | | | | **χ² = 2.50** |
>
> df = 3 − 1 = 2; χ²₀.₀₅,₂ = 5.99. Since **2.50 < 5.99**, we **do not reject H₀** — the observed
> distribution is consistent with the expected 60:30:10 ratio.

> ### Solved example 6 — test of independence
> Is a positive result on a presumptive drug test associated with the sample being seized at
> night?
>
> | | Positive | Negative | Total |
> |---|---|---|---|
> | Night | 40 | 20 | 60 |
> | Day | 30 | 30 | 60 |
> | **Total** | **70** | **50** | **120** |
>
> E(Night, Positive) = (60 × 70)/120 = 35; E(Night, Negative) = 25;
> E(Day, Positive) = 35; E(Day, Negative) = 25.
>
> χ² = (40−35)²/35 + (20−25)²/25 + (30−35)²/35 + (30−25)²/25
>   = 0.714 + 1.000 + 0.714 + 1.000 = **3.43**
>
> df = (2−1)(2−1) = 1; critical value = 3.84. **3.43 < 3.84** → not significant at 5 %;
> no evidence of association.

---

## Quick Revision Summary

- **LIMS** = sample login → workflow → chain of custody → instrument data → QC → report, all with
  an immutable **audit trail**.
- **Chain of custody** proves identity and integrity of the exhibit; a break is the defence's best
  weapon.
- **Validation** parameters: accuracy, precision, specificity, LOD, LOQ, linearity, robustness,
  uncertainty.
- **Data:** nominal → mode only; ordinal → median; interval/ratio → mean.
- **Mean** is pulled by outliers; **median** is not; **mode** is the only average for categories.
  **Mode ≈ 3 Median − 2 Mean.**
- **σ** — 68.27 % / 95.45 % / 99.73 % within ±1σ / ±2σ / ±3σ. Sample SD divides by (n − 1).
- **Product rule** multiplies independent frequencies → DNA random match probability.
- **Bayes:** posterior odds = **likelihood ratio** × prior odds. The scientist gives the LR only.
- **Prosecutor's fallacy:** P(evidence | innocent) ≠ P(innocent | evidence).
- **χ² = Σ(O−E)²/E**; df = k−1 (fit) or (r−1)(c−1) (independence); **calculated > table → reject H₀**;
  critical value at df 1, α 0.05 = **3.84**.

## Key Terms

| Term | Meaning |
|---|---|
| LIMS | Laboratory Information Management System |
| Audit trail | Immutable record of every action taken on data |
| Validation | Documented proof that a method is fit for purpose |
| LOD / LOQ | Limit of detection / limit of quantitation |
| Uncertainty of measurement | The quantified doubt attached to a measured result |
| Coefficient of variation | SD as a percentage of the mean — relative precision |
| Coincidence probability | Chance that a random unrelated person would match |
| Likelihood ratio | P(E \| prosecution) ÷ P(E \| defence) |
| Prior / posterior odds | Odds on a hypothesis before / after the evidence |
| Null hypothesis (H₀) | The hypothesis of no difference or no association |
| Degrees of freedom | Number of values free to vary in a calculation |
| Yates' correction | Continuity correction for a 2 × 2 chi-square table |
