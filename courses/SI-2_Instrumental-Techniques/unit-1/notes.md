# FSMS SI-2 &middot; Unit-I: Basics of Instrumentation

**Teaching Hours:** 15

> **Exam note:** this unit is the *physics* foundation for everything that follows. The
> derivations — de Broglie, Bohr, Planck — are asked as full 10-mark questions, so learn them as
> derivations, not as statements. The EMR properties table and the photoelectric effect are
> guaranteed marks.

---

## Syllabus Coverage Checklist

- [ ] Electromagnetic radiation and its properties
- [ ] General properties of EMR: wave and quantum mechanics
- [ ] Interaction of EMR with matter
- [ ] Photoelectric effect
- [ ] De Broglie - Bohr theory and derivation of the equation
- [ ] Heisenberg uncertainty principle
- [ ] Planck's quantum theory
- [ ] Davisson and Germer experiment
- [ ] Electronic spectra and molecular structure

---

## 1. Electromagnetic Radiation and Its Properties

**Definition.** Electromagnetic radiation is energy that propagates through space as mutually
perpendicular oscillating **electric** and **magnetic** fields, both perpendicular to the
direction of propagation. It requires **no medium** and travels in vacuum at
**c = 2.998 × 10⁸ m s⁻¹**.

### 1.1 Wave parameters

| Parameter | Symbol | Definition | Unit |
|---|---|---|---|
| Wavelength | λ | Distance between two successive crests | m, nm, µm, Å |
| Frequency | ν | Number of cycles per second | Hz (s⁻¹) |
| Wavenumber | ν̄ | Number of waves per centimetre = 1/λ | cm⁻¹ |
| Velocity | c | Speed of propagation | m s⁻¹ |
| Amplitude | A | Maximum displacement of the field vector | — |
| Period | T | Time for one cycle = 1/ν | s |

**The three relationships you must be able to write instantly:**

```
c = ν λ            E = h ν = h c / λ = h c ν̄            ν̄ = 1 / λ
```

