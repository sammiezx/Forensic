# FSMS SI-5 &middot; Unit-II: Classical Genetics

**Teaching Hours:** 15

> **Exam note:** this unit is the **theory base for DNA profiling** in Semester II, and it is the
> one unit in SI-5 with **numerical problems**. Mendelian ratios, pedigree analysis and linkage
> (map distance from recombination frequency) are all solvable — practise them with a pen. The
> Griffith–Avery–Hershey–Chase sequence and karyotyping/chromosomal abnormalities are the standard
> descriptive questions.

---

## Syllabus Coverage Checklist

- [ ] Organization of the genome
- [ ] Structure and functions of nucleic acids
- [ ] Griffith's experiments
- [ ] Mendelian inheritance and its extensions
- [ ] Pedigree analysis
- [ ] Sex-linked inheritance
- [ ] Linkage and crossing over
- [ ] Cytoplasmic inheritance and maternal effects
- [ ] Cytogenetics: karyotyping
- [ ] Chromosomal abnormalities

---

## 1. Organization of the Genome

**Genome** — the complete set of genetic material of an organism. The **human genome** comprises
about **3.2 billion base pairs** distributed over **23 pairs of chromosomes** (22 autosomal pairs
+ 1 sex pair) in the nucleus, plus a small **circular mitochondrial genome** of **16,569 bp**.

Only about **1–2 % of the nuclear genome codes for protein** (roughly 20,000 genes); the rest is
non-coding — and it is largely this non-coding fraction that forensic science exploits, because it
is highly variable and not under selective pressure.

### Levels of packaging

```
DNA double helix (2 nm)
   → wound around a histone octamer (H2A, H2B, H3, H4 ×2) = NUCLEOSOME ("beads on a string", 11 nm)
   → coiled into the 30 nm SOLENOID fibre (H1 histone)
   → looped domains on a protein scaffold (300 nm)
   → condensed CHROMATID (700 nm)
   → METAPHASE CHROMOSOME (1400 nm)
```

