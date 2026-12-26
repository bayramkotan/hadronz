# Changelog

## v0.0.2 — 2026-12-26

- Four new modules with lessons: QCD & the Proton, Matter & Antimatter, Neutrino Oscillations, HL-LHC & FCC
  (95 lesson steps in all).
- Detector: ALICE-like (TPC, 0.5 T) and LHCb-like (forward spectrometer) geometries, endcaps in the r–z view,
  rotatable 3D view, vertex magnifier, click a jet to list its particles.
- Higgs: H→WW, H→ττ and VH, H→bb̄ channels, combination of all channels, χ² mass fit with uncertainty; the
  channel model is shared by Python, Node and Rust (data/higgs_channels.json).
- CERN Complex: lead-ion path (Linac3 → LEIR → PS → SPS → LHC) with live readouts; ISOLDE, n_TOF, AD/ELENA,
  North Area and AWAKE in detail.
- Glossary 103 concepts, quiz 40 questions; FCC text follows the May 2026 European Strategy update.
- Sessions (.hadronz) and PDF lesson reports.
- Interface in ten languages (az, de, fr, es, ru, ar, fa, zh added; right-to-left for ar and fa).
- Native Rust window (`cargo install hadronz --features gui`, binary `hadronz-gui`) and a web edition built
  from the Node core, published to GitHub Pages and attached to each release.
- Screenshots in the README.

## v0.0.1 — 2026-12-12

First release.

- Eight modules with guided lessons (71 steps in all), Turkish and English: Standard Model, Hadron Workshop,
  CERN Complex, LHC Ring, Collision & Detector, Higgs Discovery, Feynman Diagrams, Decay & Time.
- Glossary of 81 concepts with plain-language versions; quiz with 28 questions.
- Event generator (10 processes, pile-up, b-hadron flight) and CMS-like / ATLAS-like detector simulation
  with reconstruction; x–y, r–z and η–φ views; JSON export.
- Higgs pseudo-data in the γγ and 4ℓ channels with sideband fit, residuals and p₀ scan.
- Five themes, bundled fonts, text scaling, menus, settings, update check, PNG export.
- Node and Rust ports of the physics core with golden tests; CLI in all three.
