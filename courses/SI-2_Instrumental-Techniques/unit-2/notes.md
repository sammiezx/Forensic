# FSMS SI-2 &middot; Unit-II: Spectroscopic Techniques

**Teaching Hours:** 15

> **Exam note:** learn every instrument as a five-part answer — **principle → block diagram →
> components → working → forensic applications**. Draw the block diagram; it earns marks on its
> own. The Beer–Lambert law with its deviations, and IR group frequencies, are the two most
> reliable questions in this unit.

---

## Syllabus Coverage Checklist

- [ ] Absorption, emission and transmission spectroscopy
- [ ] UV-Visible spectroscopy: instrumentation and applications
- [ ] Beer-Lambert law and deviations
- [ ] Infrared spectroscopy: molecular vibration
- [ ] Theory of IR absorption; IR basics
- [ ] Basics of mass spectroscopy
- [ ] Introduction to chromatography: theory of separation techniques
- [ ] Types of chromatography and their forensic applications
- [ ] Thin layer chromatography (TLC)
- [ ] High Performance Liquid Chromatography (HPLC)
- [ ] Gas Chromatography (GC)

---

## 1. Absorption, Emission and Transmission Spectroscopy

**Spectroscopy** is the study of the interaction between electromagnetic radiation and matter,
and **spectrometry** its quantitative measurement.

| Type | Process | What is measured | Examples |
|---|---|---|---|
| **Absorption** | Ground state + hν → excited state | Radiation *removed* from the beam | UV-Vis, IR, AAS |
| **Emission** | Excited state → ground state + hν | Radiation *given out*, usually at 90° to the source | Flame photometry, AES, ICP-OES, fluorescence |
| **Transmission** | Radiation passing through unabsorbed | %T = (I/I₀) × 100 | The measured quantity in absorption instruments |
| **Scattering** | Radiation redirected | Intensity and shift | Raman, nephelometry, turbidimetry |

**Relationship between the measured quantities**

```
                I₀                            I
A = log₁₀ ─────  = − log₁₀ T ,        T = ─────
                I                            I₀

A = 2 − log₁₀ (%T)
```

`I₀` = incident intensity, `I` = transmitted intensity. Note that **absorbance is
additive and linear with concentration**, while transmittance is logarithmic — which is why
quantitative work always uses A.

**Atomic vs molecular spectra:** atoms give **sharp line spectra** (only electronic transitions);
molecules give **broad band spectra**, because each electronic level carries a manifold of
vibrational and rotational sub-levels.

---

## 2. The Beer–Lambert Law

**Lambert's law** — the fraction of incident light absorbed is independent of intensity, and each
successive layer of equal thickness absorbs an equal fraction.
**Beer's law** — absorption is proportional to the number of absorbing molecules.

**Combined:**

```
A = ε c l
```

| Symbol | Meaning | Units |
|---|---|---|
| A | Absorbance (optical density) | dimensionless |
| ε | Molar absorptivity (extinction coefficient) — a constant for the substance at a given λ | L mol⁻¹ cm⁻¹ |
| c | Concentration | mol L⁻¹ |
| l | Path length of the cell | cm (usually 1) |

**Conditions for validity:** monochromatic radiation; dilute solutions (< 0.01 M); no chemical
change (association, dissociation, solvation) with concentration; homogeneous, non-scattering
solution; no fluorescence or photochemical reaction.

### Deviations from Beer's law

**Real (fundamental)** — at high concentration (> 0.01 M) solute molecules interact, altering ε;
the refractive index of the solution changes.

**Chemical** — the analyte associates, dissociates or reacts with the solvent; pH-dependent
equilibria (indicators), complex formation, polymerisation.

**Instrumental** —
- **Polychromatic radiation** (finite bandwidth of the monochromator) — the most common cause;
  minimised by working at a λ_max where ε changes slowly with λ.
- **Stray light** — radiation of other wavelengths reaching the detector; causes negative
  deviation at high A.
- **Mismatched cells**, non-parallel beam, detector non-linearity, fluctuating source.

