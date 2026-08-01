# Practice Questions &middot; FSMS SI-4 Unit-III: Fingerprint Classification Techniques

**How to use:** attempt closed-book and in writing. Section A ≈ 1 minute each, Section B ≈ 7
minutes, Section C ≈ 15 minutes. Mark against the key, then log weak topics in
[progress.md](../../../plan/progress.md).

---

## Section A — Objective / MCQ (1 mark each)

1. In the primary classification, a whorl on finger 3 scores — (a) 16 (b) **8** (c) 4 (d) 2
2. The primary classification of a person with all loops is — (a) 0/0 (b) **1/1** (c) 16/16 (d) 32/32
3. The number of possible primary groupings is — (a) 512 (b) **1024** (c) 2048 (d) 256
4. The secondary classification is derived from the — (a) thumbs (b) **index fingers** (c) little fingers (d) ring fingers
5. A radial loop on a non-index finger is shown as — (a) R (b) **r** (c) U (d) u
6. The final is the ridge count of the — (a) right thumb (b) left index (c) **right little finger** (d) left little finger
7. The key is the ridge count of the first loop, excluding the — (a) thumbs (b) index fingers (c) **little fingers** (d) ring fingers
8. The NCIC code for an amputated finger is — (a) SR (b) **XX** (c) AA (d) TT
9. Battley's system is used for — (a) ten-digit filing (b) **single-digit filing** (c) palm prints (d) footprints
10. India's current national AFIS is — (a) FACTS (b) IAFIS (c) **NAFIS** (d) CODIS

---

## Section B — Short Answer (5 marks each)

1. Why is fingerprint classification necessary? Distinguish ten-digit from single-digit classification.
2. Explain the primary classification with the numerical values and give a worked example.
3. Explain the secondary classification and the small letter group.
4. Explain the sub-secondary classification with the ridge count limits.
5. Explain the key, major division and final, and write out a complete Henry formula.
6. Why is single-digit classification needed? Describe the Battley system.
7. Describe the NCIC classification with its codes.
8. Describe the working of an AFIS from capture to candidate list.
9. Name and explain the four types of AFIS search.
10. Write a note on FACTS and NAFIS.
11. Compare manual Henry classification with AFIS.

---

## Section C — Long Answer (10 marks each)

1. Explain the Henry system of classification in full — primary, secondary, sub-secondary, key, major and final — with worked examples.
2. Describe the automated fingerprint identification system: working, search types, standards, advantages and limitations, with reference to the Indian systems FACTS and NAFIS.

---

## Answer Key and Model Points

**Section A:** 1-(b), 2-(b), 3-(b), 4-(b), 5-(b), 6-(c), 7-(c), 8-(b), 9-(b), 10-(c)

**B1.** Classification is for filing and retrieval, not identification; ten-digit answers "does this
arrested person have a record?", single-digit answers "whose finger made this chance print?".

**B2.** Finger numbering; the pair values 16, 8, 4, 2, 1; only whorls score; the formula with the
+1 and its reason; range 1/1 to 32/32 giving 1024 groups. Worked example: whorls on 1, 2, 5 and 8 →
even 16 + 2 = 18, +1 = 19; odd 16 + 4 = 20, +1 = 21 → **19/21**. Add the all-loops and all-whorls
extremes.

**B3.** Right index over left index; the symbols A, T, R, U, W, C, D, X; the small letter group
(a, t, r on non-index fingers) written in correct relative position, and why rare patterns are
powerful discriminators.

**B4.** Fingers 2, 3, 4 over 7, 8, 9; ridge count for loops with the limits (index 1–9, middle 1–10,
ring 1–13 = Inner) and ridge tracing for whorls (I, M, O); written as three symbols over three.

**B5.** Key — ridge count of the first loop excluding little fingers, placed at the extreme left;
Major — from the thumbs, S/M/L for loops by count and I/M/O for whorls by tracing; Final — ridge
count of the right little finger, at the extreme right. Then write a full formula such as
17 M 19 U IOI 12 over S 21 rU MMO.

**B6.** A chance print is one finger, so the ten-digit formula cannot be computed; the Battley glass
with seven concentric circles fixing feature positions relative to the core; Collins and five-finger
systems; and the point that AFIS has superseded them.

**B7.** Two characters per finger, twenty in total; the code table including AA, TT, ulnar loop as
ridge count, PI/PM/PO, CI/CM/CO, DI/DM/DO, XI/XM/XO, XX and SR; designed for machine entry and
transmission.

**B8.** The pipeline — capture at 500–1000 ppi, enhancement and thinning, minutiae extraction as
coordinates, type and angle, template matching invariant to rotation and translation, ranked
candidate list, and the human examiner's final decision by ACE-V.

**B9.** TP/TP, LT/TP, TP/UL and LT/UL, each with the investigative question it answers.

**B10.** FACTS — CMC with NCRB, deployed at CFPB and state bureaux from the early 1990s, FACTS 5.0;
NAFIS — NCRB 2020, web-enabled, unique 10-digit ID, integrated with CCTNS.

**B11.** The comparison table — purpose, input required, ability to handle a single latent, speed,
basis and who makes the identification.

**C1–C2.** Combine the above with at least two worked primary calculations and the full formula;
for C2 add the standards (ANSI/NIST-ITL, WSQ, EFS, NFIQ), advantages, limitations and the Mayfield
caution.
