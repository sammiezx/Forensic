# FSMS SI-4 &middot; Unit-III: Fingerprint Classification Techniques

**Teaching Hours:** 15

> **Exam note:** this unit is **arithmetic**, and it cannot be learned by reading. Work the primary
> classification numerator/denominator until you can do it in your head, and practise the
> **1 : 2 : 4 : 8 : 16 numerical values** until they are automatic. "Explain the Henry
> classification system with an example" is close to a guaranteed long-answer question — and the
> example is what earns the marks.

---

## Syllabus Coverage Checklist

- [ ] Single digit classification
- [ ] 10-digit classification
- [ ] Henry classification system
- [ ] Numerical value and symbols
- [ ] Primary classification
- [ ] Secondary classification
- [ ] Sub-secondary classification
- [ ] Final classification
- [ ] NCIC classification
- [ ] AFIS classification
- [ ] Introduction to FACTS and AFIS

---

## 1. Why Classification Exists

Before computers, a bureau might hold **millions of ten-digit slips**. To determine whether an
arrested person already had a record, the slip had to be **filed at a unique address** derived from
the patterns themselves, so that the search examined a few hundred slips rather than millions.

**Classification is therefore a filing and retrieval system, not an identification system.**
Identification is always made afterwards by ridge-detail comparison. This distinction is the first
sentence of a good answer.

**Two problems, two systems**