> **The optimum working range is A ≈ 0.2–0.8**, where the relative photometric error is minimum.
> Dilute samples that read above ~1.0.

---

## 3. UV-Visible Spectroscopy

**Principle.** Absorption of UV (200–400 nm) or visible (400–800 nm) radiation promotes valence
electrons between molecular orbitals (σ→σ*, n→σ*, **π→π\***, n→π\*). λ_max and ε are
characteristic of the chromophore; absorbance is proportional to concentration.

### 3.1 Instrumentation — block diagram

```
 Source → Monochromator → Sample cell → Detector → Amplifier → Readout
              (λ select)     (cuvette)   (PMT/photodiode)      (display)
```

| Component | Options and notes |
|---|---|
| **Source** | **Deuterium (D₂) lamp** for UV (190–400 nm); **tungsten–halogen** for visible (350–2500 nm); xenon arc for both |
| **Monochromator** | Entrance slit → collimator → **diffraction grating** (or prism) → focusing mirror → exit slit. Selects a narrow band |
| **Sample cell** | **Quartz/silica cuvettes for UV** (glass absorbs below ~340 nm); glass or plastic acceptable for visible only. Standard path length 1 cm |
| **Detector** | Photomultiplier tube (high sensitivity), photodiode, or a **photodiode array (PDA)** which records the whole spectrum at once |
| **Readout** | Absorbance/transmittance, spectrum, concentration by calibration |

**Single-beam vs double-beam:** a single-beam instrument measures blank and sample sequentially
and is vulnerable to source drift; a **double-beam** instrument splits the beam by a rotating
chopper/mirror into sample and reference paths and continuously ratios them, giving far better
stability — essential for scanning spectra.

### 3.2 Applications in forensic science

- **Quantitative estimation** of drugs and poisons in solution (barbiturates, salicylates,
  paracetamol, alcohol via dichromate, cyanide, nitrite).
- **Screening of dyes and inks** in questioned documents; **microspectrophotometry (MSP)** of
  single fibres and paint layers *in situ* under a microscope — a key comparison technique.
- **Blood** — haemoglobin derivatives have diagnostic Soret bands (oxyhaemoglobin 415, 542,
  577 nm; carboxyhaemoglobin 419, 538, 570 nm; methaemoglobin 405, 500, 630 nm), used to confirm
  blood and to estimate carbon monoxide saturation in fire deaths.
- **Explosive residues** after colour development; **NDPS** presumptive quantitation.
- **Purity checks** and reaction monitoring; determination of dissociation constants.

**Limitations:** poor selectivity (many compounds absorb in the same region), so it is a
**screening**, not a confirmatory, technique; requires the analyte in solution; interference from
coloured matrices.

---

## 4. Infrared Spectroscopy

**Principle.** Absorption of IR radiation (mid-IR **4000–400 cm⁻¹**) excites **molecular
vibrations**. A vibration is IR-active only if it produces a **change in the dipole moment** of
the molecule — hence homonuclear diatomics (N₂, O₂, Cl₂) are IR-inactive, whereas they are Raman
active. Each functional group absorbs at a characteristic frequency, making IR the single best
technique for **functional group identification** and, through the fingerprint region, for
**compound identification**.

### 4.1 Molecular vibrations

**Degrees of vibrational freedom:** **3N − 6** for a non-linear molecule and **3N − 5** for a
linear one (N = number of atoms).

**Types of vibration**

```
STRETCHING (change in bond length)          BENDING / DEFORMATION (change in bond angle)
  • Symmetric                                 • In-plane:  scissoring, rocking
  • Asymmetric                                • Out-of-plane: wagging, twisting
```

Stretching requires more energy than bending, so stretching bands appear at **higher wavenumber**.

**Hooke's law model** — the bond is treated as a spring joining two masses:

```
        1        ___
ν̄  =  ────  ·  √ k/µ                  µ = m₁m₂ / (m₁ + m₂)   (reduced mass)
       2πc
```

