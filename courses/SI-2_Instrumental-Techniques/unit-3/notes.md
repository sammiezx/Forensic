# FSMS SI-2 &middot; Unit-III: Chromatography and Hyphenated Techniques

**Teaching Hours:** 15

> **Note on overlap:** the syllabus deliberately repeats the chromatography introduction from
> Unit II and then extends it to the **hyphenated techniques** — GC-MS, GC-HS, LC-MS and
> LC-MS/MS. Treat Unit II as the survey and this unit as the depth: theory of separation in full,
> then each coupled technique as *interface → advantages → forensic casework*. The hyphenated
> techniques are where the marks are.

---

## Syllabus Coverage Checklist

- [ ] Theory of separation techniques (revisited in depth)
- [ ] Types of chromatography and forensic applications
- [ ] Thin layer chromatography
- [ ] High Performance Liquid Chromatography
- [ ] Gas Chromatography
- [ ] GC-MS
- [ ] GC-HS (headspace)
- [ ] LC-MS
- [ ] LC-MS/MS

---

## 1. Theory of Separation — In Depth

### 1.1 The basis of all chromatography

Separation occurs because solutes distribute themselves differently between two immiscible
phases. At equilibrium, for each solute:

```
        C_S      concentration in the stationary phase
K  =  ─────  =  ────────────────────────────────────────
        C_M      concentration in the mobile phase
```

Two solutes can only be separated if **K₁ ≠ K₂**. A solute spends a fraction of its time in the
mobile phase and only moves during that time — hence a larger K means slower migration and a
longer retention time.

### 1.2 The three governing quantities

**Retention factor (capacity factor)**

```
        t_R − t_M           K V_S
k  =  ────────────  =  ─────────        V_S/V_M = phase ratio
           t_M              V_M
```

Practical target: **k between 2 and 10**. Below 1 the peak elutes too close to the void volume;
above 20 the run is long and the peak broad.

**Selectivity (separation factor)**

```
        k₂      K₂
α  =  ────  =  ────        (α > 1 by convention; α = 1 means no separation)
        k₁      K₁
```

α is changed by chemistry — a different stationary phase, mobile phase composition, pH or
temperature.

**Efficiency**

```
                ⎛ t_R ⎞²              ⎛  t_R  ⎞²                L
N  =  16  ⎜ ───── ⎟   =  5.54 ⎜ ───── ⎟          H  =  ───
                ⎝  W  ⎠              ⎝ W₁ ⁄ ₂ ⎠                N
```

(W = baseline width from tangents; W₁⁄₂ = width at half height.) Efficiency is changed by
physics — column length, particle size, flow rate, film thickness.

**The master resolution equation** — the one worth memorising, because it shows the three
independent handles on a separation:

```
          √N     ⎛ α − 1 ⎞     ⎛   k₂   ⎞
R_s  =  ─────  ·  ⎜ ───── ⎟  ·  ⎜ ────── ⎟
           4      ⎝   α   ⎠     ⎝ 1 + k₂ ⎠

        efficiency   selectivity    retention
```

Doubling resolution by efficiency alone requires **four times the column length**; adjusting
selectivity is far cheaper. **R_s ≥ 1.5 = baseline resolution.**

### 1.3 The van Deemter equation and band broadening

```
H  =  A  +  B/u  +  C·u
```

| Term | Name | Cause | How to reduce it |
|---|---|---|---|
| **A** | Eddy diffusion / multipath | Different flow paths through the packing | Small, uniform, well-packed particles; **zero in an open capillary column** |
| **B/u** | Longitudinal (molecular) diffusion | Solute diffusing along the column axis | Higher flow rate; matters most in GC (gases diffuse fast) |
| **C·u** | Resistance to mass transfer | Finite time to equilibrate between phases | Thin films, small particles, lower flow rate |

Plotting H against linear velocity gives a curve with a **minimum = optimum flow rate**.
Because the B term is small in HPLC (liquids diffuse slowly), the HPLC curve is flat on the
right — the practical reason UHPLC can run fast without losing much efficiency.