where **h = 6.626 × 10⁻³⁴ J s** (Planck's constant).

> **Key inferences:** energy is **directly** proportional to frequency and wavenumber, and
> **inversely** proportional to wavelength. Short wavelength (γ, X-ray, UV) = high energy;
> long wavelength (IR, microwave, radio) = low energy.

### 1.2 The electromagnetic spectrum

| Region | Wavelength | Transition produced | Forensic technique |
|---|---|---|---|
| **γ-rays** | < 0.1 Å | Nuclear | Neutron activation analysis |
| **X-rays** | 0.1–100 Å | Inner-shell electrons | XRD, XRF (gems, paint, GSR) |
| **UV** | 10–400 nm | Valence/bonding electrons | UV spectrophotometry, fluorescence, document examination |
| **Visible** | 400–800 nm | Valence electrons | Colorimetry, microspectrophotometry (fibres, paint) |
| **Near IR** | 0.8–2.5 µm | Overtones | NIR spectroscopy |
| **Mid IR** | 2.5–25 µm (4000–400 cm⁻¹) | Molecular vibration | FTIR — the "fingerprint region" |
| **Far IR / THz** | 25–1000 µm | Skeletal vibration, rotation | Concealed-item detection |
| **Microwave** | 1 mm–1 m | Molecular rotation, electron spin | ESR/EPR |
| **Radio** | > 1 m | Nuclear spin | NMR |

**Visible spectrum colours (VIBGYOR, short → long):** violet 400–440, blue 440–490, green
490–570, yellow 570–590, orange 590–620, red 620–780 nm. A substance appears the
**complementary** colour of the light it absorbs — a solution absorbing blue looks orange.

### 1.3 Wave properties vs particle properties

| Wave behaviour | Particle behaviour |
|---|---|
| Reflection, refraction | Photoelectric effect |
| Diffraction, interference | Compton effect |
| Polarisation | Black-body radiation |
| Scattering (Rayleigh, Raman, Tyndall) | Emission/absorption in discrete quanta |

Radiation exhibits both — **wave–particle duality**. Neither model alone explains all
observations; this is the central idea of the unit.

---

## 2. Interaction of EMR with Matter

When radiation meets matter, one or more of the following occurs:

1. **Transmission** — passes through unchanged (basis of transparency; measured as %T).
2. **Absorption** — a photon is taken up and the molecule is promoted to a higher energy state.
   Requires **ΔE_molecule = hν exactly** — the **resonance condition**. This selectivity is what
   makes spectroscopy an identification tool.
3. **Emission** — an excited species returns to a lower state and releases a photon
   (**fluorescence** — singlet→singlet, ~10⁻⁸ s, ceases with the source;
   **phosphorescence** — triplet→singlet, ~10⁻³ s to seconds, persists).
4. **Reflection** — specular (mirror-like) or diffuse.
5. **Refraction** — bending on entering a medium of different optical density;
   **n = c/v = sin i / sin r**. The basis of **refractive index** measurement of glass.
6. **Scattering** —
   - **Rayleigh** (elastic, λ unchanged; ∝ 1/λ⁴ — why the sky is blue);
   - **Raman** (inelastic, λ shifted — basis of Raman spectroscopy, used for drugs and
     explosives through packaging);
   - **Tyndall** (by colloidal particles).
7. **Diffraction** — bending around edges/through a grating; **Bragg's law: nλ = 2d sin θ** is the
   basis of **X-ray diffraction** for crystalline materials (gemstones, minerals, soil, drugs).
8. **Polarisation** — restriction of the field vector to one plane; the basis of polarising
   microscopy and the measurement of **birefringence** in fibres.

### Energy levels excited by each region

**Total molecular energy E = E_electronic + E_vibrational + E_rotational + E_translational**, with
**E_elec > E_vib > E_rot**. That ordering is why UV-Vis produces electronic transitions, IR
produces vibrational ones, and microwave produces rotational ones.

---

## 3. Planck's Quantum Theory (1900)

**Origin of the problem.** Classical physics failed to explain **black-body radiation**: the
Rayleigh–Jeans law predicted that intensity would rise without limit as wavelength decreased
(the **"ultraviolet catastrophe"**), while experiment showed a peak followed by a fall.

**Planck's postulates**

1. Energy is emitted or absorbed **not continuously but in discrete packets** called **quanta**
   (for light, **photons**).
2. The energy of one quantum is proportional to the frequency: **E = hν**, where
   **h = 6.626 × 10⁻³⁴ J s**.
3. A body can emit/absorb energy only in **whole-number multiples** of the quantum:
   **E = nhν**, n = 1, 2, 3 …

**Consequences:** quantisation of energy; the resolution of the ultraviolet catastrophe;
**Wien's displacement law** (λ_max T = constant) and the **Stefan–Boltzmann law** (E ∝ T⁴) emerge
as special cases. Planck's theory is the birth of quantum mechanics and the basis of every
absorption/emission technique in this course.

---

## 4. The Photoelectric Effect

**Observation (Hertz 1887, explained by Einstein 1905).** When light of sufficiently high
frequency falls on a metal surface, **electrons are ejected instantaneously**.

**Facts that classical wave theory could not explain**

1. Emission occurs **only above a threshold frequency ν₀**, however intense the light below it.
2. Emission is **instantaneous** (< 10⁻⁹ s) — no time lag for energy accumulation.
3. The **kinetic energy** of ejected electrons depends on **frequency, not intensity**.
4. **Intensity** affects only the **number** of electrons, not their energy.

**Einstein's explanation.** Light consists of photons of energy hν. One photon transfers all its
energy to one electron. Part is used to overcome the binding energy (**work function φ = hν₀**)
and the rest appears as kinetic energy:

```
h ν  =  φ  +  ½ m v²max          i.e.      ½ m v²max = h(ν − ν₀)
```

A plot of maximum kinetic energy against frequency is a **straight line of slope h** and
x-intercept ν₀ — Millikan's experimental confirmation, and the reason Einstein received the 1921
Nobel Prize.

**Forensic and analytical relevance:** the operating principle of **photomultiplier tubes** and
**photodiodes** — the detectors in UV-Vis spectrophotometers, fluorimeters and scintillation
counters — and of **X-ray photoelectron spectroscopy (XPS)**.

---

## 5. Bohr's Theory of the Atom (1913)

**Postulates**

1. Electrons revolve around the nucleus in certain **stationary orbits** without radiating energy.
2. Only those orbits are allowed for which the **angular momentum is quantised**:
   **mvr = n(h/2π)**, n = 1, 2, 3…
3. Energy is emitted or absorbed **only when an electron jumps between orbits**:
   **ΔE = E₂ − E₁ = hν**.

**Derivation of the radius and energy (hydrogen-like atom, charge Ze)**

Coulombic attraction supplies the centripetal force:

```
   Z e²          m v²
──────────  =  ───────                    … (i)
 4πε₀ r²           r

Quantisation:   m v r = n h / 2π          … (ii)
```

Solving (i) and (ii) simultaneously:

```
         n² h² ε₀                                    n²
r  =  ───────────────      ⟹     rₙ = 0.529 × ──── Å      (for H, Z = 1)
        π m Z e²                                     Z


          Z² m e⁴                                       Z²
Eₙ = − ───────────────      ⟹     Eₙ = − 13.6 × ──── eV
        8 ε₀² n² h²                                     n²
```

**Spectral lines.** For a transition from n₂ to n₁:

```
 1                 ⎛  1       1  ⎞
─── = ν̄ = R Z²  ⎜ ───  −  ─── ⎟          R = 1.097 × 10⁷ m⁻¹  (Rydberg constant)
 λ                 ⎝ n₁²     n₂² ⎠
```

**Hydrogen series:** Lyman (n₁ = 1, UV), **Balmer** (n₁ = 2, visible), Paschen (n₁ = 3, IR),
Brackett (n₁ = 4), Pfund (n₁ = 5).

**Successes:** explained the hydrogen spectrum quantitatively and the concept of energy levels.
**Failures:** works only for one-electron systems; cannot explain fine structure, the Zeeman and
Stark effects, or the intensities of lines; and it violates the **uncertainty principle** by
assigning a definite orbit and momentum simultaneously.

---

## 6. De Broglie's Hypothesis (1924) — Matter Waves

**Statement.** Every moving particle has an associated wave. Reasoning by analogy with photons:

```
For a photon:   E = h ν = h c / λ    and   E = m c²
                                                            h        h
⟹  m c² = h c / λ  ⟹  λ = h / m c   ⟹  generally:   λ = ───── = ─────
                                                           m v        p
```

**The de Broglie equation: λ = h / mv = h / p**

- Wavelength is **inversely proportional to mass and velocity** — which is why matter waves are
  undetectable for macroscopic bodies (a 1 kg ball at 1 m s⁻¹ has λ ≈ 6.6 × 10⁻³⁴ m) but
  significant for electrons.
- For an electron accelerated through a potential V:
  **λ = h/√(2meV) ≈ 12.27/√V Å** — at 100 V, λ ≈ 1.23 Å, comparable to X-rays.

**De Broglie's justification of Bohr's second postulate.** A stable orbit must contain a whole
number of wavelengths (a standing wave):

```
2πr = n λ  =  n h / m v      ⟹      m v r = n h / 2π      ✓ (Bohr's quantisation condition)
```

**Applications:** the **electron microscope** (TEM and **SEM** — the short wavelength of
electrons gives resolution thousands of times better than light microscopy, which is why SEM-EDX
resolves gunshot residue particles); electron diffraction; and neutron diffraction.

---

## 7. Davisson and Germer Experiment (1927)

**Aim.** To provide experimental proof of de Broglie's matter waves.

**Apparatus and procedure.** Electrons from a heated tungsten filament are accelerated through a
known potential V, collimated into a fine beam, and directed at a **single crystal of nickel**.
A movable detector measures the intensity of scattered electrons as a function of scattering
angle φ.

**Observation.** At **54 V**, a sharp peak of scattered intensity appeared at **φ = 50°** — a
**diffraction maximum**, which only a wave can produce.

**Calculation — the two values agree**

```
From Bragg's law (nickel, d = 0.91 Å, n = 1, θ = 65°):
       λ = 2 d sin θ = 2 × 0.91 × sin 65°  =  1.65 Å

From de Broglie (V = 54 V):
       λ = 12.27 / √54  =  12.27 / 7.35  =  1.67 Å
```

**Conclusion.** The close agreement (1.65 Å vs 1.67 Å) confirmed that **electrons behave as
waves**, establishing wave–particle duality for matter. **G. P. Thomson** independently
demonstrated the same by transmitting electrons through thin metal foils, and shared the 1937
Nobel Prize with Davisson.

---

## 8. Heisenberg's Uncertainty Principle (1927)

**Statement.** It is impossible to determine **simultaneously and with arbitrary precision** both
the position and the momentum of a microscopic particle.

```
Δx · Δp  ≥  h / 4π            and equivalently        ΔE · Δt  ≥  h / 4π
```

**Physical basis.** Any measurement disturbs the system: to "see" an electron you must scatter at
least one photon from it, and that photon transfers momentum (the **Heisenberg gamma-ray
microscope** thought experiment). Using a shorter wavelength locates the electron better but
disturbs its momentum more.

**Consequences**

- The **Bohr orbit is untenable** — a precise radius and a precise momentum cannot coexist;
  orbits are replaced by **orbitals**, regions of *probability* described by the wave function ψ
  (Schrödinger, 1926), with |ψ|² giving the probability density (Born interpretation).
- It is significant only for microscopic particles: for a 1 g body, Δx·Δv ≈ 10⁻²⁸ m² s⁻¹ —
  utterly negligible.
- **ΔE·Δt ≥ h/4π** explains **natural line broadening** in spectra: a short-lived excited state
  necessarily has an uncertain energy, hence a broadened spectral line.

> **Numerical style question:** "The velocity of an electron is measured to a precision of
> 1 × 10⁵ m s⁻¹. Calculate the uncertainty in its position."
> Δx = h/(4π·m·Δv) = 6.626×10⁻³⁴ / (4 × 3.14 × 9.1×10⁻³¹ × 1×10⁵) = **5.8 × 10⁻¹⁰ m** — larger
> than the atom itself.

---

## 9. Electronic Spectra and Molecular Structure

### 9.1 Molecular orbitals and transitions

In a molecule, atomic orbitals combine into **bonding (σ, π)**, **non-bonding (n)** and
**antibonding (σ*, π*)** molecular orbitals. Absorption of UV-Vis radiation promotes an electron
from an occupied to an unoccupied orbital.

**Energy order of transitions (highest energy first):**

```
σ → σ*   >   n → σ*   >   π → π*   >   n → π*
```

| Transition | Energy / λ | Occurs in | Example |
|---|---|---|---|
| **σ → σ\*** | < 150 nm (vacuum UV) | Saturated hydrocarbons | Methane, ethane — not useful analytically |
| **n → σ\*** | 150–250 nm | Saturated compounds with lone pairs | Alcohols, ethers, amines, halides |
| **π → π\*** | 200–700 nm, **high ε** | Unsaturated systems | Alkenes, aromatics, carbonyls — the analytically useful band |
| **n → π\*** | 250–600 nm, **low ε** (forbidden) | C=O, C=N, N=O | Ketones near 280 nm |

### 9.2 Terms you must define

- **Chromophore** — a covalently unsaturated group responsible for absorption
  (C=C, C=O, N=N, NO₂, aromatic ring).
- **Auxochrome** — a saturated group with lone pairs which, when attached to a chromophore,
  alters the wavelength and intensity of absorption (—OH, —NH₂, —OR, —Cl).
- **Bathochromic shift (red shift)** — shift to **longer** wavelength.
- **Hypsochromic shift (blue shift)** — shift to **shorter** wavelength.
- **Hyperchromic effect** — increase in intensity (ε).
- **Hypochromic effect** — decrease in intensity.

### 9.3 Structural information from electronic spectra

- **Conjugation lowers the π → π\* gap**: each additional conjugated double bond shifts λ_max to
  longer wavelength and raises ε — extended conjugation is why dyes and many drugs are coloured.
  **Woodward–Fieser rules** allow λ_max of dienes and enones to be predicted from substituents.
- **Aromaticity** gives characteristic benzene bands (E₁ ~184 nm, E₂ ~204 nm, B-band ~254 nm with
  fine structure).
- **Solvent effects:** polar solvents cause a **red shift for π → π\*** and a **blue shift for
  n → π\*** (the lone pair is hydrogen-bonded and stabilised) — a diagnostic test for
  distinguishing the two.
- **pH effects:** protonation/deprotonation of auxochromes shifts spectra — the basis of many
  colour tests.

**Forensic significance:** the electronic spectrum gives class-level identification — of dyes and
inks in questioned documents, drugs in solution, coloured fibres by microspectrophotometry, and
explosives residues. It is quantitative through the **Beer–Lambert law** (Unit II) but is rarely
sufficient for individualisation on its own, so it is used as a screening technique before a
confirmatory method such as GC-MS.

---

## Quick Revision Summary

- **c = νλ; E = hν = hc/λ = hcν̄; ν̄ = 1/λ.** h = 6.626 × 10⁻³⁴ J s; c = 3 × 10⁸ m s⁻¹.
- Energy order of molecular levels: **electronic > vibrational > rotational**.
- **Planck:** energy is quantised, E = nhν; solved the ultraviolet catastrophe.
- **Photoelectric effect:** hν = φ + ½mv²; threshold frequency; KE depends on frequency, number
  on intensity; explains photomultiplier detectors.
- **Bohr:** mvr = nh/2π; rₙ = 0.529 n²/Z Å; Eₙ = −13.6 Z²/n² eV; Rydberg equation and the
  Lyman/Balmer/Paschen series. Fails for multi-electron atoms and violates uncertainty.
- **de Broglie: λ = h/mv**; justifies Bohr's quantisation via 2πr = nλ; basis of the electron
  microscope; λ = 12.27/√V Å for electrons.
- **Davisson–Germer:** 54 V, 50°, nickel crystal → λ = 1.65 Å (Bragg) vs 1.67 Å (de Broglie);
  proof of matter waves.
- **Heisenberg: Δx·Δp ≥ h/4π**; kills the orbit, gives the orbital; ΔE·Δt explains line broadening.
- **Transition energies:** σ→σ* > n→σ* > π→π* > n→π*. Chromophore absorbs; auxochrome modifies;
  bathochromic = red shift; hyperchromic = more intense.

## Key Terms

| Term | Meaning |
|---|---|
| Quantum / photon | The smallest discrete packet of radiant energy, E = hν |
| Work function (φ) | Minimum energy needed to eject an electron from a metal surface |
| Wavenumber (ν̄) | Waves per centimetre; directly proportional to energy |
| Stationary orbit | Bohr's non-radiating allowed electron orbit |
| Matter wave | The de Broglie wave associated with a moving particle |
| Orbital | Region of space where the probability of finding an electron is high |
| Chromophore | Unsaturated group responsible for absorption |
| Auxochrome | Substituent that modifies a chromophore's absorption |
| Bathochromic shift | Shift of λ_max to longer wavelength (red shift) |
| Resonance condition | Absorption occurs only when hν exactly equals ΔE of the transition |
