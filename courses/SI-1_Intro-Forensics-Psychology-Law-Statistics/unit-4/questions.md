# Practice Questions &middot; FSMS SI-1 Unit-IV: Laboratory Management System & Forensic Statistics

**These are numerical questions.** Do them with a calculator and paper, showing every step —
examiners award method marks. Round only at the end.

---

## Section A — Objective / MCQ (1 mark each)

1. The average usable for nominal data is the — (a) mean (b) median (c) **mode** (d) geometric mean
2. Sample standard deviation divides by — (a) n (b) **n − 1** (c) n + 1 (d) √n
3. Approximately what percentage of a normal distribution lies within ±2σ?
   (a) 68 % (b) **95 %** (c) 99 % (d) 50 %
4. The product rule may be applied only when events are — (a) mutually exclusive (b) **independent**
   (c) exhaustive (d) conditional
5. In Bayes' odds form, the forensic scientist supplies the — (a) prior odds (b) posterior odds
   (c) **likelihood ratio** (d) base rate
6. Degrees of freedom for a 3 × 4 contingency table are — (a) 12 (b) 7 (c) **6** (d) 11
7. The critical value of χ² at df = 1, α = 0.05 is — (a) 2.71 (b) **3.84** (c) 5.99 (d) 6.63
8. Yates' correction is applied to — (a) a 3 × 3 table (b) **a 2 × 2 table with small frequencies**
   (c) goodness of fit (d) all chi-square tests
9. LOQ is conventionally taken at a signal-to-noise ratio of — (a) 2 (b) 3 (c) **10** (d) 20
10. Forensic biology laboratories normally operate at — (a) BSL-1 (b) **BSL-2** (c) BSL-3 (d) BSL-4

---

## Section B — Short Answer (5 marks each)

1. What is a LIMS? Describe its core functions and benefits in a forensic laboratory.
2. Define chain of custody. What is recorded at each transfer, and why does a break in it matter?
3. Explain how a LAN-based exhibit tracking system improves chain-of-custody documentation.
4. What is method validation? List and define its parameters.
5. Describe the safety equipment and practices required in a forensic laboratory.
6. Distinguish the four scales of measurement, with a forensic example of each.
7. Calculate the mean, median, mode and standard deviation for the following refractive index
   values: 1.5182, 1.5185, 1.5185, 1.5187, 1.5191.
8. Distinguish between mean deviation and standard deviation. What is the coefficient of variation
   used for?
9. State and explain the addition and multiplication rules of probability, with a forensic
   application of each.
10. What is coincidence probability? Calculate it for a stain that is blood group B (frequency
    0.28) and PGM 2-1 (frequency 0.36), stating your assumption.
11. Explain the prosecutor's fallacy with an example.
12. A blowfly larva… *(see B12 in the answer key for a Bayes numerical)*

---

## Section C — Long Answer (10 marks each)

1. Describe a Laboratory Information Management System and the maintenance of chain of custody
   under a LAN-based system. Discuss laboratory security, validation and safety.
2. Explain the measures of central tendency and dispersion, with their merits, demerits and
   forensic applications. Illustrate with a worked example.
3. State Bayes' theorem. Explain the likelihood ratio framework for evaluating forensic evidence,
   and illustrate with a numerical example.
4. Explain the chi-square test, its conditions and its two applications, with a worked example of
   each.

---

## Answer Key and Worked Solutions

**Section A:** 1-(c), 2-(b), 3-(b), 4-(b), 5-(c), 6-(c), 7-(b), 8-(b), 9-(c), 10-(b)

### Section B

**B1.** Definition; the nine core functions (sample login/accessioning, workflow allocation, chain
of custody tracking, instrument integration, QC/QA management, report generation, audit trail,
inventory and equipment, MIS statistics); benefits — no transcription error, enforced workflow,
visible pendency, traceability, ISO/IEC 17025 support, remote case status for the IO. Requirements:
role-based access, immutable audit trail, IT Act-compliant e-signatures, backup, software validation.

**B2.** Definition; the items recorded at each transfer; physical safeguards (tamper-evident
packaging, sealing, specimen seal sent separately, secure exhibit room, segregated storage).
Why a break matters: it destroys proof that the item examined is the item seized, and is the most
effective defence attack — an unexplained gap, broken seal, missing signature or description
mismatch can defeat otherwise sound science.

**B3.** Barcode/RFID scanning at every hand-over over a LAN so custody entries are made once, at
the point of transfer, and cannot be back-dated; real-time exhibit location; alerts for overdue or
wrongly stored exhibits; printable custody history as a court exhibit; CCTNS integration.

**B4.** Definition; parameters — accuracy, precision (repeatability and reproducibility),
specificity/selectivity, LOD (S/N ≥ 3), LOQ (S/N ≥ 10), linearity and range, robustness/ruggedness,
measurement uncertainty. Add related concepts: verification, calibration against traceable
standards, internal QC with positive/negative/blank controls, proficiency testing, SOPs under
document control.

**B5.** Engineering controls (fume hoods, Class II biosafety cabinets, eyewash, emergency shower,
extinguishers, spill kits); PPE; **BSL-2 and universal precautions**; chemical safety (SDS,
segregated storage, no mouth pipetting); waste management (colour-coded bags, sharps containers,
autoclaving); records (accident register, training, Hepatitis B immunisation, safety audits).