**Other sources of broadening:** extra-column volume (tubing, detector cell), slow injection,
column overload, and unwanted secondary interactions (silanol tailing — corrected by end-capping
or by adding a competing base).

**Peak asymmetry:** *tailing* (asymmetry > 1.2) from adsorptive sites or dead volume;
*fronting* from column overload.

### 1.4 Qualitative and quantitative analysis

- **Qualitative** — comparison of **retention time** (or R_f) with an authentic standard run
  under identical conditions; strengthened by co-chromatography (spiking) and by a
  spectral detector. Retention time alone is **never** confirmatory — hence hyphenation.
- **Quantitative** — peak **area** (preferred) or height:
  - **External standard** — calibration curve of area against concentration.
  - **Internal standard** — a compound similar to the analyte but absent from the sample
    (ideally a **deuterated analogue** in MS work) added at a constant amount; corrects for
    injection and extraction losses. **The method of choice in forensic toxicology.**
  - **Standard addition** — used when the matrix is complex and cannot be reproduced.

---

## 2. Types of Chromatography and Their Forensic Applications

| Type | Mechanism | Forensic application |
|---|---|---|
| **Adsorption (LSC)** | Competition for active sites on a solid | TLC of inks, drugs, dyes |
| **Partition (LLC)** | Dissolution in a liquid film | Paper chromatography; GLC |
| **Ion exchange** | Electrostatic attraction to charged groups | Explosive ions (nitrate, chlorate, perchlorate), inorganic anions in post-blast residue, amino acids |
| **Size exclusion / gel permeation** | Sieving by molecular size | Polymers, plastics, adhesives, protein sizing |
| **Affinity** | Specific biological binding | Purification of antibodies/antigens; immunoaffinity clean-up before LC-MS |
| **Chiral** | Differential interaction of enantiomers | Distinguishing **d- and l-methamphetamine** (which differ in legal and pharmacological status); ephedrine |
| **Supercritical fluid (SFC)** | Supercritical CO₂ mobile phase | Thermolabile compounds; explosives; fast chiral separations |
| **Capillary electrophoresis (CE)** | Migration in an electric field | **DNA fragment sizing/STR typing**, inks, explosives ions, drugs |
| **Paper** | Partition on cellulose | Historical; still used for simple ink and dye work |
| **Pyrolysis-GC** | Thermal fragmentation then GC | Paints, fibres, polymers, adhesives, rubber |

---

## 3. TLC, GC and HPLC — the essentials carried forward

*(Full treatment in Unit II; the compressed revision version is here.)*

- **TLC** — silica gel G on a plate, mobile phase rises by capillary action, **R_f = solute
  distance ÷ solvent front distance**, standards run on the same plate; visualised by UV, iodine,
  ninhydrin or Dragendorff. Cheap, parallel, ideal for screening drugs and comparing inks.
  **HPTLC** with a densitometer makes it quantitative.
- **GC** — vaporised sample, inert carrier gas, capillary column in a programmed oven; FID for
  general organics, ECD for halogens and explosives, NPD for nitrogenous drugs, MS for
  confirmation. Requires **volatile, thermally stable** analytes.
- **HPLC** — high-pressure pump, C18 reversed-phase column, isocratic or gradient elution,
  UV/PDA/fluorescence/MS detection. Handles **non-volatile and thermolabile** analytes.

---

## 4. Hyphenated Techniques — The Concept

A **hyphenated technique** couples a **separation** technique to a **spectroscopic** (identification)
technique through an interface, combining the strengths of both:

```
   Separation                Interface              Identification
   (resolves the mixture)   (transfers, removes    (identifies each
                             mobile phase)          component)
```

**Why they matter forensically:** retention time alone can be coincidental, and a spectrum of an
impure mixture is uninterpretable. Together they satisfy the requirement of most courts and
accreditation bodies for **two independent, orthogonal identification criteria**. In drug and
toxicology casework, a result is generally reported as confirmed only when a chromatographic
retention time **and** a mass spectrum both match a reference standard.