**Two predictions you must be able to state:**
1. **Stronger bond (higher force constant k) → higher wavenumber.** C≡C (~2150) > C=C (~1650) >
   C–C (~1000 cm⁻¹).
2. **Lighter atoms (smaller µ) → higher wavenumber.** C–H (~3000) > C–C (~1000) > C–Cl (~700 cm⁻¹).
   This is also why **deuteration** shifts a band to lower wavenumber by roughly √2.

### 4.2 Regions of the IR spectrum

| Region | Range (cm⁻¹) | Contains |
|---|---|---|
| **Functional group region** | 4000–1500 | O–H, N–H, C–H, C≡N, C≡C, C=O, C=C — used for identifying groups |
| **Fingerprint region** | **1500–400** | Complex skeletal vibrations, **unique to each compound** — used for identity by spectral matching against a library |

**Key group frequencies (learn these — they are asked directly)**

| Group | Wavenumber (cm⁻¹) | Appearance |
|---|---|---|
| O–H (alcohol, H-bonded) | 3600–3200 | Strong, **broad** |
| O–H (carboxylic acid) | 3300–2500 | Very broad |
| N–H (amine/amide) | 3500–3300 | Medium; 2 bands for primary, 1 for secondary |
| C–H (alkane) | 3000–2850 | Strong |
| C–H (alkene/aromatic) | 3100–3000 | Medium |
| C≡N (nitrile) | 2260–2220 | Sharp, medium |
| C≡C (alkyne) | 2260–2100 | Weak, sharp |
| **C=O (carbonyl)** | **1750–1650** | **Very strong, sharp** — the most diagnostic band in IR |
| C=C (alkene) | 1680–1620 | Medium |
| Aromatic C=C | 1600 & 1475 | Medium, pair of bands |
| N–O (nitro) | 1550 & 1350 | Two strong bands — key for **explosives** |
| C–O | 1300–1000 | Strong |

### 4.3 Instrumentation

**Dispersive IR** (older): source → sample/reference → monochromator (grating) → detector.

**FTIR (Fourier Transform IR)** — the modern standard:

```
 Source (Nernst glower / globar) → Michelson interferometer (fixed mirror,
 moving mirror, beam splitter) → Sample → Detector (DTGS / MCT) →
 Interferogram → Fourier transform (computer) → Spectrum
```

**Advantages of FTIR:** the **Fellgett (multiplex) advantage** — all frequencies measured
simultaneously, so spectra are acquired in seconds; the **Jacquinot (throughput) advantage** —
no slits, so far more energy reaches the detector, giving high sensitivity; and the **Connes
advantage** — precise wavenumber calibration from an internal He-Ne laser. Together these permit
signal averaging of many scans and analysis of microgram samples.

**Sampling techniques:** **KBr pellet** (solids, ~1 mg in 100 mg KBr, pressed); **Nujol mull**;
liquid films between NaCl/KBr plates (glass and quartz absorb IR and cannot be used); gas cells;
**ATR (attenuated total reflectance)** — the workhorse today, requiring no preparation, simply
pressing the sample onto a diamond/ZnSe crystal; and **IR microscopy** for single fibres and paint
chips.

### 4.4 Forensic applications

Identification of **drugs and narcotics** (a spectrum matched against a library is accepted as
confirmatory); **explosives** (nitro bands); **paint** binders and pigments layer by layer;
**fibres** (polymer class — polyester, nylon, acrylic); **polymers and plastics** in hit-and-run
and packaging cases; **adulterants** in petroleum and lubricants; and **ink and toner**
differentiation in questioned documents.

---

## 5. Basics of Mass Spectrometry

**Principle.** The sample is converted into **gas-phase ions**, which are separated according to
their **mass-to-charge ratio (m/z)** and detected. Mass spectrometry gives **molecular weight**
and, through the fragmentation pattern, **structural information**. Since the fragmentation
pattern under standard 70 eV electron ionisation is highly reproducible, it functions as a
**molecular fingerprint** — which is why **GC-MS is regarded as the gold standard** for forensic
identification.

