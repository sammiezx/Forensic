# Flashcards &middot; FSMS SI-1 Unit-IV: Laboratory Management System & Forensic Statistics

**Cards: 28** — the statistics cards are formulas. Write each one out rather than reciting it.

---

Q: What is a LIMS?
A: Laboratory Information Management System — software managing sample login, workflow allocation, chain of custody, instrument data, QC records, reporting and an immutable audit trail.

Q: Why is an audit trail a legal requirement in a LIMS?
A: It records every creation, modification and deletion with user identity and timestamp, so that the integrity of the data can be proved in court and back-dating is impossible.

Q: Define chain of custody.
A: The chronological documentation of the seizure, custody, control, transfer, analysis and disposition of an exhibit, proving that the item examined is the item seized and that it was not altered.

Q: What is recorded at every transfer of an exhibit?
A: Exhibit number and description; the person releasing and the person receiving with designation and signature; date and time; purpose of transfer; condition of the seals; and storage location.

Q: Why is a specimen seal impression sent separately from the exhibits?
A: So the laboratory can verify that the seals on the packets are intact and identical to the seizing officer's seal.

Q: What is validation?
A: Documented evidence that a method is fit for its intended purpose.

Q: Name six validation parameters.
A: Accuracy, precision, specificity/selectivity, limit of detection, limit of quantitation, linearity and range (also robustness and measurement uncertainty).

Q: Distinguish LOD from LOQ.
A: LOD is the lowest amount detectable (commonly signal-to-noise ≥ 3); LOQ is the lowest amount quantifiable with acceptable precision (S/N ≥ 10).

Q: What biosafety level applies to routine forensic biology?
A: BSL-2, with universal precautions — every biological exhibit treated as potentially infectious for HIV, HBV, HCV and tuberculosis.

Q: Name the four scales of measurement with an example of each.
A: Nominal (blood group), ordinal (injury severity), interval (temperature in °C), ratio (mass, concentration).

Q: Which measure of central tendency can be used for nominal data?
A: Only the **mode** — a mean or median of categories is meaningless.

Q: Which measure of central tendency is unaffected by extreme values?
A: The median — which is why it suits skewed forensic data such as drug concentrations and post-mortem intervals.

Q: State the empirical relationship between mean, median and mode.
A: Mode ≈ 3 Median − 2 Mean (for moderately skewed distributions).

Q: Write the formula for the arithmetic mean of grouped data.
A: x̄ = Σ fᵢxᵢ / Σ fᵢ

Q: Write the formula for the median of grouped data.
A: Median = L + [(N/2 − C) / f] × h, where L is the lower boundary of the median class, C the cumulative frequency before it, f its frequency and h the class width.

Q: Write the formula for the sample standard deviation.
A: s = √[ Σ(xᵢ − x̄)² / (n − 1) ] — dividing by (n − 1) is Bessel's correction, giving the unbiased estimate.

Q: What is the coefficient of variation and why is it used?
A: CV = (σ / x̄) × 100 % — a relative measure of dispersion, allowing precision to be compared between methods or between analytes measured in different units.

Q: What proportion of a normal distribution lies within ±1σ, ±2σ and ±3σ?
A: 68.27 %, 95.45 % and 99.73 % — the basis of control chart warning (±2σ) and action (±3σ) limits.

Q: Give the classical definition of probability.
A: P(A) = number of favourable outcomes ÷ total number of equally likely outcomes, where outcomes are equally likely, mutually exclusive and exhaustive.

Q: State the addition rule for two events that are not mutually exclusive.
A: P(A ∪ B) = P(A) + P(B) − P(A ∩ B)

Q: State the multiplication rule for independent events, and give its forensic application.
A: P(A ∩ B) = P(A) × P(B) — the **product rule**, used to multiply allele frequencies across independent STR loci to obtain a DNA profile frequency.

Q: Define conditional probability.
A: P(A|B) = P(A ∩ B) / P(B) — the probability of A given that B has occurred.

Q: What is coincidence probability (random match probability)?
A: The probability that a randomly selected unrelated person from the relevant population would share the observed characteristic — i.e. that the match arose by chance.

Q: State Bayes' theorem.
A: P(H|E) = P(E|H)·P(H) / P(E), where P(E) = Σ P(E|Hᵢ)P(Hᵢ).

Q: Write Bayes' theorem in odds form and say which part the forensic scientist supplies.
A: Posterior odds = **likelihood ratio** × prior odds. The scientist supplies **only the likelihood ratio**, P(E|Hp)/P(E|Hd); the prior odds belong to the court.

Q: What is the prosecutor's fallacy?
A: Confusing P(evidence | innocent) with P(innocent | evidence) — e.g. reporting a 1-in-a-million match probability as a 1-in-a-million chance of innocence.

Q: Write the chi-square formula and state the degrees of freedom for each of its two uses.
A: χ² = Σ (O − E)² / E. Goodness of fit: df = k − 1. Test of independence in an r × c table: df = (r − 1)(c − 1).

Q: What is the critical value of χ² at df = 1 and α = 0.05, and what does exceeding it mean?
A: 3.84. If the calculated χ² exceeds the table value, the null hypothesis is rejected — the difference is statistically significant.
