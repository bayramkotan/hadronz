# Changelog

## v0.0.4 — 2026-12-30

- `hdz`: short name of `hadronz` (PyPI, npm and crates.io packages).
- A complete command line: `gui` (module, step, language, theme, session, fullscreen), `update` (pip / pipx in
  place, `--check`, `--lab`, `--to`, `--pre`, `--dry-run`; portable builds can `--download` the new archive),
  `uninstall`, `shortcut create | remove | list` (Linux menu + desktop, Windows Start menu + desktop, macOS
  ~/Applications), `config list | get | set | reset | path | edit`, `doctor`, `paths`, `version -v`, `open`.
- Physics in the terminal: `particle`, `chain [--ions]`, `ring` (field, revolution, synchrotron loss, luminosity,
  pile-up), `event`, `higgs`, `decay`, `feynman`, `qcd alphas | pdf | lumi`, `cp`, `nu`, `future`.
- Learning in the terminal: `lesson`, `concept list | search | show`, `glossary`, interactive `quiz`.
- Headless `screenshot` and `report` (PDF) of any module; `session info | open`; `web open | build`.
- `--json`, `--lang` and `--no-color` on every command; `completion bash | zsh | fish | powershell [--install]`;
  `commands` prints the tree; docs/cli.md is generated from the parser (tools/make_cli_docs.py).
- Fix: the one-loop running of αs used 2π instead of 4π (QCD module and the new command); αs(1 TeV) is now 0.088.

## v0.0.3 — 2026-12-28

- Statistics Lab (`pip install "hadronz[lab]"`): HistFactory likelihoods computed with pyhf and MINUIT — fit with
  pulls, constraints and correlations; discovery significance (q₀, observed and Asimov-expected); CLs upper
  limits with q̃μ and ±1σ/±2σ expected bands; profile likelihood scans with 68 %/95 % intervals; pre- and
  post-fit impacts with a ranking. Asymptotic formulae or toy experiments.
- Scenario files in TOML, JSON or YAML: pyhf workspaces (e.g. HEPData likelihoods), counting experiments,
  channels written bin by bin with normfactor / normsys / histosys / shapesys / staterror / lumi, or the app's
  Higgs channels at any luminosity (projections with Asimov data).
- `hadronz lab run | example | info | export`; results.json, CSV tables, Markdown report and PNG figures;
  Python API (`hadronz.lab`) and a Jupyter notebook (examples/lab); user guide docs/lab.md.
- Module 13 in the app: model, pulls + correlations, scan, Brazil plot and impacts, computed in a worker thread;
  5 lesson steps, 8 new glossary concepts, 3 quiz questions; interface strings in all ten languages.
- Validation tests: Cowan formula, pyhf called directly, Asimov closure, toys vs asymptotics, workspace round trip.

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