### 5.1 Block diagram

```
 Sample inlet → Ion source → Mass analyser → Detector → Data system
   (GC/LC/       (EI, CI,     (quadrupole,   (electron    (library
    direct)       ESI)         TOF, ion trap) multiplier)   search)
                       ⟵ all under high vacuum (10⁻⁵–10⁻⁸ torr) ⟶
```

### 5.2 Ionisation methods

| Method | Nature | Gives |
|---|---|---|
| **Electron Ionisation (EI, 70 eV)** | Hard | Extensive, reproducible **fragmentation**; library-searchable; molecular ion may be weak or absent |
| **Chemical Ionisation (CI)** | Soft (reagent gas, e.g. methane) | Strong **[M+H]⁺** — confirms molecular weight |
| **Electrospray (ESI)** | Soft, from solution | Multiply charged ions; used with LC for drugs, peptides, thermolabile compounds |
| **MALDI** | Soft, matrix + laser | Large biomolecules |

### 5.3 Mass analysers

- **Quadrupole** — four parallel rods with combined DC and RF voltages; only ions of a selected
  m/z reach the detector. Compact, cheap, the standard GC-MS analyser. Modes: **full scan**
  (identification) and **SIM — selected ion monitoring** (high-sensitivity quantitation).
- **Time-of-Flight (TOF)** — ions accelerated through a fixed potential travel a field-free
  drift tube; lighter ions arrive first (**t ∝ √(m/z)**). Very high mass range and fast.
- **Ion trap** — stores ions and ejects them sequentially; allows **MS/MS** in a single device.
- **Magnetic sector** and **Orbitrap** — high resolution, exact mass, used for confirmation.

### 5.4 Interpreting a mass spectrum

- **Molecular ion (M⁺·)** — the peak at the highest m/z (excluding isotopes) gives the molecular
  weight.
- **Base peak** — the most intense peak, normalised to 100 % relative abundance.
- **Isotope peaks — the "M+2 rule":** an M+2 peak of about **one-third** the height of M
  indicates **chlorine**; roughly **equal** M and M+2 peaks indicate **bromine**; M+1 ≈ 1.1 % per
  carbon atom lets you count carbons.
- **Nitrogen rule** — an odd molecular weight implies an odd number of nitrogen atoms.
- **Common losses:** 15 (CH₃), 17 (OH), 18 (H₂O), 28 (CO/C₂H₄), 29 (CHO/C₂H₅), 31 (OCH₃),
  45 (COOH).
- **Characteristic forensic fragments:** m/z 58 for amphetamine-type stimulants (immonium ion),
  m/z 82 and 182 for cocaine, m/z 43 acetyl.

**Tandem MS (MS/MS)** — a precursor ion is selected in MS1, fragmented in a collision cell
(**CID**), and the product ions are analysed in MS2. **MRM** (multiple reaction monitoring) gives
extremely high selectivity and is now standard for toxicology in complex biological matrices.

**Forensic applications:** drugs and metabolites in blood and urine, alcohol congeners,
poisons, ignitable liquid residues in fire debris, explosive residues, doping control, and
polymer/paint pyrolysis products.

---

## 6. Introduction to Chromatography

**Definition.** Chromatography is a **physical method of separation** in which the components of
a mixture distribute themselves between two phases — a **stationary phase** and a **mobile
phase** that percolates through it. Components with a greater affinity for the stationary phase
move slowly; those favouring the mobile phase move quickly; the difference in migration rate
effects the separation. (Coined by **Mikhail Tswett**, 1903, from the separation of plant
pigments — Greek *chroma* = colour, *graphein* = to write.)

### 6.1 Theory of separation

**Partition coefficient (distribution constant)**

```
        concentration of solute in the stationary phase
K  =  ─────────────────────────────────────────────────
        concentration of solute in the mobile phase
```

A large K means strong retention. **Separation is possible only when two solutes have different
K values.**

**Retention terms**