**B6.** Nominal — categories without order (blood group, fingerprint pattern); ordinal — ordered
without equal intervals (burn degree, Mohs hardness); interval — equal intervals, no true zero
(temperature °C); ratio — true zero (mass, refractive index, drug concentration). Note that the
scale determines the permissible statistic.

**B7. Worked solution**

| xᵢ | (xᵢ − x̄) | (xᵢ − x̄)² |
|---|---|---|
| 1.5182 | −0.00040 | 1.60 × 10⁻⁷ |
| 1.5185 | −0.00010 | 1.00 × 10⁻⁸ |
| 1.5185 | −0.00010 | 1.00 × 10⁻⁸ |
| 1.5187 | +0.00010 | 1.00 × 10⁻⁸ |
| 1.5191 | +0.00050 | 2.50 × 10⁻⁷ |

Σx = 7.5930 → **Mean x̄ = 7.5930 / 5 = 1.51860**
Ordered: 1.5182, 1.5185, **1.5185**, 1.5187, 1.5191 → **Median = 1.5185**
**Mode = 1.5185** (occurs twice)
Σ(x − x̄)² = 4.40 × 10⁻⁷ → **s = √(4.40 × 10⁻⁷ / 4) = √(1.10 × 10⁻⁷) = 3.32 × 10⁻⁴**
**CV = (0.000332 / 1.5186) × 100 = 0.022 %** — extremely precise, as expected for RI measurement.

**B8.** MD = Σ|xᵢ − x̄| / n, using absolute deviations because Σ(x − x̄) = 0; simple but not
algebraically tractable. SD is the root mean square deviation, is amenable to further mathematics
and underlies the normal distribution and control charts. **CV** expresses SD as a percentage of
the mean, allowing comparison of precision between methods or between analytes with different
units; in forensic quantitation a CV below about 5 % is generally acceptable.

**B9.** Addition rule — mutually exclusive: P(A∪B) = P(A) + P(B); otherwise subtract P(A∩B).
*Forensic use:* the probability that a stain is group A **or** group B. Multiplication rule —
independent: P(A∩B) = P(A)×P(B); dependent: P(A)×P(B|A). *Forensic use:* the **product rule** for
multiplying allele frequencies across unlinked STR loci, which is why the loci must be chosen
unlinked and why Y-STRs (completely linked) must be treated as a single haplotype instead.

**B10.** Definition; assumption of **independence** between the two systems. Coincidence
probability = 0.28 × 0.36 = **0.1008 ≈ 10 %**, i.e. about 1 in 10 unrelated persons would match —
modest evidential weight, illustrating why serology gives class information while DNA
individualises.

**B11.** Definition; the inversion of the conditional. *Example:* a random match probability of
1 in 1,000,000 in a city of 10 million adults means roughly 10 people would match; the probability
that this suspect is the source is therefore not 999,999/1,000,000. Correct reporting: "the
probability of observing this profile in a randomly selected unrelated individual is 1 in a
million" — never "the probability that the suspect is innocent". Mention the mirror-image **defence
attorney's fallacy** (dismissing the evidence because many people would match, ignoring the other
evidence narrowing the pool).

**B12. Bayes numerical (worked).** A presumptive test is positive in 99 % of true blood stains and
gives a false positive in 5 % of non-blood stains; 20 % of submitted stains are actually blood.
A stain tests positive — what is the probability it is blood?

P(+) = (0.99 × 0.20) + (0.05 × 0.80) = 0.198 + 0.040 = 0.238
**P(blood | +) = 0.198 / 0.238 = 0.832 ≈ 83 %**
Comment: despite a "99 % accurate" test, about one positive in six is wrong, because the prior
matters — which is precisely why presumptive tests must be confirmed.

### Section C

**C1.** Part 1 — LIMS functions, benefits and forensic requirements. Part 2 — chain of custody:
definition, what is recorded, physical safeguards, and the LAN/barcode system with its benefits.
Part 3 — security (access control, CCTV, strongrooms, cyber security), validation (all parameters),
and safety (engineering controls, PPE, BSL-2, chemical safety, waste, records). Conclude with
ISO/IEC 17025 and NABL accreditation tying all three together.

**C2.** Central tendency — mean (formula, merits, demerits, affected by outliers), median (formula
for grouped data, unaffected by extremes), mode (only average for nominal data), and the empirical
relation. Dispersion — range, mean deviation, variance and SD (with the n vs n−1 distinction), and
CV. The normal distribution and the 68–95–99.7 rule; control charts. Worked example as in B7.
Forensic applications throughout — RI of glass, blood alcohol replicates, population frequency data.

**C3.** Statement and derivation of Bayes' theorem from conditional probability; the three terms
(prior, likelihood, posterior); the **odds form** and the likelihood ratio; the division of labour
between scientist (LR) and court (priors); a verbal scale for LR values; the worked numerical from
B12 or a DNA example; and the two fallacies. Conclude with the growing use of LR reporting in
Indian and international forensic practice.

**C4.** Purpose (non-parametric, categorical, frequencies not percentages); the formula; the two
applications with their degrees of freedom; the five procedural steps; conditions (independence,
expected frequency ≥ 5, Yates' correction for 2 × 2); the decision rule. Worked example 1 —
goodness of fit to a 60:30:10 fingerprint pattern ratio (χ² = 2.50, df = 2, critical 5.99, do not
reject). Worked example 2 — a 2 × 2 test of independence (χ² = 3.43, df = 1, critical 3.84, not
significant). Conclude with the limitations of χ² — it detects association, not causation, and is
sensitive to sample size.
