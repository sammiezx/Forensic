# FSMS SI-2 &middot; Unit-IV: Biological/Biochemical Analysis & Microscopy

**Teaching Hours:** 15

> **Exam note:** the microscopy half is the higher-yield half — "types of microscopes with their
> forensic applications" is a standing long-answer question, and the **comparison microscope** and
> **SEM-EDX** are near-certain. On the biochemistry side, the Henderson–Hasselbalch equation and
> the principle of density gradient centrifugation are the reliable numerical/short questions.

---

## Syllabus Coverage Checklist

- [ ] pH and buffers
- [ ] Physiological solutions
- [ ] Basic principle of centrifugation and sedimentation
- [ ] Various types of centrifuges
- [ ] Density gradient centrifugation
- [ ] Preparative centrifugation; analysis of sub-cellular fractions
- [ ] Ultracentrifuge; refrigerated centrifuges
- [ ] Basic principles of microscopy
- [ ] Simple and compound microscope
- [ ] Comparison microscope
- [ ] Phase contrast microscope
- [ ] Stereoscopic microscope
- [ ] Polarizing microscope
- [ ] Fluorescence microscopy
- [ ] IR microscopy
- [ ] Scanning Electron Microscope (SEM)

---

# Part A — General Principles of Biological/Biochemical Analysis

## 1. pH and Buffers

### 1.1 pH

Water self-ionises: **H₂O ⇌ H⁺ + OH⁻**, with **K_w = [H⁺][OH⁻] = 1 × 10⁻¹⁴** at 25 °C.

```
pH = − log₁₀ [H⁺]          pOH = − log₁₀ [OH⁻]          pH + pOH = 14
```

Scale: **0–7 acidic, 7 neutral, 7–14 basic**. Each unit is a **tenfold** change in [H⁺] — a
point examiners like to test.

**Measurement**

- **Indicators** — litmus, phenolphthalein (colourless → pink, pH 8.3–10), methyl orange
  (red → yellow, pH 3.1–4.4); universal indicator for approximate values.
- **pH meter** — a **glass electrode** (thin H⁺-sensitive membrane) against a reference electrode
  (Ag/AgCl or calomel), or a **combination electrode**. The potential developed follows the
  **Nernst equation** (~59.16 mV per pH unit at 25 °C). Must be **calibrated with at least two
  standard buffers** (pH 4.01, 7.00, 9.20) bracketing the expected value, and temperature
  compensated.

### 1.2 Buffers

**Definition.** A buffer resists change in pH on the addition of small amounts of acid or alkali,
or on dilution. It consists of a **weak acid and its conjugate base** (acetic acid/acetate) or a
**weak base and its conjugate acid** (ammonia/ammonium).

**Mechanism.** Added H⁺ is mopped up by the conjugate base; added OH⁻ is neutralised by the weak
acid. Neither addition changes [H⁺] much because the ratio of the pair changes only slightly.

**Henderson–Hasselbalch equation**

```
                            [salt]                                    [conjugate base]
pH  =  pK_a  +  log₁₀ ─────────          or      pH = pK_a + log ────────────────────
                            [acid]                                        [acid]
```

**Consequences to state in an answer**

- When **[salt] = [acid], pH = pK_a** — and the buffer is at maximum capacity.
- Effective buffering range = **pK_a ± 1**.
- **Buffer capacity** — the amount of acid/alkali the buffer absorbs per unit pH change; greater
  with higher total concentration and with a ratio near 1:1.

**Common laboratory buffers:** acetate (pH 3.6–5.6), phosphate (5.8–8.0), Tris-HCl (7.2–9.0),
citrate (3.0–6.2), carbonate–bicarbonate (9.2–10.6), TAE and TBE for electrophoresis.

**Biological buffer systems:** **bicarbonate** (the main blood buffer, pH 7.35–7.45),
phosphate (intracellular) and **protein/haemoglobin** buffers.

> ### Solved example
> Calculate the pH of a buffer containing 0.1 M acetic acid (pK_a = 4.76) and 0.2 M sodium
> acetate.
> pH = 4.76 + log(0.2/0.1) = 4.76 + log 2 = 4.76 + 0.301 = **5.06**

**Forensic relevance:** every serological, DNA and enzymatic method is pH-dependent — PBS for
washing stains, Tris-EDTA for DNA storage, TAE/TBE for electrophoresis, the pH-controlled
extraction of drugs (acidic drugs extracted at low pH, basic drugs at high pH — the basis of
**Stas-Otto extraction** in toxicology), and buffered fixatives in histology.

## 2. Physiological Solutions