| Term | Symbol | Meaning |
|---|---|---|
| Dead/void time | t_M | Time for an unretained component to pass |
| Retention time | t_R | Time from injection to peak maximum |
| Adjusted retention time | t′_R = t_R − t_M | Time actually spent in the stationary phase |
| Retention factor | k = (t_R − t_M)/t_M | Optimum 2–10 |
| Selectivity factor | α = k₂/k₁ | Must be > 1 for separation |
| **Retardation factor** | **R_f = distance travelled by solute ÷ distance travelled by solvent front** | Planar chromatography (TLC/paper) |

**Column efficiency**

```
                ⎛ t_R ⎞²                            L
N  =  16  ⎜ ───── ⎟           and        H  =  ───
                ⎝  W  ⎠                             N
```

N = number of **theoretical plates**; W = peak width at base; H = **HETP**, the height equivalent
to a theoretical plate. **More plates and a smaller H mean a more efficient column and sharper
peaks.**

**Resolution**

```
             2 (t_R2 − t_R1)
R_s  =  ─────────────────────           R_s ≥ 1.5  =  baseline separation
              W₁ + W₂
```

**The van Deemter equation** — the reason there is an optimum flow rate:

```
H  =  A  +  B/u  +  C·u
```

- **A — eddy diffusion (multipath)**: reduced by uniform, small, well-packed particles.
- **B — longitudinal diffusion**: dominant at low flow rates.
- **C — resistance to mass transfer**: dominant at high flow rates; reduced by thin films and
  small particles.
- Plotting H against linear velocity u gives a curve with a **minimum at the optimum flow rate**.

**Band broadening** arises from these three terms plus extra-column effects, and is what limits
resolution.

### 6.2 Classification of chromatography

| Basis | Types |
|---|---|
| **Physical form** | **Planar** (paper, thin-layer) and **column** (GC, HPLC) |
| **Mobile phase** | **Gas** (GC), **liquid** (LC), **supercritical fluid** (SFC) |
| **Mechanism** | **Adsorption** (liquid–solid), **partition** (liquid–liquid), **ion exchange**, **size exclusion (gel filtration)**, **affinity**, **chiral** |
| **Polarity** | **Normal phase** (polar stationary, non-polar mobile) and **reversed phase** (non-polar stationary such as C18, polar mobile — the commonest in HPLC) |

---

## 7. Thin Layer Chromatography (TLC)

**Principle.** A thin (0.1–0.25 mm) layer of adsorbent — **silica gel G** (the commonest), alumina
or cellulose — is coated on a glass, aluminium or plastic plate. The sample is spotted near the
bottom; the plate is placed in a closed, **solvent-saturated** chamber; the mobile phase rises by
**capillary action**, separating components by differential adsorption/partition.

**Procedure:** prepare and activate the plate (110 °C, 30 min) → mark the origin ~1.5–2 cm from
the bottom → spot the sample and reference standards side by side using a capillary → develop in
a saturated chamber until the solvent front is ~1 cm from the top → mark the front, dry, and
visualise.

**Visualisation:** UV light at 254/366 nm (fluorescence quenching on an F₂₅₄ plate); iodine vapour
(universal); spray reagents — **ninhydrin** for amino acids, **Dragendorff's reagent** for
alkaloids, **Marquis reagent** for opiates and amphetamines, **diphenylamine** for explosives.

```
                        distance travelled by the substance from origin
R_f  =  ──────────────────────────────────────────────────────────────────
                        distance travelled by the solvent front
```

R_f is constant for a given compound under identical conditions (0 < R_f < 1) and is compared
directly against a standard run on the **same plate**.

**Advantages:** cheap, rapid, simple, many samples in parallel, the whole sample is visible
(nothing is retained), and it is easily made semi-quantitative (**HPTLC**, with densitometric
scanning).

**Forensic applications:** screening of **drugs and narcotics** (opiates, cannabinoids,
amphetamines); **ink comparison** in questioned documents (the standard first-line test);
**dyes and pigments**; **explosive** residues; **pesticide/poison** screening in viscera;
lipsticks and cosmetics.