**Chromatin types:** **euchromatin** (loosely packed, transcriptionally active) and
**heterochromatin** (densely packed, inactive — constitutive, as at centromeres and telomeres, or
facultative, as in the inactivated X/**Barr body**).

**Chromosome structure:** chromatids, **centromere** (with the kinetochore), **telomeres**
(repetitive TTAGGG caps), and the **nucleolar organiser region**. Classified by centromere
position as **metacentric, submetacentric, acrocentric** and telocentric.

### Repetitive DNA — the forensic goldmine

| Class | Description | Forensic use |
|---|---|---|
| **Satellite DNA** | Very large tandem arrays, at centromeres | Chromosome identification |
| **Minisatellites / VNTRs** (10–100 bp repeat units) | Variable Number Tandem Repeats | The basis of **Jeffreys' original DNA fingerprinting (RFLP)** |
| **Microsatellites / STRs** (2–6 bp repeat units) | **Short Tandem Repeats** — highly polymorphic in repeat number | **The basis of all modern DNA profiling** (CODIS core loci; Y-STRs for male lineage) |
| **SNPs** | Single nucleotide polymorphisms | Ancestry, phenotype prediction, degraded samples |
| **Interspersed repeats** | SINEs (Alu), LINEs | Genome evolution studies |

**Mitochondrial DNA (mtDNA):** circular, ~16.6 kb, **maternally inherited**, present in
**hundreds to thousands of copies per cell**, with a hypervariable **control region (D-loop, HVI
and HVII)**. Because of its copy number it survives in **degraded material, shed hair shafts and
old bone**, where nuclear DNA fails — but it identifies a **maternal lineage**, not an individual.

---

## 2. Structure and Functions of Nucleic Acids

### 2.1 Chemical structure

A **nucleotide** = **pentose sugar + nitrogenous base + phosphate group**.
(A **nucleoside** lacks the phosphate.)

**Bases:** **purines** — adenine (A) and guanine (G), double-ring;
**pyrimidines** — cytosine (C), thymine (T, DNA only) and uracil (U, RNA only), single-ring.

Nucleotides are joined by **3′–5′ phosphodiester bonds** to form a strand with a 5′ phosphate end
and a 3′ hydroxyl end.

### 2.2 The Watson–Crick double helix (1953)

Built on **Chargaff's rules** (A = T and G = C; A + G = T + C) and **Rosalind Franklin's** X-ray
diffraction photograph 51.

- Two **antiparallel** strands (5′→3′ and 3′→5′) wound in a **right-handed** double helix.
- Sugar–phosphate backbone outside, bases stacked inside.
- **Complementary base pairing by hydrogen bonds: A=T (2 H-bonds), G≡C (3 H-bonds)** — which is
  why GC-rich DNA has a higher melting temperature.
- **B-DNA** (the physiological form): 10 base pairs per turn, pitch 34 Å, diameter 20 Å; major and
  minor grooves. (**A-DNA** is dehydrated and right-handed; **Z-DNA** is left-handed.)

### 2.3 Functions

- **Storage** of genetic information in the base sequence.
- **Replication** — semi-conservative (proved by **Meselson and Stahl, 1958**, using ¹⁵N and
  caesium chloride density-gradient centrifugation), giving each daughter cell an identical copy.
- **Expression** — the **central dogma**: DNA → (transcription) → RNA → (translation) → protein,
  with reverse transcription as the retroviral exception.
- **Mutation and variation** — the source of the polymorphism forensic science measures.

**Types of RNA:** **mRNA** (carries the message; forensic interest in **mRNA body-fluid
identification**, which can distinguish blood from saliva, semen and menstrual blood), **tRNA**
(adaptor), **rRNA** (ribosome structure), and regulatory RNAs (miRNA, siRNA).

### 2.4 Properties exploited in the laboratory

**Denaturation** (strand separation by heat or alkali; the **melting temperature Tm** depends on GC
content and length) and **renaturation/hybridisation** — the basis of **PCR**, Southern blotting
and probe-based methods. **Absorbance at 260 nm** is used to quantify DNA, with the **A260/A280
ratio ≈ 1.8** indicating purity.

---

## 3. The Classical Experiments — DNA is the Genetic Material

### 3.1 Griffith's transformation experiment (1928)

Frederick Griffith worked with *Streptococcus pneumoniae* in mice:

| Strain injected | Result |
|---|---|
| **Live R (rough, non-virulent)** | Mouse **lives** |
| **Live S (smooth, virulent — has a polysaccharide capsule)** | Mouse **dies** |
| **Heat-killed S** | Mouse **lives** |
| **Heat-killed S + live R** | **Mouse DIES** — and **live S bacteria are recovered from the dead mouse** |

**Conclusion.** Something from the heat-killed S cells had **transformed** the harmless R strain
into the virulent S strain, and the change was **heritable**. Griffith called it the
**"transforming principle"** — he did not identify it.

### 3.2 Avery, MacLeod and McCarty (1944)

Purified the transforming principle and tested it by selective destruction:

- Treatment with **protease** → transformation still occurred (so it is not protein).
- Treatment with **RNase** → transformation still occurred (so it is not RNA).
- Treatment with **DNase** → **transformation abolished**.

**Conclusion: DNA is the transforming principle** — the genetic material. The result was resisted
at the time because proteins were thought too complex to be replaced by a "boring" four-letter
molecule.

### 3.3 Hershey and Chase (1952) — the blender experiment

Bacteriophage T2 was grown in two batches: one labelled with **³²P** (which labels **DNA**, since
protein contains no phosphorus) and one with **³⁵S** (which labels **protein**, since DNA contains
no sulphur). Phages were allowed to infect *E. coli*, and the empty phage coats were then sheared
off in a **blender** and separated by centrifugation.

- **³²P (DNA)** was found **inside the bacterial cells** and passed to progeny phage.
- **³⁵S (protein)** remained **outside**, in the discarded coats.

**Conclusion:** DNA, not protein, enters the cell and directs the production of new virus —
conclusive confirmation that **DNA is the genetic material**.

*(Complete the sequence in an answer: Griffith 1928 → Avery et al. 1944 → Hershey–Chase 1952 →
Watson & Crick 1953 → Meselson & Stahl 1958.)*

---

## 4. Mendelian Inheritance and Its Extensions

### 4.1 Mendel's laws

**Gregor Mendel** (1866), working on *Pisum sativum* with seven contrasting characters:

1. **Law of Dominance** — in a heterozygote, only the dominant allele is expressed.
2. **Law of Segregation** ("law of purity of gametes") — the two alleles of a gene **separate**
   during gamete formation, each gamete receiving only one. *(Monohybrid cross: F₂ phenotypic
   ratio **3 : 1**, genotypic ratio **1 : 2 : 1**.)*
3. **Law of Independent Assortment** — alleles of different genes assort independently, **provided
   they are on different chromosomes**. *(Dihybrid cross: F₂ ratio **9 : 3 : 3 : 1**.)*

**A test cross** (F₁ × homozygous recessive) reveals the unknown genotype: a **1 : 1** ratio
indicates a heterozygote, uniform offspring a homozygote.

### 4.2 Extensions and deviations from simple dominance

| Phenomenon | Description | Example | Modified F₂ ratio |
|---|---|---|---|
| **Incomplete dominance** | Heterozygote is **intermediate** | *Mirabilis jalapa* (4 o'clock) red × white → pink | **1 : 2 : 1** |
| **Codominance** | **Both** alleles fully expressed | **Human ABO blood group: I^A I^B → group AB**; MN blood group | 1 : 2 : 1 |
| **Multiple alleles** | More than two alleles in the population | **ABO system: I^A, I^B, i** | — |
| **Lethal alleles** | One genotype dies | Yellow coat in mice (A^Y A^Y lethal) | **2 : 1** |
| **Pleiotropy** | One gene → many phenotypic effects | Sickle-cell anaemia; phenylketonuria | — |
| **Polygenic (quantitative) inheritance** | Many genes with additive effect | **Skin colour, height, intelligence** | Continuous variation, bell curve |
| **Epistasis** | One gene masks another gene | **Bombay phenotype (hh)** masks ABO expression | 9:3:4, 12:3:1, 9:7, 13:3 |
| **Complementary genes** | Two genes needed for one phenotype | Flower colour in sweet pea | **9 : 7** |
| **Penetrance and expressivity** | Proportion showing the trait; degree of expression | Polydactyly (incomplete penetrance) | — |

**The ABO system — worked in full, because it is the forensic favourite**

| Genotype | Phenotype (blood group) | Antigen on RBC | Antibody in serum |
|---|---|---|---|
| I^A I^A, I^A i | **A** | A | anti-B |
| I^B I^B, I^B i | **B** | B | anti-A |
| **I^A I^B** | **AB** (codominance) | A and B | none |
| **ii** | **O** | none (H substance only) | anti-A and anti-B |

*Forensic use:* ABO grouping of a bloodstain gives **class** information and can **exclude** a
suspect or a putative father, but never individualise. The **Bombay phenotype (hh)**, first
described in Mumbai, cannot make the H precursor and so types as O regardless of ABO genotype — a
classic trap in paternity questions.

> ### Worked problem
> A man of blood group **AB** marries a woman of group **O**. What groups can their children be?
> Man = I^A I^B; woman = ii. Gametes: I^A or I^B × i.
> Children: **I^A i (group A)** and **I^B i (group B)**, in a 1 : 1 ratio.
> **Neither AB nor O children are possible** — which is exactly the kind of exclusion a court asks
> for.

---

## 5. Pedigree Analysis

A **pedigree** is a diagram of a family's phenotypes across generations, used to deduce the mode of
inheritance.

**Standard symbols:** □ male, ○ female, ◇ unspecified sex; **shaded** = affected;
horizontal line = mating; vertical line = descent; double horizontal line = consanguineous mating;
diagonal line through a symbol = deceased; a dot in the centre = **carrier**; arrow = **proband**
(the first affected individual identified). Generations are numbered in Roman numerals, individuals
in Arabic numerals.

### The five patterns — learn the diagnostic rules

| Pattern | Key features |
|---|---|
| **Autosomal dominant** | Appears in **every generation** (vertical transmission); affected individuals usually have an affected parent; **male : female equal**; **male-to-male transmission occurs**; unaffected persons do not transmit. *Examples:* Huntington's disease, achondroplasia, polydactyly, Marfan syndrome |
| **Autosomal recessive** | Often **skips generations** (horizontal — affected siblings with unaffected parents); **male : female equal**; **consanguinity increases risk**; both parents are carriers (¼ risk per child). *Examples:* cystic fibrosis, sickle-cell anaemia, thalassaemia, albinism, PKU |
| **X-linked recessive** | **Far more males affected**; **never male-to-male transmission**; an affected male's daughters are all **carriers**; carrier mother → 50 % of sons affected; often skips generations through carrier females. *Examples:* **haemophilia A, red-green colour blindness**, Duchenne muscular dystrophy, G6PD deficiency |
| **X-linked dominant** | **More females affected** (roughly twice as many); **no male-to-male transmission**; an **affected father transmits to ALL his daughters and none of his sons**. *Examples:* vitamin D-resistant rickets, Rett syndrome |
| **Y-linked (holandric)** | **Only males** affected; transmitted **father to all sons**; *Example:* hairy pinna, Y-linked infertility |
| **Mitochondrial** | **Maternal transmission only**; affected mother → **all** children affected; affected father → **no** children affected. *Examples:* LHON, MERRF |

**Forensic relevance:** pedigree logic is the basis of **paternity and kinship testing** and of
**disaster victim identification** (DVI) by reference to relatives; **Y-STRs** follow the paternal
line (all males in a paternal lineage share a haplotype); **mtDNA** follows the maternal line (used
to identify the remains of the **Romanov family** and of missing persons through a maternal
relative).

---

## 6. Sex-Linked Inheritance

**Sex determination in humans:** the **XX/XY** system; the male is heterogametic. The **SRY gene**
on the short arm of the Y triggers testis development. *(Other systems: ZZ/ZW in birds, XX/XO in
grasshoppers, haplodiploidy in bees.)*

The X chromosome carries **over 1000 genes**; the Y carries very few. **Pseudoautosomal regions**
at the tips of X and Y pair and recombine during meiosis.

**Hemizygosity** — a male has only **one** X, so a single recessive allele on it is **expressed**;
there is no second allele to mask it. This is why X-linked recessive disorders are so much more
common in males.

**Classic crosses to be able to work**

> Carrier mother (X^H X^h) × normal father (X^H Y)
> Offspring: X^H X^H (normal daughter), X^H X^h (**carrier daughter**), X^H Y (normal son),
> **X^h Y (affected son)** → **50 % of sons affected, 50 % of daughters carriers.**

> Haemophilic father (X^h Y) × normal mother (X^H X^H)
> Offspring: **all daughters carriers**, **all sons normal** → the disease appears to "skip",
> re-emerging in the grandsons.

**Sex-linked vs related terms:** **sex-limited** traits (expressed in only one sex, e.g. milk
yield, beard growth) and **sex-influenced** traits (dominant in one sex, recessive in the other,
e.g. pattern baldness) — a distinction often asked.

**Barr body** — the inactivated X chromosome in female somatic cells (**Lyon hypothesis**;
inactivation is random, early and permanent, making females mosaics). **Number of Barr bodies =
number of X chromosomes − 1.** Historically used for sex determination from tissue and hair root
sheaths, and in sport sex testing; now replaced by **amelogenin** typing.

---

## 7. Linkage and Crossing Over

**Linkage** — genes located on the **same chromosome** tend to be inherited **together**, violating
independent assortment. Discovered by **Bateson and Punnett** (sweet pea) and analysed by
**T. H. Morgan** in *Drosophila*.

- **Complete linkage** — no recombinants (rare; occurs in male *Drosophila*).
- **Incomplete linkage** — parental types predominate, but **recombinants appear** through crossing
  over.

**Crossing over** — the reciprocal exchange of segments between **non-sister chromatids of
homologous chromosomes** during **pachytene of prophase I** of meiosis, visible as a **chiasma**.
It is the principal source of genetic recombination.

**Recombination frequency and map distance**

```
                              Number of recombinant offspring
Recombination frequency  =  ────────────────────────────────────  × 100
                              Total number of offspring

1 % recombination  =  1 map unit  =  1 centiMorgan (cM)
```

The **maximum observable recombination frequency is 50 %**, which is indistinguishable from
independent assortment — so genes more than 50 cM apart appear unlinked even though they are on the
same chromosome.

**Linkage maps** are constructed from **two-point and three-point test crosses**; in a three-point
cross the **double crossover** class is the rarest, and comparing it with the parental class
identifies the **gene in the middle**.

**Interference** — one crossover reduces the likelihood of another nearby.
**Coefficient of coincidence** = observed double crossovers ÷ expected double crossovers;
**interference = 1 − coefficient of coincidence**.

> ### Worked problem
> In a test cross of 1000 offspring, 440 + 460 are parental types and 55 + 45 are recombinants.
> RF = (55 + 45)/1000 × 100 = **10 %** → the two genes are **10 cM apart**.

**Forensic relevance:** STR loci used in DNA profiling are deliberately chosen to be **unlinked**
(on different chromosomes, or far apart on the same one) so that the **product rule** may be
applied to multiply their frequencies. Conversely, **Y-STRs are completely linked** on the
non-recombining region of the Y and must be treated as a **single haplotype** — their frequencies
cannot be multiplied, which is why Y-STR evidence is much weaker than autosomal STR evidence.

---

## 8. Cytoplasmic Inheritance and Maternal Effects

### 8.1 Cytoplasmic (extranuclear) inheritance

Genes located in **mitochondria** and **chloroplasts**, transmitted through the cytoplasm — which,
in most animals, comes almost entirely from the **egg**.

**Characteristics:** **uniparental (maternal) transmission**; reciprocal crosses give **different**
results (the classic diagnostic test); non-Mendelian ratios; not mappable to nuclear linkage groups;
and **heteroplasmy** (a mixture of mitochondrial genotypes in one individual) with **replicative
segregation** between cells and generations.

**Examples:** variegation in *Mirabilis jalapa* (Correns, 1909); the *poky* mutant of *Neurospora*;
petite mutants in yeast; **human mitochondrial diseases** — LHON (Leber's hereditary optic
neuropathy), MERRF, MELAS.

**Forensic significance of maternal inheritance:** every individual in a maternal line shares the
same mtDNA sequence, so **mtDNA cannot distinguish maternal relatives** — but that is exactly what
makes it useful for identifying remains by comparison with a living maternal relative, and for
hairs, bones and old, degraded samples. Note **heteroplasmy** as an interpretation issue: a single
base difference between a questioned and a reference sample does not necessarily exclude.

### 8.2 Maternal effects

Distinct from cytoplasmic inheritance: the phenotype of the offspring is determined by the
**mother's nuclear genotype**, acting through the products she deposits in the egg — so the
offspring's phenotype reflects the **mother's genotype**, not its own, and the pattern lags one
generation.

**Classic example:** **shell coiling in the snail *Limnaea peregra*** — dextral (D) is dominant to
sinistral (d), but the direction of coiling of an individual is determined by the genotype of its
**mother**. Another example is pigmentation of *Ephestia* larvae.

---

## 9. Cytogenetics — Karyotyping

**Karyotype** — the complete set of chromosomes of a cell, arranged in order of decreasing size and
centromere position. **Human: 2n = 46** (44 autosomes + XX or XY). **Idiogram** — the diagrammatic
representation of a karyotype.

### 9.1 Procedure

1. **Culture** — peripheral blood lymphocytes cultured in medium with **phytohaemagglutinin (PHA)**
   to stimulate mitosis; incubated 72 hours. *(Amniocytes, chorionic villi, bone marrow, skin
   fibroblasts and, in forensic contexts, tissue from a body may be used.)*
2. **Arrest at metaphase** — **colchicine or colcemid** is added, which disrupts the spindle and
   arrests cells in **metaphase**, when the chromosomes are maximally condensed and visible.
3. **Hypotonic treatment** — 0.075 M KCl swells the cells so the chromosomes spread apart.
4. **Fixation** — Carnoy's fixative (**3 : 1 methanol : glacial acetic acid**), repeated.
5. **Slide preparation** — cell suspension dropped from a height onto a chilled slide to burst the
   cells and spread the chromosomes; air-dried.
6. **Banding and staining** (below).
7. **Microscopy, imaging and arrangement** into the karyogram — chromosomes are counted, paired and
   arranged into **groups A–G** by size and centromere position; automated karyotyping systems now
   do this.

### 9.2 Banding techniques

| Band | Method | Result |
|---|---|---|
| **G-banding (Giemsa)** | Trypsin digestion then Giemsa | **The routine method** — dark bands are AT-rich, late-replicating heterochromatin |
| **Q-banding** | Quinacrine mustard, fluorescence | Bright bands correspond to G-dark bands; the **Y chromosome fluoresces brilliantly** ("F body") — historically used for sex determination |
| **R-banding** | Heat denaturation then Giemsa | The **reverse** of G-banding; good for telomeres |
| **C-banding** | Barium hydroxide then Giemsa | **Constitutive heterochromatin at centromeres** |
| **NOR staining** | Silver | Nucleolar organiser regions of acrocentric chromosomes |
| **FISH** | Fluorescent DNA probes | Locates specific sequences; detects microdeletions; **spectral karyotyping (SKY)** paints each chromosome a different colour |

**Nomenclature (ISCN):** chromosome number, then sex chromosomes, then abnormality —
e.g. **47,XY,+21** (Down syndrome), **45,X** (Turner), **47,XXY** (Klinefelter),
**46,XY,t(9;22)** (Philadelphia translocation). **p** = short arm (*petit*), **q** = long arm.

---

## 10. Chromosomal Abnormalities

### 10.1 Numerical abnormalities

**Aneuploidy** — gain or loss of individual chromosomes, usually caused by **non-disjunction**
(failure of homologues or sister chromatids to separate) in meiosis; risk rises steeply with
**maternal age**.

| Condition | Karyotype | Features |
|---|---|---|
| **Down syndrome (trisomy 21)** | **47,XX/XY,+21** | Intellectual disability, characteristic facies, epicanthic folds, **single palmar (simian) crease**, congenital heart defects; **dermatoglyphics show increased ulnar loops and a distal axial triradius** — the link to fingerprint science |
| **Edwards syndrome** | **47,+18** | Severe malformation; most die in infancy |
| **Patau syndrome** | **47,+13** | Cleft lip/palate, polydactyly; usually lethal early |
| **Turner syndrome** | **45,X** (monosomy X) | Female, short stature, webbed neck, streak ovaries, sterile; **no Barr body** |
| **Klinefelter syndrome** | **47,XXY** | Male, tall, small testes, gynaecomastia, infertile; **one Barr body present in a male** |
| **XYY ("super male")** | **47,XYY** | Tall; the claimed link with criminality is **not supported** by evidence — an important point in a forensic course |
| **Triple X** | **47,XXX** | Usually near-normal phenotype |

**Euploidy changes:** **polyploidy** (3n triploidy, 4n tetraploidy) — lethal in humans, common and
agriculturally important in plants.

### 10.2 Structural abnormalities

Arise from chromosome breakage and incorrect repair (spontaneous, or induced by radiation and
chemicals):

- **Deletion** — loss of a segment. *Cri-du-chat syndrome*, **46,XX,del(5p)** — the characteristic
  cat-like cry.
- **Duplication** — a segment repeated. *Charcot-Marie-Tooth 1A*.
- **Inversion** — a segment reversed; **paracentric** (not including the centromere) or
  **pericentric** (including it). Usually harmless to the carrier but produces unbalanced gametes.
- **Translocation** — exchange between **non-homologous** chromosomes. **Reciprocal** — e.g. the
  **Philadelphia chromosome t(9;22)** in chronic myeloid leukaemia; **Robertsonian** — fusion of
  two acrocentrics, e.g. **t(14;21)** causing familial Down syndrome.
- **Isochromosome, ring chromosome**, and **fragile sites** — **Fragile X syndrome** (FMR1 CGG
  repeat expansion) is the commonest inherited cause of intellectual disability.

**Trinucleotide repeat expansion disorders** — Huntington's (CAG), fragile X (CGG), myotonic
dystrophy (CTG) — show **anticipation** (earlier onset and greater severity in successive
generations).

### 10.3 Forensic and medico-legal relevance

Karyotyping and cytogenetics arise in forensic practice for **sex determination** from tissue where
DNA typing is unavailable; in **disputed sex and gender** cases; in **paternity and pregnancy**
disputes; in **radiation exposure assessment** (dicentric chromosome assay — the biological
dosimeter after a radiological incident); in establishing **congenital abnormality** in
medico-legal claims; and in **prenatal diagnosis** relevant to the **Medical Termination of
Pregnancy Act** and the **PCPNDT Act, 1994**, which prohibits prenatal sex determination — a legal
point worth citing.

---

## Quick Revision Summary

- **Genome:** 3.2 Gb, 46 chromosomes, ~1–2 % coding; packaging DNA → nucleosome → solenoid →
  chromatid. **STRs (2–6 bp repeats)** are the forensic workhorse; **mtDNA** is maternal, 16,569 bp,
  high copy number, survives degradation.
- **DNA:** antiparallel double helix, **A=T (2 H-bonds), G≡C (3)**, B-form 10 bp/turn.
- **Griffith (1928)** transforming principle → **Avery et al. (1944)** DNA is it (DNase abolishes
  transformation) → **Hershey–Chase (1952)** ³²P enters, ³⁵S does not → **Watson & Crick (1953)** →
  **Meselson & Stahl (1958)** semi-conservative.
- **Mendel:** dominance, segregation (**3:1**), independent assortment (**9:3:3:1**); test cross
  1:1. Extensions: incomplete dominance and codominance (**1:2:1**), multiple alleles (**ABO**),
  lethal (2:1), epistasis (**Bombay phenotype hh**), polygenic, pleiotropy.
- **Pedigree:** autosomal dominant = every generation + male-to-male; autosomal recessive = skips,
  consanguinity; **X-linked recessive = mostly males, never father→son**; X-linked dominant =
  affected father → **all daughters**; mitochondrial = **mother → all children**.
- **Barr bodies = number of X chromosomes − 1.** Turner 45,X = none; Klinefelter 47,XXY = one.
- **Linkage:** RF = recombinants/total × 100; **1 % = 1 cM**; **maximum 50 %**. Crossing over at
  **pachytene**, seen as a **chiasma**. Forensic STRs are chosen **unlinked** so the **product
  rule** applies; **Y-STRs are a single haplotype** and cannot be multiplied.
- **Cytoplasmic inheritance:** maternal, reciprocal crosses differ, heteroplasmy. **Maternal effect:**
  offspring phenotype set by the **mother's genotype** (*Limnaea* shell coiling).
- **Karyotyping:** PHA culture → **colchicine (metaphase arrest)** → hypotonic KCl → Carnoy's
  fixative (3:1 methanol:acetic acid) → drop on slide → **G-banding**.
- **Abnormalities:** trisomy 21 (Down, with the simian crease and increased ulnar loops), 45,X
  (Turner), 47,XXY (Klinefelter), **t(9;22) Philadelphia**, cri-du-chat del(5p). **XYY has no
  established link to criminality.**

## Key Terms

| Term | Meaning |
|---|---|
| STR | Short tandem repeat — the basis of DNA profiling |
| VNTR / minisatellite | Variable number tandem repeat used in RFLP fingerprinting |
| Heteroplasmy | Presence of more than one mtDNA sequence in an individual |
| Transformation | Uptake of external DNA changing a cell's phenotype |
| Codominance | Both alleles fully expressed in the heterozygote |
| Epistasis | One gene masking the expression of another gene |
| Hemizygous | Having only one copy of a gene (males for X-linked genes) |
| Barr body | Inactivated X chromosome in a female somatic cell |
| Chiasma | Visible point of crossing over between non-sister chromatids |
| Centimorgan (cM) | Map unit equal to 1 % recombination frequency |
| Non-disjunction | Failure of chromosomes to separate in meiosis |
| Robertsonian translocation | Fusion of two acrocentric chromosomes |
| Anticipation | Earlier, more severe onset in successive generations |
| Proband | The individual through whom a family is ascertained |