**Definition.** Solutions whose osmotic pressure, ionic composition and pH approximate those of
body fluids, so that cells and tissues survive in them.

| Solution | Composition | Use |
|---|---|---|
| **Normal (physiological) saline** | 0.9 % w/v NaCl (0.85 % in some texts) | **Isotonic** with blood; washing cells, diluting stains, moistening swabs for evidence collection |
| **Phosphate buffered saline (PBS)** | NaCl + KCl + Na₂HPO₄ + KH₂PO₄, pH 7.4 | Washing and suspending cells; serology; immunoassays |
| **Ringer's solution** | NaCl, KCl, CaCl₂ | Perfusion of isolated tissue |
| **Locke's / Tyrode's / Krebs solution** | Ringer's + bicarbonate + glucose | Physiological experiments |

**Tonicity — a favourite short question**

- **Isotonic** (0.9 % NaCl): no net water movement; the cell is unchanged.
- **Hypotonic** (< 0.9 %): water enters; the cell swells and **haemolyses**. *This is exploited
  deliberately in serology to lyse red cells.*
- **Hypertonic** (> 0.9 %): water leaves; the cell shrinks (**crenation**).

**Forensic note:** swabs for biological evidence are moistened with **sterile distilled water**
rather than saline, because salt can inhibit downstream PCR — but saline is used where cells must
remain intact.

## 3. Centrifugation

### 3.1 Principle

Centrifugation uses **centrifugal force** to accelerate the sedimentation of particles suspended
in a liquid, separating them by **size, shape and density**.

```
RCF (× g)  =  1.118 × 10⁻⁵ × r × N²
```

where r = radius of rotation in cm and N = revolutions per minute. **Always quote RCF (× g), not
rpm**, because rpm is meaningless without the rotor radius — a standard exam point.

**Stokes' law** governs the rate of sedimentation:

```
          2 r_p² (ρ_p − ρ_m) g
v  =  ─────────────────────────
                 9 η
```

Sedimentation velocity therefore increases with the **square of the particle radius**, with the
**density difference** between particle and medium, and with the applied field; and decreases
with the **viscosity** of the medium. If ρ_p = ρ_m the particle does not move — the principle
behind isopycnic separation.

**Sedimentation coefficient (s)** is expressed in **Svedberg units (S)**; 1 S = 10⁻¹³ s. It is
not additive — the classic illustration is that a 50S and a 30S subunit combine to give a **70S**
ribosome.

### 3.2 Types of centrifuge

| Type | Speed | Typical RCF | Use |
|---|---|---|---|
| **Bench-top / clinical** | up to ~5000 rpm | ~3000 × g | Separating serum/plasma from blood, urine deposits |
| **Micro-centrifuge** | 12,000–16,000 rpm | ~20,000 × g | 0.5–2 mL tubes — DNA extraction, spin columns |
| **High-speed** | up to ~25,000 rpm | ~60,000 × g | Cell debris, mitochondria, precipitates; usually **refrigerated** |
| **Ultracentrifuge** | 40,000–100,000+ rpm | up to ~800,000 × g | Ribosomes, viruses, macromolecules, DNA density gradients; must run **in vacuum and refrigerated** |
| **Refrigerated centrifuge** | any | — | Temperature-controlled (0–4 °C) to protect labile enzymes, proteins and nucleic acids from frictional heating |

**Rotor types:** **fixed-angle** (tubes held at 20–45°; short path length, fast pelleting);
**swinging-bucket** (tubes horizontal during the run; ideal for **density gradients** because the
bands stay perpendicular); **vertical** (very short path, fastest gradients); and **continuous
flow** for large volumes.

**Safety rules — routinely asked in vivas:** always **balance opposite tubes** by mass; never
exceed the rotor's rated speed; check for rotor corrosion and cracks; use sealed buckets for
infectious material; never open the lid until the rotor has stopped; log rotor hours (metal
fatigue).

### 3.3 Preparative vs analytical centrifugation

- **Preparative** — the object is to **isolate** material for further use (DNA, organelles,
  proteins). Includes differential and density-gradient methods.
- **Analytical** — the object is to **study** the particle: an ultracentrifuge with an optical
  system measures sedimentation in real time, giving molecular weight, purity and shape. The
  classic example is the **Meselson–Stahl experiment** on semi-conservative DNA replication.

### 3.4 Differential centrifugation and sub-cellular fractionation

A homogenate is spun at **successively higher speeds**, pelleting progressively smaller
organelles. The classic scheme:

| Step | Force × time | Pellet obtained |
|---|---|---|
| 1 | 600–1000 × g, 10 min | **Nuclei** and unbroken cells |
| 2 | 10,000 × g, 20 min | **Mitochondria**, lysosomes, peroxisomes |
| 3 | 100,000 × g, 60 min | **Microsomes** (fragmented endoplasmic reticulum, ribosomes) |
| 4 | Supernatant | **Cytosol** (soluble proteins) |

The pellets are impure on the first pass and are re-suspended and re-spun (**washing**), or
purified further on a gradient.

### 3.5 Density gradient centrifugation

A gradient of an inert dense medium (**sucrose, Ficoll, Percoll, caesium chloride**) is formed in
the tube. Two modes:

**(a) Rate-zonal (size-based).** The sample is layered on top of a **shallow** pre-formed
gradient; particles migrate at rates governed by size and shape, forming discrete bands. The run
must be **stopped before any band reaches the bottom** — this is a kinetic, not an equilibrium,
method. The gradient's role is to prevent convective mixing and to sharpen the zones.

**(b) Isopycnic (equilibrium, density-based).** A **steep** gradient (or a self-forming CsCl
gradient) is used; each particle migrates until it reaches the point where **its own density
equals that of the medium (ρ_p = ρ_m)** and stops there, regardless of size or of how long the
run continues. Used for separating DNA from RNA and protein, separating DNA of different GC
content, and purifying viruses.

**Forensic application — the differential extraction.** In sexual assault casework, a modified
differential lysis (not strictly a gradient, but the same logic of exploiting a physical
difference) separates **epithelial cells from sperm cells**: epithelial cells are lysed first,
their DNA removed in the supernatant, and the resistant sperm heads pelleted and then lysed with
DTT — yielding separate victim and assailant profiles from one stain.

**Other forensic uses of density:** the **density gradient tube** for comparing **soil** samples
(bromoform/bromobenzene layers of graded density give a characteristic distribution pattern) and
the **flotation/density comparison** of glass fragments in a mixed liquid.

---

# Part B — Microscopy

## 4. Basic Principles of Microscopy

**Magnification** — total magnification = **objective × eyepiece** (e.g. 40 × 10 = 400×). Beyond
a point, further magnification adds no detail ("empty magnification").

**Resolution (resolving power)** — the minimum distance at which two points are seen as separate.
This, not magnification, is the real measure of a microscope:

```
              0.61 λ                                  λ
d  =  ─────────────        (Abbe:  d  =  ─────────── )
              N.A.                              2 N.A.
```

- **Numerical aperture N.A. = n sin θ**, where n is the refractive index of the medium between
  specimen and objective and θ the half-angle of the light cone.
- **Consequences:** shorter wavelength → better resolution (why UV and electron microscopes
  resolve more); higher N.A. → better resolution — hence **immersion oil** (n = 1.515) between
  slide and objective, which prevents refraction losses and raises N.A. above 1.
- Best resolution of a light microscope ≈ **0.2 µm**; the human eye ≈ 0.1 mm; an SEM ≈ 1–10 nm.

**Other concepts:** **depth of field** (falls as magnification rises), **working distance**,
**field of view**, **parfocal** and **parcentric** objectives, **contrast** (without it,
resolution is useless — hence staining, phase contrast and dark field), and **Köhler
illumination** (the standard method of setting up even illumination and correct condenser
aperture).

**Parts of a compound microscope:** *mechanical* — base, arm, stage, coarse and fine focus,
nosepiece, tube; *optical* — light source, condenser with iris diaphragm, objectives (4×, 10×,
40×, 100× oil), eyepieces (10×).

## 5. Types of Microscope and Their Forensic Applications

### 5.1 Simple microscope

A single convex lens (a magnifying glass/hand lens); magnification ≈ **D/f** (D = 25 cm, the least
distance of distinct vision). Magnification is limited to ~10–20×. Forensic use: preliminary
examination of documents, currency, fingerprints and exhibits at the scene.

### 5.2 Compound microscope

Two lens systems: the **objective** forms a real, inverted, magnified image, which the **eyepiece**
magnifies further as a virtual image. Range ~40–1000×. The general-purpose instrument for hair,
fibres, diatoms, pollen, starch, semen (spermatozoa), blood and tissue sections.

### 5.3 Comparison microscope

**The single most important instrument in forensic pattern comparison.** Two identical compound
microscopes are joined by an **optical bridge** so that the two specimens are viewed
**side by side in a single split field of view**, under identical illumination and magnification.