| System | Used when | Basis |
|---|---|---|
| **Ten-digit classification** | You have **all ten fingers** of a known person (an arrested person's slip) — "does this person already have a record?" | The pattern of all ten fingers combined |
| **Single-digit classification** | You have **one chance print** from a scene — "whose finger made this?" | Detailed sub-classification of individual fingers |

---

## 2. The Henry Classification System

Devised by **Sir Edward Henry** with **Azizul Haque** and **Hem Chandra Bose** in **Bengal
(1896–97)**, adopted by the Government of India in 1897 and by Scotland Yard in 1901. It became the
standard system throughout the English-speaking world.

The complete Henry classification is written as a **formula in six parts**:

```
  Key   Major   Primary   Secondary   Sub-secondary   Final
 ─────────────────────────────────────────────────────────────
  17     M       25        U          IOI              12
         S       17        rU
```

Conventionally written as a fraction, with the **numerator** derived from the even-numbered fingers
and the **denominator** from the odd-numbered fingers.

### 2.1 Finger numbering — memorise this

| No. | Finger | No. | Finger |
|---|---|---|---|
| **1** | Right thumb | **6** | Left thumb |
| **2** | Right index | **7** | Left index |
| **3** | Right middle | **8** | Left middle |
| **4** | Right ring | **9** | Left ring |
| **5** | Right little | **10** | Left little |

---

## 3. Primary Classification

**The most important calculation in the unit.** It depends **only on whorls**; arches and loops
count as zero.

### 3.1 Numerical values

The ten fingers are taken in **pairs**, and each pair carries a value. **A whorl (of any type —
plain, central pocket loop, double loop or accidental) scores the value of the finger on which it
appears. Arches and loops score 0.**

| Pair | Fingers | Value of a whorl |
|---|---|---|
| 1st | 1 and 2 (R thumb, R index) | **16** |
| 2nd | 3 and 4 (R middle, R ring) | **8** |
| 3rd | 5 and 6 (R little, L thumb) | **4** |
| 4th | 7 and 8 (L index, L middle) | **2** |
| 5th | 9 and 10 (L ring, L little) | **1** |

### 3.2 The formula

```
              Sum of values of whorls on EVEN-numbered fingers (2, 4, 6, 8, 10)  +  1
Primary  =  ────────────────────────────────────────────────────────────────────────
              Sum of values of whorls on ODD-numbered fingers (1, 3, 5, 7, 9)   +  1
```

**Why "+1"?** To avoid a zero numerator or denominator — a person with no whorls at all would
otherwise be 0/0. With the +1 the range becomes **1/1 to 32/32**, giving **1024 possible primary
groupings**.

> ### Worked example 1
> A subject has whorls on fingers **1, 2, 5 and 8**; all others are loops or arches.
>
> | Finger | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
> |---|---|---|---|---|---|---|---|---|---|---|
> | Pattern | W | W | L | L | W | L | L | W | L | L |
> | Value if whorl | 16 | 16 | 8 | 8 | 4 | 4 | 2 | 2 | 1 | 1 |
>
> **Numerator (even fingers 2, 4, 6, 8, 10):** whorls at 2 (16) and 8 (2) → 16 + 2 = 18; **+1 = 19**
> **Denominator (odd fingers 1, 3, 5, 7, 9):** whorls at 1 (16) and 5 (4) → 16 + 4 = 20; **+1 = 21**
>
> **Primary classification = 19/21**

> ### Worked example 2
> **All ten fingers are whorls.**
> Numerator = 16 + 8 + 4 + 2 + 1 = 31, **+1 = 32**
> Denominator = 16 + 8 + 4 + 2 + 1 = 31, **+1 = 32**
> **Primary = 32/32** — the maximum.
>
> **All ten fingers are loops or arches** → **Primary = 1/1** — the minimum, and by far the most
> crowded group, which is exactly why the further sub-divisions below are needed.

---

## 4. Secondary Classification

Sub-divides the primary group using the **index fingers**, expressed by **capital letters** for the
index fingers themselves:

```
                 Pattern of the RIGHT INDEX finger (finger 2)   → numerator
Secondary  =  ───────────────────────────────────────────────────
                 Pattern of the LEFT INDEX finger (finger 7)    → denominator
```

**Symbols used**

| Symbol | Pattern |
|---|---|
| **A** | Plain arch |
| **T** | Tented arch |
| **R** | Radial loop |
| **U** | Ulnar loop |
| **W** | Plain whorl |
| **C** | Central pocket loop whorl |
| **D** | Double loop whorl |
| **X** | Accidental whorl |

**The small-letter group.** Where an **arch (a), tented arch (t) or radial loop (r)** appears on
**any finger other than the index fingers**, it is brought up into the secondary classification as a
**small letter**, written in its correct relative position to the capital letter of that hand.
(Ulnar loops and whorls in those positions are represented by a dash or simply by the count of
intervening fingers.) This is done because small-letter patterns are rare, so they are powerful
discriminators.

*Example:* `2 a U r / 1 t A` means, on the right hand, one small-letter pattern (arch) before the
index (which is an ulnar loop) and a radial loop after it, and so on.

---

## 5. Sub-Secondary Classification

Sub-divides the secondary group by converting the **loops and whorls of fingers 2, 3, 4 and 7, 8, 9
(the index, middle and ring fingers of both hands)** into symbols derived from **ridge counting** and
**ridge tracing**.

**For loops — ridge count** (delta to core, excluding both):

| Finger | Inner (I) if count is | Outer (O) if count is |
|---|---|---|
| **Index** (2, 7) | **1–9** | **10 or more** |
| **Middle** (3, 8) | **1–10** | **11 or more** |
| **Ring** (4, 9) | **1–13** | **14 or more** |

**For whorls — ridge tracing** (left delta, lower branch at a bifurcation, count ridges between the
traced ridge and the right delta):

- **I (inner)** — passes inside the right delta with **3 or more** intervening ridges
- **M (meeting)** — **2 or fewer** intervening ridges, either side
- **O (outer)** — passes outside the right delta with **3 or more** intervening ridges

The result is written as three symbols over three symbols, e.g. **IOI / MMO**.

---

## 6. The Key, the Major Division and the Final

**Key** — the **ridge count of the first loop** appearing on the slip (taking the fingers in order
from finger 1), **excluding the little fingers**. If there is no loop, the ridge count of the first
whorl is used. The key is always placed at the **extreme left** of the formula.

**Major division** — derived from the **thumbs** (fingers 1 and 6). For **whorls** it is the ridge
**tracing** (I, M, O). For **loops** it is the ridge **count**, converted into **S (small), M
(medium) or L (large)** according to a table:

| Denominator (right thumb, finger 1) count | Symbol |
|---|---|
| 1–11 | **S** |
| 12–16 | **M** |
| 17 or more | **L** |

(The numerator — the left thumb, finger 6 — uses a table that depends on the value already obtained
for the right thumb.)

**Final** — the **ridge count of the loop on the right little finger (finger 5)**, placed at the
extreme right of the formula. If finger 5 has a whorl, the count is taken between the delta and the
core; if it is an arch, the final is left blank, and the left little finger (10) may be used
instead.

### Putting the whole formula together

```
   Key   Major   Primary   Secondary   Sub-secondary   Final
    17     M        19          U            IOI          12
           S        21         rU            MMO
```

Every slip in the bureau receives such an address, and a search consults only the drawer bearing
that address.

---

## 7. Single-Digit Classification

**The problem:** a chance print from a scene is normally **one finger**, so the ten-digit formula
cannot be computed at all.

**The solution:** a separate **single-digit collection** in which each finger of each recorded
criminal is filed independently, sub-divided in far more detail than the ten-digit system — by
pattern type, ridge count/tracing, the position of the delta and core, ridge characteristics, and
in some systems the presence of scars and creases.

**Systems used:** the **Battley single-digit system** (using a Battley glass with seven concentric
circles to fix the position of features relative to the core), the **Collins system**, and the
**five-finger system**. In practice these are enormously laborious, and single-digit search is one
of the two problems (with latent search generally) that **AFIS** was invented to solve.

**Practical use in India:** where a suspect is known, the chance print is compared directly with
that person's slip. Where no suspect exists, the chance print is searched through **NAFIS**, and the
single-digit collection is now largely of historical interest.

---

## 8. The NCIC Classification

The **National Crime Information Center (FBI, USA)** system encodes each finger as a **two-character
code**, giving a **20-character string** for the ten fingers, designed for **computer entry and
transmission** rather than for manual filing.

| Pattern | NCIC code |
|---|---|
| **Plain arch** | **AA** |
| **Tented arch** | **TT** |
| **Radial loop** | **r** + the two-digit ridge count (e.g. a count of 9 → **r09**, written as two characters after the leading letter in the full convention) |
| **Ulnar loop** | The **two-digit ridge count** (e.g. 14 → **14**); counts of 50+ are coded accordingly |
| **Plain whorl** | **PI, PM, PO** (whorl type + tracing Inner/Meeting/Outer) |
| **Central pocket loop whorl** | **CI, CM, CO** |
| **Double loop whorl** | **DI, DM, DO** |
| **Accidental whorl** | **XI, XM, XO** |
| **Missing/amputated finger** | **XX** |
| **Scarred/unclassifiable** | **SR** |

**Advantages:** compact, unambiguous, machine-readable, and it preserves both pattern type and
ridge count/tracing in a fixed-width field — which is why it survives as the pattern-classification
field inside modern databases.

---

## 9. AFIS — Automated Fingerprint Identification System

### 9.1 What it does

AFIS digitises fingerprints, **automatically extracts the minutiae**, stores them as a mathematical
template, and searches a database to produce a **ranked candidate list**. It replaces the manual
filing formula entirely: the computer does not need the print to be "classified" into a drawer,
because it can compare against the whole database.

### 9.2 How it works

```
 Capture (live-scan or scanned inked slip or latent photograph, ≥ 500 ppi; 1000 ppi for latents)
      ↓
 Image enhancement (contrast, ridge flow filtering, binarisation, thinning to a skeleton)
      ↓
 Feature extraction — each minutia encoded as (x, y coordinates, type, ridge angle/direction),
                      plus core/delta positions and ridge counts between minutiae
      ↓
 Template stored / searched — matching algorithm compares relative geometry, which is
                              invariant to rotation and translation
      ↓
 Candidate list ranked by similarity score
      ↓
 ★ HUMAN EXAMINER makes the final comparison and the identification decision ★
```

**Types of search:** TP/TP (ten-print against ten-print — is this arrested person already on
record?), **LT/TP (latent against ten-print — whose finger made this scene mark?)**, TP/UL
(ten-print against the unsolved latent file — does this new arrestee match any old scene print?),
and LT/UL (latent against latent — linking unsolved crimes to one another).

### 9.3 The critical caveat

**AFIS never identifies anyone.** It returns candidates ranked by score; the identification is
always made by a qualified examiner using **ACE-V**. This point must appear in your answer — the
**Brandon Mayfield** misidentification (Madrid, 2004) began with an AFIS candidate list, and is the
standard illustration of what happens when the machine's shortlist is treated as an answer.

### 9.4 Standards and systems

- **Standards:** ANSI/NIST-ITL data format for interchange; **WSQ** (Wavelet Scalar Quantization)
  compression for fingerprint images; **EFS** (extended feature set) for latents; **NFIQ** for image
  quality scoring.
- **India — NAFIS (National Automated Fingerprint Identification System)**, launched by the
  **NCRB in 2020**, a nationwide web-enabled database giving every record a unique 10-digit ID and
  accessible to police across states through **CCTNS**.
- **Elsewhere:** the FBI's **IAFIS**, now the **Next Generation Identification (NGI)** system;
  **Eurodac** and **Prüm** in Europe.
- **Related biometrics:** **Aadhaar** in India holds fingerprints and iris data for over a billion
  people, though its use in criminal investigation is legally restricted.

### 9.5 Advantages and limitations

**Advantages:** searches millions of records in minutes; solves cases with no suspect (the single
biggest change AFIS brought); works across jurisdictions; eliminates the enormous labour of manual
filing; and enables cold-case linkage.

**Limitations:** performance depends on **latent quality** — poor, smudged or partial marks may
fail to encode; automatic minutiae extraction on latents usually requires **manual editing** by an
examiner; database coverage limits results (a print of a person with no record will never match);
interoperability problems between vendors and jurisdictions; and the risk of over-reliance on the
score.

---

## 10. FACTS — Fingerprint Analysis and Criminal Tracing System

**FACTS** is the **indigenous Indian AFIS**, developed by **CMC Limited** in collaboration with the
**NCRB**, and deployed at the Central Finger Print Bureau and State Finger Print Bureaux from the
early 1990s. **FACTS 5.0** was the widely deployed version before the migration to NAFIS.

**Capabilities:** capture and storage of ten-digit slips and chance prints; automatic minutiae
extraction and encoding; ten-print and latent searching; retrieval of criminal records and
photographs; and generation of the classification formula. It supports the same four search types
as any AFIS (TP/TP, LT/TP, TP/UL, LT/UL).

**Significance:** FACTS made India one of the earlier countries to computerise fingerprint bureaux
nationally, and it is the direct ancestor of **NAFIS**, which superseded it with a modern,
web-based, nationally integrated architecture.

---

## 11. Comparison of the Systems

| Feature | Henry (manual) | NCIC | AFIS / NAFIS |
|---|---|---|---|
| **Purpose** | Manual filing and retrieval | Coded transmission and storage | Automated search and candidate ranking |
| **Input required** | All ten rolled prints | All ten prints | Ten prints **or a single latent** |
| **Handles a single chance print?** | No (needs the single-digit collection) | No | **Yes — its principal advantage** |
| **Speed** | Hours to days | — | Minutes |
| **Basis** | Pattern type, ridge count, ridge tracing | Pattern + count/tracing as a 20-character code | Minutiae coordinates, type and direction |
| **Who identifies** | Examiner | Examiner | **Examiner** (the system only shortlists) |

---

## Quick Revision Summary

- Classification is for **filing and retrieval**, not identification.
- **Finger numbering:** 1–5 right thumb → right little; 6–10 left thumb → left little.
- **Primary = (whorl values on EVEN fingers + 1) / (whorl values on ODD fingers + 1)**;
  pair values **16, 8, 4, 2, 1**; only **whorls** score; range **1/1 to 32/32** = 1024 groups.
  All loops → 1/1; all whorls → 32/32.
- **Secondary** = right index over left index, using **A T R U W C D X**; rare small letters
  (a, t, r) on other fingers are brought up.
- **Sub-secondary** = ridge **count** for loops (index 1–9 = I; middle 1–10 = I; ring 1–13 = I) and
  ridge **tracing** for whorls (**I / M / O**) on fingers 2, 3, 4 over 7, 8, 9.
- **Key** = ridge count of the first loop (excluding little fingers); **Major** = thumbs
  (S/M/L for loops, I/M/O for whorls); **Final** = ridge count of the right little finger.
- **Single-digit** systems (Battley) exist for chance prints; superseded by AFIS.
- **NCIC** = 2 characters per finger, 20 in total: AA, TT, ulnar loop = ridge count, whorls =
  PI/PM/PO, CI/CM/CO, DI/DM/DO, XI/XM/XO; **XX** amputated; **SR** scarred.
- **AFIS**: capture → enhance → extract minutiae (x, y, type, angle) → search → **ranked candidate
  list** → **human examiner decides**. Searches: TP/TP, **LT/TP**, TP/UL, LT/UL.
- **FACTS** (CMC + NCRB) is India's indigenous AFIS; **NAFIS** (NCRB, 2020) is the current national
  system.

## Key Terms

| Term | Meaning |
|---|---|
| Primary classification | Whorl-based fraction, the first level of Henry filing |
| Numerical value | 16, 8, 4, 2, 1 assigned to the five finger pairs |
| Secondary classification | Index-finger patterns, expressed as capital letters |
| Small letter group | Rare arch/tented arch/radial loop on a non-index finger |
| Sub-secondary | Ridge counts and tracings of index, middle and ring fingers |
| Key | Ridge count of the first loop on the slip |
| Major division | Classification derived from the thumbs |
| Final | Ridge count of the right little finger |
| Battley system | Single-digit classification using concentric circles |
| NCIC code | Two-character-per-finger code used for computer storage |
| Minutiae template | Encoded set of minutiae coordinates and directions used by AFIS |
| Candidate list | Ranked AFIS output requiring human verification |
| FACTS | Fingerprint Analysis and Criminal Tracing System — India's earlier AFIS |
| NAFIS | National Automated Fingerprint Identification System (NCRB, 2020) |
