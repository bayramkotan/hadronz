# hadronz

**Particle physics, CERN and the LHC — learn by simulation.**
A desktop app (Python + PySide6) with guided, step-by-step lessons in Turkish and English, plus the same
physics core for Node and Rust.

```
pip install hadronz        # desktop app:  hadronz
npm install -g hadronz     # Node CLI:     hadronz higgs 10.1
cargo install hadronz      # Rust CLI:     hadronz chain
```

Portable builds for Windows, macOS and Linux are attached to every
[GitHub release](https://github.com/bayramkotan/hadronz/releases).

## Modules

| # | Module | What you do |
|---|--------|-------------|
| 01 | **Standard Model** | 17 elementary particles as cards (mass, charge, spin, decays, who discovered them where), the mass ladder over 12 orders of magnitude, antimatter |
| 02 | **Hadron Workshop** | Build hadrons from quarks and antiquarks; colour charge must balance; charge, baryon number, strangeness, and how 99% of the proton's mass is binding energy |
| 03 | **CERN Complex** | Follow one proton from a hydrogen bottle through Linac4, the PS Booster, PS, SPS and into the LHC — live energy, γ, speed, "race to the Moon" lag, revolution frequency, dipole field; experiments, other facilities and the timeline up to LS3 and the HL-LHC |
| 04 | **LHC Ring** | Octants and two counter-rotating bunch trains, the twin-aperture dipole cross-section, energy ↔ field (p = 0.3·B·ρ), luminosity and pile-up calculator, synchrotron radiation of protons vs electrons (LEP) |
| 05 | **Collision & Detector** | A small event generator (H→γγ, H→4ℓ, Z, W, tt̄, J/ψ, dijets, minimum bias) with pile-up, run through CMS-like or ATLAS-like detectors with real radii: helical tracks, curlers, b-jet secondary vertices, ECAL/HCAL deposits, muon chambers, MET, trigger, reconstruction and invariant masses; x–y, r–z and η–φ views |
| 06 | **Higgs Discovery** | γγ and 4-lepton spectra fill up with luminosity (2011 hints → 4 July 2012 → beyond), sideband background fit, residuals, local p₀ scan, 3σ / 5σ |
| 07 | **Feynman Diagrams** | Twelve diagrams drawn line by line, with particles flowing: QED, beta and muon decay, Drell–Yan, W production, gluon exchange, tt̄, gluon fusion, VBF, H→γγ, H→ZZ*→4ℓ |
| 08 | **Decay & Time** | Live Monte Carlo of the decay law, cosmic muons and time dilation, decay lengths at the LHC against detector layers, the lifetime ladder (27 orders of magnitude), a B⁰ decay chain |

Plus a **glossary** of 81 concepts (each with a plain-language version) and a **quiz**. Every element on screen
is clickable and opens a concept card. Five themes, bundled Inter / Space Grotesk / JetBrains Mono fonts,
text scaling, full menus, settings and update check.

## Command line

```
hadronz particle H          # PDG 2024 data, decays, discovery
hadronz chain               # CERN accelerator chain
hadronz event --process h_4l --seed 3 --pileup 20 --detector atlas [--json]
hadronz higgs --lumi 10.1   # significance of the pseudo-data
```

## Physics and data

Particle data: PDG Review of Particle Physics 2024. Accelerator values: CERN (LHC Design Report, LIU).
Detector radii: CMS and ATLAS technical papers. The event generator and the Higgs pseudo-data are simplified
teaching models: the Higgs yields are tuned so that, as for each experiment in 2012, the diphoton channel
reaches about 4σ and the combination about 5σ near 10 fb⁻¹.

The Python, Node and Rust cores share one random generator (mulberry32) and draw random numbers in the same
order, so the same seed gives the same collision everywhere; `tests/golden.json` checks it.

## Türkçe

hadronz; parçacık fiziğini, CERN'i ve LHC'yi adım adım derslerle, tıklanabilir kavram kartlarıyla ve gerçek
değerlerle çalışan simülasyonlarla öğreten bir masaüstü uygulamasıdır. Arayüz Türkçe ve İngilizcedir.

## Development

```
pip install -e ".[dev]"
QT_QPA_PLATFORM=offscreen python -m pytest -q
node js/test.js
cargo test
```

MIT © Bayram Kotan