---

## 5. GC-MS

**The single most important instrument in forensic chemistry and toxicology.**

### 5.1 Principle and interface

The GC separates the mixture in time; the effluent passes into the ion source of the mass
spectrometer, which records a full mass spectrum every fraction of a second. Each peak in the
chromatogram therefore carries a spectrum.

**The interface problem:** the MS operates at 10⁻⁵–10⁻⁶ torr while the GC delivers gas at
atmospheric pressure. With modern **capillary columns** the flow (1–2 mL min⁻¹) is small enough
to be pumped away directly — the column end is simply inserted into the ion source through a
heated **transfer line** (250–300 °C, to prevent condensation). Packed columns required a
**jet separator** to enrich the analyte and remove carrier gas.

### 5.2 Data output

- **TIC — total ion chromatogram:** sum of all ion intensities against time; looks like a normal
  chromatogram.
- **Mass spectrum** at any retention time, searched against libraries (**NIST**, Wiley, SWGDRUG,
  Cayman) with a match/reverse-match score.
- **EIC/XIC — extracted ion chromatogram:** the trace of one selected m/z, which pulls an analyte
  out of a noisy baseline.
- **SIM — selected ion monitoring:** the quadrupole monitors only 3–4 diagnostic ions, raising
  sensitivity by 10–100× for quantitation (at the cost of the full spectrum).

### 5.3 Advantages and limitations

**Advantages:** confirmatory identification from the fragmentation pattern; very high sensitivity
(ng or below); library searchable; quantitation with a deuterated internal standard; widely
accepted in court.

**Limitations:** analyte must be volatile and thermally stable — polar drugs and metabolites need
**derivatisation** (silylation with BSTFA, acylation, methylation) to increase volatility;
non-volatile and high-molecular-weight compounds require LC-MS instead; and the technique
destroys the sample.

### 5.4 Forensic applications

Identification of **narcotics and psychotropic substances** (the NDPS confirmatory method);
**toxicology** — drugs, poisons and metabolites in blood, urine and viscera; **ignitable liquid
residues** in fire debris; **explosives** and post-blast residues; **doping control**; **volatile
organic poisons** (methanol, ethylene glycol); **pyrolysis-GC-MS** of paints, fibres, adhesives
and polymers.

---

## 6. GC-HS (Headspace Gas Chromatography)

**Principle.** Instead of injecting the sample itself, the **vapour in equilibrium above** the
sample in a sealed vial is injected. Volatile analytes partition into the headspace according to
Henry's law; the non-volatile matrix — blood, tissue, soil, debris — never enters the column.

```
  Sealed vial     →   Thermostatted     →   Headspace      →   GC column   →  Detector
  (sample +           equilibration          gas sampled        (separation)    (FID/MS)
   internal std)      40–80 °C, 10–30 min    by syringe/loop
```

### 6.1 Modes

- **Static headspace** — a single sample of the equilibrated vapour. Simple and reproducible; the
  standard for **blood alcohol**.
- **Dynamic headspace / purge-and-trap** — inert gas continuously sweeps volatiles onto an
  adsorbent trap, which is then thermally desorbed. Much more sensitive; used for trace volatiles.
- **SPME (solid phase micro-extraction)** — a coated fused-silica fibre is exposed to the
  headspace, adsorbs analytes, and is then desorbed in the hot injector. Solvent-free, very
  sensitive, and now the standard for **fire debris** and for volatiles in decomposed remains.

### 6.2 Why it is the method of choice for blood alcohol

- No sample clean-up: the protein-rich matrix stays in the vial, so the column is not fouled.
- Excellent reproducibility with an internal standard (**n-propanol** or *tert*-butanol).
- **Dual-column confirmation** (two columns of differing polarity) plus FID gives the specificity
  courts require; volatiles such as acetone, methanol and isopropanol are resolved from ethanol,
  which excludes the common defence of "ketosis/diabetes".
