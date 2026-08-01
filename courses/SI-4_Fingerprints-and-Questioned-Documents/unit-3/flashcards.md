# Flashcards &middot; FSMS SI-4 Unit-III: Fingerprint Classification Techniques

**Cards: 17** &middot; cover the answer, say it aloud, then check. Import into Anki as a Basic note type with `Q:` / `A:` as the separator.

---

Q: What is the purpose of fingerprint classification?
A: Filing and retrieval — giving each slip a unique address so that a search examines a few hundred records instead of millions. Identification is always made afterwards by ridge-detail comparison.

Q: Give the finger numbering used in the Henry system.
A: 1–5 are right thumb, index, middle, ring and little; 6–10 are left thumb, index, middle, ring and little.

Q: Give the numerical values of the five finger pairs.
A: Fingers 1 and 2 = 16; 3 and 4 = 8; 5 and 6 = 4; 7 and 8 = 2; 9 and 10 = 1.

Q: Write the primary classification formula.
A: Primary = (sum of whorl values on even-numbered fingers + 1) / (sum of whorl values on odd-numbered fingers + 1). Only whorls score; arches and loops score zero.

Q: Why is 1 added to numerator and denominator?
A: To avoid a zero numerator or denominator; the range becomes 1/1 to 32/32, giving 1024 possible primary groupings.

Q: A subject has whorls on fingers 1, 2, 5 and 8 only. Calculate the primary classification.
A: Even fingers: whorls at 2 (16) and 8 (2) = 18, +1 = 19. Odd fingers: whorls at 1 (16) and 5 (4) = 20, +1 = 21. Primary = 19/21.

Q: What is the primary classification of a person with all loops, and one with all whorls?
A: All loops or arches = 1/1 (the most crowded group). All whorls = 32/32.

Q: How is the secondary classification derived, and what symbols are used?
A: From the index fingers — right index over left index. Symbols: A plain arch, T tented arch, R radial loop, U ulnar loop, W plain whorl, C central pocket loop whorl, D double loop whorl, X accidental whorl.

Q: What is the small letter group?
A: An arch (a), tented arch (t) or radial loop (r) appearing on any finger other than the index fingers is brought up into the secondary classification as a small letter in its correct relative position, because such patterns are rare and therefore highly discriminating.

Q: Which fingers are used for the sub-secondary, and what are the loop ridge count limits?
A: Fingers 2, 3, 4 over 7, 8, 9. Inner if the count is: index 1–9, middle 1–10, ring 1–13; Outer above those.

Q: Define the key, the major division and the final.
A: Key — the ridge count of the first loop on the slip, excluding the little fingers. Major — derived from the thumbs (S/M/L by ridge count for loops, I/M/O by tracing for whorls). Final — the ridge count of the loop on the right little finger.

Q: Why is single-digit classification needed, and name a system.
A: A chance print is normally one finger, so the ten-digit formula cannot be computed. The Battley system files each finger separately using a glass with concentric circles; the Collins and five-finger systems are others.

Q: Give the NCIC codes for a plain arch, a tented arch, an ulnar loop, a plain whorl with meeting trace, and an amputated finger.
A: AA, TT, the two-digit ridge count, PM, and XX. A scarred or unclassifiable finger is SR.

Q: Outline how AFIS works.
A: Capture at 500–1000 ppi → image enhancement and thinning → automatic extraction of minutiae as coordinates, type and ridge angle → search of the template database → a ranked candidate list → final comparison and decision by a human examiner.

Q: Name the four AFIS search types.
A: TP/TP (ten-print against ten-print), LT/TP (latent against ten-print), TP/UL (ten-print against unsolved latents) and LT/UL (latent against latent, for linking crimes).

Q: What is the critical caveat about AFIS, and which case illustrates it?
A: AFIS never identifies anyone — it only shortlists; identification is always made by a qualified examiner using ACE-V. The Brandon Mayfield misidentification (Madrid, 2004) began with an AFIS candidate list.

Q: What are FACTS and NAFIS?
A: FACTS — Fingerprint Analysis and Criminal Tracing System, India's indigenous AFIS developed by CMC with the NCRB. NAFIS — the National Automated Fingerprint Identification System launched by NCRB in 2020, which superseded it.