- *Uses:* **bullets and cartridge cases** (matching striations and firing pin/breech face marks —
  Calvin Goddard's contribution), **tool marks**, **hair**, **fibres**, paint layers, questioned
  document detail, and physical fit of broken objects.
- The examiner rotates one specimen until the striations align across the dividing line; a
  conclusion of "identification" rests on **sufficient agreement of individual characteristics**.

### 5.4 Stereoscopic (dissecting) microscope

Two separate objective/eyepiece paths give each eye a slightly different angle of view, producing
a genuine **three-dimensional, erect, unreversed image**. Low magnification (**5–100×**) but a
**long working distance** and large depth of field.

- *Uses:* the **first-line examination instrument** — searching garments for hair and fibres,
  examining tool marks, cartridge cases, soil, insects, gemstones, knots, and questioned
  documents (indentations, erasures, ink line crossings). Also used for micro-dissection and
  sample picking.

### 5.5 Phase contrast microscope

**Principle (Zernike, Nobel Prize 1953).** Transparent (unstained) objects change the **phase** of
transmitted light without changing amplitude, so the eye cannot see them. An **annular diaphragm**
in the condenser and a **phase plate** in the objective advance or retard the diffracted light by
a further quarter wavelength, converting **phase differences into amplitude (brightness)
differences**.

- *Advantage:* living, unstained, transparent specimens can be seen in detail.
- *Uses:* **spermatozoa** in sexual assault work, living cells and micro-organisms, tissue
  cultures, unstained fibres and thin sections, and diatoms.
- *Related:* **dark-field** (only scattered light enters the objective; the object appears bright
  on a black background — used for spirochaetes and for particles); **DIC/Nomarski**
  (differential interference contrast — pseudo-3D relief images with better resolution than
  phase contrast).

### 5.6 Polarising microscope

**Principle.** A **polariser** below the stage plane-polarises the light; an **analyser** above
the objective is set at 90° (crossed polars), so the field is dark. Only **anisotropic
(birefringent)** materials, which split light into two rays travelling at different velocities,
appear bright against this dark background. A rotating stage and a compensator complete the
instrument.

**Measured parameters:** **birefringence** (n_slow − n_fast), sign of elongation, **refractive
indices** (by the **Becke line** method against calibrated oils), extinction angle, pleochroism
and **interference colours** read against the Michel-Lévy chart.

- *Uses:* **synthetic fibres** (each polymer type has characteristic refractive indices and
  birefringence — the key identification tool), **minerals and soil**, **glass** (isotropic, so it
  stays dark — a diagnostic in itself), **explosives** and drug crystals, **asbestos**
  identification, and starch and crystalline powders.

### 5.7 Fluorescence microscope

**Principle.** The specimen is illuminated with **short-wavelength** light (UV/blue) which excites
fluorophores; they emit at a **longer wavelength** (**Stokes shift**), and a **barrier (emission)
filter** blocks the excitation light so only the emission is seen. Components: a high-intensity
source (mercury/xenon arc or LED), **excitation filter**, **dichroic mirror**, objective, barrier
filter.

- *Uses:* fluorescent-tagged **latent fingerprint** reagents; **semen, saliva and urine** stains
  (which autofluoresce); **fibre** identification via optical brighteners in detergents;
  **gunshot residue** and inks in questioned documents; **FISH** and fluorescently labelled
  probes in molecular biology; diatoms and pollen.
- *Related:* **confocal laser scanning microscopy** rejects out-of-focus light through a pinhole,
  giving optical sections and 3-D reconstructions.

### 5.8 Infrared microscope (FTIR microscopy / micro-spectroscopy)

An FTIR spectrometer coupled to a microscope with reflective (Cassegrain) optics — ordinary glass
lenses absorb IR, so mirrors are used. It records an **infrared spectrum from a selected area a
few micrometres across**, in transmission, reflection or **micro-ATR** mode.

- *Uses:* single **fibre** identification; individual **paint layers** in a cross-section
  (automotive paint has multiple layers, each of which can be identified separately — powerful in
  hit-and-run cases); **adhesives, tapes, polymers**; ink and toner on questioned documents;
  microscopic drug and explosive particles.
- *Advantage:* **non-destructive** and needs almost no sample — critical when the exhibit is a
  single fibre.

### 5.9 Scanning Electron Microscope (SEM)

**Principle.** A finely focused beam of **electrons** (accelerated through 1–30 kV) is scanned in
a raster across the specimen surface in a **high vacuum**. Interaction with the specimen generates
several signals; the detected signal intensity is displayed synchronously to build the image.

```
 Electron gun (W filament / LaB₆ / FEG)
        ↓
 Condenser + objective electromagnetic lenses  →  focused probe
        ↓
 Scan coils raster the beam over the specimen
        ↓
 Signals:  secondary electrons (topography)  ·  backscattered electrons (atomic number contrast)
           characteristic X-rays (elemental composition → EDX/EDS)
        ↓
 Detector → amplifier → display
```

| Signal | Comes from | Gives |
|---|---|---|
| **Secondary electrons (SE)** | Few nm depth | **Topography** — the familiar 3-D-looking surface image |
| **Backscattered electrons (BSE)** | Deeper | **Compositional contrast** — heavier elements appear brighter |
| **Characteristic X-rays** | Inner-shell transitions | **Elemental analysis (EDX/EDS)** — qualitative and semi-quantitative |

**Specimen preparation:** the specimen must be **dry, vacuum-stable and conducting** — non-conductors
are **sputter-coated with gold or carbon** to prevent charging. Carbon coating is used when EDX is
required, since gold peaks would obscure the spectrum. **Environmental/variable-pressure SEM**
allows uncoated and even moist samples to be examined.

**Advantages over the light microscope:** resolution of **1–10 nm** (versus 200 nm), magnification
up to ~300,000×, and an exceptionally **large depth of field**, giving sharp images of rough
surfaces — with simultaneous elemental analysis.

- *Forensic applications:* **SEM-EDX for gunshot residue** — the definitive test, identifying
  spheroidal particles containing **lead, antimony and barium** together, which is regarded as
  characteristic of GSR; **paint** cross-sections and pigments; **glass** fragments (elemental
  comparison); **fibres** (surface morphology, delustrant particles); **tool marks**, filaments in
  vehicle lamps (to determine whether headlights were on at impact); **hair** cuticle detail;
  counterfeit currency, inks and toners; **explosive** residues; and metals and fractures in
  forensic engineering.
- *Contrast with TEM:* the transmission electron microscope passes electrons **through** an
  ultrathin section, giving internal structure at atomic resolution, but requires far more
  difficult preparation and gives no surface view.

---

## Quick Revision Summary

- **pH = −log[H⁺]**; pH + pOH = 14; **Henderson–Hasselbalch pH = pK_a + log([salt]/[acid])**;
  buffering range = pK_a ± 1; at [salt] = [acid], pH = pK_a.
- **Normal saline = 0.9 % NaCl**, isotonic; hypotonic → haemolysis; hypertonic → crenation.
- **RCF = 1.118 × 10⁻⁵ × r × N²** — always report **× g**, never rpm alone.
- **Stokes' law:** sedimentation ∝ r² and (ρ_p − ρ_m), and ∝ 1/η. Svedberg unit S = 10⁻¹³ s;
  S values are **not additive** (50S + 30S = 70S).
- **Differential centrifugation:** 1000 g nuclei → 10,000 g mitochondria → 100,000 g microsomes →
  cytosol in the supernatant.
- **Rate-zonal** separates by **size** (must be stopped in time); **isopycnic** separates by
  **density** (runs to equilibrium, ρ_p = ρ_m).
- **Resolution d = 0.61 λ / N.A.**; N.A. = n sin θ; oil immersion raises n to 1.515; light
  microscope limit ≈ 0.2 µm.
- **Microscopes:** comparison = bullets/tool marks/hair (split field, optical bridge);
  stereo = 3-D, low power, long working distance, first-line searching; phase contrast =
  transparent unstained objects such as **sperm**; polarising = **birefringent fibres and
  minerals** (glass stays dark); fluorescence = tagged prints, body fluids, brighteners;
  IR microscopy = single fibres and paint layers, non-destructive; **SEM-EDX = GSR (Pb, Sb, Ba)**.

## Key Terms

| Term | Meaning |
|---|---|
| Buffer capacity | Amount of acid/base a buffer absorbs per unit pH change |
| Isotonic | Same osmotic pressure as body fluid (0.9 % NaCl) |
| RCF | Relative centrifugal force, expressed as × g |
| Svedberg unit (S) | Sedimentation coefficient, 10⁻¹³ s |
| Isopycnic | At equal density — equilibrium density-gradient separation |
| Numerical aperture | n sin θ; governs resolving power and brightness |
| Birefringence | Difference between the two refractive indices of an anisotropic material |
| Stokes shift | Difference between excitation and emission wavelengths |
| Secondary electrons | Low-energy electrons giving SEM topographic contrast |
| EDX / EDS | Energy-dispersive X-ray spectroscopy — elemental analysis in the SEM |
| Sputter coating | Depositing a conducting film (Au/C) on a non-conducting SEM specimen |