- Conditions to state: 1:10 dilution in saturated NaCl or aqueous internal standard,
  equilibration at ~60 °C for 15–20 min, GC-FID.

**Other applications:** volatile poisons and solvent abuse (toluene, chloroform, petrol
sniffing); **ignitable liquid residues** in arson debris; residual solvents in seized drugs
(which can indicate the synthetic route and link batches); volatile amines in decomposition.

---

## 7. LC-MS

### 7.1 The interface problem — and its solution

Coupling LC to MS is far harder than GC-MS: the LC delivers ~1 mL min⁻¹ of **liquid**, which
expands to roughly a **litre per minute of vapour** — incompatible with a high vacuum. The
solution is **atmospheric pressure ionisation (API)**, where ionisation happens *outside* the
vacuum and only the ions are drawn in.

| Interface | How it works | Best for |
|---|---|---|
| **ESI — electrospray ionisation** | Eluent sprayed through a charged capillary; charged droplets shrink by solvent evaporation until ions are released into the gas phase | **Polar and ionic** compounds, thermolabile drugs, peptides, proteins; produces [M+H]⁺ / [M−H]⁻ and multiply charged ions |
| **APCI — atmospheric pressure chemical ionisation** | Eluent nebulised and heated; a corona discharge ionises solvent, which ionises analyte | **Less polar, neutral** compounds of moderate polarity; more tolerant of high flow rates |
| **APPI** | Photoionisation by a UV lamp | Non-polar compounds (PAHs, steroids) |

Both ESI and APCI are **soft** — they give an intact molecular species with little fragmentation,
so molecular weight is confirmed, but structural information requires MS/MS.

### 7.2 Advantages over GC-MS

- Handles **non-volatile, polar, thermolabile and high-molecular-weight** analytes with **no
  derivatisation** — glucuronide metabolites, benzodiazepines, LSD, ricin, peptides.
- Minimal sample preparation in many cases; compatible with aqueous biological matrices.
- Wide dynamic range and excellent sensitivity.

**Limitations:** **matrix effects** (ion suppression or enhancement from co-eluting matrix
components) are the central problem, and are compensated by **stable-isotope-labelled internal
standards**; spectra are less transferable between instruments than 70 eV EI, so universal
libraries are less useful.

---

## 8. LC-MS/MS (Tandem Mass Spectrometry)

**Principle.** Two mass analysers in series with a **collision cell** between them.

```
  LC → Ion source → MS1 → Collision cell → MS2 → Detector
       (ESI/APCI)  (select   (CID with       (analyse
                   precursor)  N₂ or Ar)     products)
```

**Triple quadrupole (QqQ)** geometry: Q1 selects the precursor ion, q2 fragments it by
**collision-induced dissociation (CID)**, Q3 analyses the product ions.

### 8.1 Scan modes

| Mode | Q1 | Q3 | Used for |
|---|---|---|---|
| **Product ion scan** | Fixed | Scanning | Structure elucidation; choosing transitions |
| **Precursor ion scan** | Scanning | Fixed | Finding all compounds of a class sharing a fragment |
| **Neutral loss scan** | Scanning | Scanning at an offset | Screening for metabolites (e.g. loss of 176 for glucuronides) |
| **SRM / MRM** | Fixed | Fixed | **Quantitation** — the definitive forensic mode |

**MRM (multiple reaction monitoring)** follows specific **precursor → product transitions**
(e.g. morphine 286 → 165 and 286 → 201). Because both masses must match at the correct retention
time and in the correct **ion ratio**, the selectivity is extremely high and the chemical noise
almost vanishes — giving detection limits in the **pg mL⁻¹** range in blood.

**Identification criteria** normally required: retention time within ±2 % of the standard;
**two MRM transitions**; and the ion ratio within ±20–30 % of the standard.

### 8.2 Forensic applications