---

## 8. Gas Chromatography (GC)

**Principle.** The sample is **vaporised** and carried by an inert **gas** mobile phase through a
column containing a liquid or solid stationary phase. Components separate by differences in
**volatility (boiling point)** and **affinity for the stationary phase**. Requires the analyte to
be **volatile and thermally stable**.

### 8.1 Block diagram and components

```
 Carrier gas → Injector → Column (in oven) → Detector → Data system
  (N₂/He/H₂)   (split/     (capillary,       (FID/ECD/
                splitless)  25–60 m)          NPD/MS)
```

| Component | Detail |
|---|---|
| **Carrier gas** | N₂, He or H₂; must be inert, dry and oxygen-free (traps fitted) |
| **Injector** | Split (concentrated samples), splitless (traces), on-column; **headspace** injection for volatiles; heated ~250 °C |
| **Column** | **Capillary (WCOT)** 10–60 m × 0.1–0.5 mm, with a 0.1–5 µm film — high efficiency. Packed columns are now rare. Stationary phases: non-polar **polydimethylsiloxane** (DB-1, DB-5), polar **polyethylene glycol** (Carbowax) |
| **Oven** | Isothermal, or **temperature programmed** (e.g. 60 °C for 2 min, then 10 °C min⁻¹ to 300 °C) — programming sharpens late peaks and shortens run time |
| **Detector** | See table below |

### 8.2 Detectors

| Detector | Responds to | Forensic use |
|---|---|---|
| **FID** (flame ionisation) | Organic compounds containing C–H | The general workhorse — alcohol, hydrocarbons, ignitable liquids |
| **ECD** (electron capture) | Electronegative groups (halogens, nitro) | Pesticides, explosives, halogenated compounds — extremely sensitive |
| **NPD/TSD** (nitrogen-phosphorus) | N- and P-containing compounds | Drugs (most contain N), organophosphate pesticides |
| **TCD** (thermal conductivity) | Universal, non-destructive | Permanent gases; low sensitivity |
| **MS** | Everything; gives spectra | **GC-MS — confirmatory identification** |

### 8.3 Forensic applications

**Blood alcohol determination by headspace GC-FID** (the legally accepted method), volatile
poisons, **ignitable liquid residues in fire debris** (ASTM patterns for petrol, kerosene,
diesel), drugs and their metabolites, **explosives** (with ECD), lachrymators, solvent abuse
(inhalants), and pyrolysis-GC of polymers, paints and fibres.

---

## 9. High Performance Liquid Chromatography (HPLC)

**Principle.** A liquid mobile phase is pumped at **high pressure** (up to ~400 bar) through a
short column packed with very fine (3–5 µm) particles. Because the analyte need not be volatile,
HPLC handles **thermolabile, polar and high-molecular-weight** compounds that GC cannot.

### 9.1 Block diagram and components

```
 Solvent reservoirs → Degasser → Pump → Injector → Column → Detector → Data
   (mobile phase)                (high-  (loop,    (C18,   (UV-Vis/
                                pressure) 20 µL)  4.6×250) PDA/FLD/MS)
```

| Component | Detail |
|---|---|
| **Pump** | Reciprocating piston; constant flow (0.5–2 mL min⁻¹) at high pressure; **isocratic** (fixed composition) or **gradient** (composition changed during the run) |
| **Injector** | Rheodyne six-port valve with a fixed sample loop; autosampler |
| **Column** | Stainless steel, 50–250 mm × 2–4.6 mm, packed with silica bonded with **C18 (ODS)**, C8, phenyl, amino or cyano groups; a guard column protects it |
| **Detector** | **UV-Vis / PDA** (most common), **fluorescence** (very sensitive and selective), refractive index (universal but insensitive), electrochemical, **MS** |

**Modes:** **reversed phase** (non-polar C18 stationary, polar mobile phase of water/methanol or
water/acetonitrile — used for ~80 % of separations; polar compounds elute first);
**normal phase**; **ion exchange**; **size exclusion**; **chiral** (for enantiomer separation —
important because drug enantiomers differ in activity and in legal status).