The reference technique for modern **forensic toxicology**: drugs of abuse and metabolites in
blood, urine, oral fluid and hair; **drug-facilitated sexual assault** (benzodiazepines, GHB,
zolpidem at very low concentrations, sometimes days later); **new psychoactive substances**;
**doping control** (WADA-accredited laboratories); pesticide and poison confirmation; toxins
(ricin, abrin, aconitine); and **hair analysis** for long-term drug history.

---

## 9. Choosing the Right Technique — an exam-ready decision table

| The sample is… | Use |
|---|---|
| Volatile, thermally stable (alcohols, solvents, accelerants) | **GC-FID / GC-MS**, headspace if the matrix is dirty |
| Volatile in a complex biological matrix (blood alcohol) | **GC-HS-FID** with internal standard |
| Non-volatile, polar or thermolabile (benzodiazepines, LSD, glucuronides) | **LC-MS or LC-MS/MS** |
| Trace-level drug in blood requiring quantitation | **LC-MS/MS in MRM** with a deuterated internal standard |
| Bulk seized powder needing quick screening | **TLC / colour tests**, then **GC-MS or FTIR** for confirmation |
| Explosive — thermally unstable | **HPLC-UV, LC-MS**, or **ion chromatography/CE** for the inorganic ions |
| Ink or dye on a document | **TLC / HPTLC**, then **HPLC or LC-MS** |
| Polymer, paint, fibre | **FTIR** first; **pyrolysis-GC-MS** for the organic composition |
| Ionic post-blast residue (NO₃⁻, ClO₃⁻, ClO₄⁻) | **Ion chromatography** or **capillary electrophoresis** |

---

## Quick Revision Summary

- **R_s = (√N/4) · ((α−1)/α) · (k₂/(1+k₂))** — efficiency, selectivity, retention. Selectivity is
  the cheapest handle; length gives only √ improvement.
- **van Deemter H = A + B/u + Cu** — A is zero for open capillaries; B dominates at low flow,
  C at high flow; the minimum gives the optimum flow rate.
- **k** ideally 2–10; **R_s ≥ 1.5** = baseline resolution.
- Quantitation in forensic work uses an **internal standard**, preferably a **deuterated
  analogue**.
- **Hyphenation** = separation + spectroscopy; supplies the **two independent identification
  criteria** courts expect.
- **GC-MS:** capillary column straight into the ion source via a heated transfer line; TIC, EIC,
  **SIM** for sensitivity; polar analytes need **derivatisation**; the confirmatory method for
  narcotics, arson and toxicology.
- **GC-HS:** vapour above the sample injected; static, dynamic (purge-and-trap) and **SPME**;
  the standard for **blood alcohol** and **fire debris**.
- **LC-MS:** **ESI** for polar/ionic, **APCI** for less polar; soft ionisation gives [M+H]⁺;
  **matrix effects** are the main problem.
- **LC-MS/MS:** triple quadrupole, **CID**, **MRM transitions** with ion-ratio criteria;
  pg mL⁻¹ sensitivity; the reference method in toxicology and doping control.

## Key Terms

| Term | Meaning |
|---|---|
| Hyphenated technique | Separation coupled to a spectroscopic identification method |
| Transfer line | Heated conduit carrying GC effluent into the MS ion source |
| Jet separator | Older GC-MS interface that enriched analyte over carrier gas |
| TIC / EIC | Total ion chromatogram / extracted ion chromatogram |
| SIM | Selected ion monitoring — a few ions monitored for sensitivity |
| Derivatisation | Chemical modification to increase volatility or stability |
| SPME | Solid phase micro-extraction — solvent-free sampling on a coated fibre |
| ESI / APCI | Atmospheric pressure ionisation interfaces for LC-MS |
| CID | Collision-induced dissociation in the collision cell |
| MRM / SRM | Multiple/selected reaction monitoring — precursor→product transitions |
| Matrix effect | Suppression or enhancement of ionisation by co-eluting matrix |
| Ion ratio | Relative abundance of two transitions; must match the standard |