**UPLC/UHPLC** uses sub-2 µm particles at higher pressures for faster, sharper separations.

### 9.2 Forensic applications

Non-volatile and thermolabile **drugs** (benzodiazepines, LSD, morphine and its glucuronides),
**explosives** (HPLC-UV is preferred over GC because many explosives decompose on heating), inks
and dyes, pesticides, **toxicological screening** in blood/urine by LC-MS/MS, doping control, and
carbohydrate and protein analysis.

### GC vs HPLC — the comparison question

| Feature | GC | HPLC |
|---|---|---|
| Mobile phase | Inert gas (passive carrier) | Liquid (participates in the separation) |
| Analyte requirement | **Volatile, thermally stable** | Soluble; volatility irrelevant |
| Temperature | Elevated, programmed | Usually ambient |
| Efficiency | Very high (10⁵ plates) | Lower (10⁴ plates) |
| Speed | Fast | Moderate |
| Typical forensic use | Alcohol, arson debris, volatile drugs | Explosives, thermolabile drugs, dyes |

---

## Quick Revision Summary

- **A = εcl**; A = 2 − log(%T); optimum A = 0.2–0.8. Deviations: real, chemical, instrumental
  (polychromatic radiation and stray light are the main instrumental causes).
- **UV-Vis:** D₂ lamp (UV) + tungsten (visible), grating monochromator, **quartz cuvettes**, PMT.
  Double beam corrects for drift. Screening technique, not confirmatory.
- **IR:** requires a **change in dipole moment**; 3N−6 (non-linear) / 3N−5 (linear) vibrations;
  ν̄ ∝ √(k/µ); functional group region 4000–1500, **fingerprint region 1500–400 cm⁻¹**;
  **C=O ~1700 cm⁻¹** is the most diagnostic band. FTIR advantages: Fellgett, Jacquinot, Connes.
- **MS:** EI 70 eV → reproducible fragmentation → library match; base peak, molecular ion,
  **M+2 rule** (Cl ≈ 1:3, Br ≈ 1:1), nitrogen rule; quadrupole/TOF/ion trap; **GC-MS is the gold
  standard**.
- **Chromatography:** separation depends on differing **partition coefficients**;
  **R_f = solute distance ÷ solvent front distance**; N = 16(t_R/W)²; **R_s ≥ 1.5** = baseline
  resolution; **van Deemter H = A + B/u + Cu** gives an optimum flow rate.
- **TLC:** silica gel G, capillary action, R_f compared against a standard on the same plate;
  visualise with UV, iodine, ninhydrin, Dragendorff.
- **GC:** volatile analytes; capillary column; FID general, ECD for explosives/halogens, NPD for
  drugs; **headspace GC-FID for blood alcohol**.
- **HPLC:** high pressure, C18 reversed phase, gradient elution; for thermolabile and non-volatile
  analytes such as explosives and benzodiazepines.

## Key Terms

| Term | Meaning |
|---|---|
| Molar absorptivity (ε) | Absorbance of a 1 M solution in a 1 cm cell at a given λ |
| Chromophore | Group responsible for absorption of UV-Vis radiation |
| Fingerprint region | 1500–400 cm⁻¹ of an IR spectrum; unique to a compound |
| Force constant (k) | Stiffness of a bond; higher k → higher IR wavenumber |
| Base peak | The most intense peak in a mass spectrum |
| Molecular ion | Ion formed by loss of one electron; gives molecular weight |
| Partition coefficient (K) | Ratio of solute concentration in stationary to mobile phase |
| HETP | Height equivalent to a theoretical plate; smaller = more efficient |
| Resolution (R_s) | Degree of separation between two peaks; ≥ 1.5 is baseline |
| Gradient elution | Changing mobile-phase composition during an HPLC run |
| Headspace analysis | Sampling the vapour above a sample — used for blood alcohol |
