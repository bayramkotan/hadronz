# hadronz

**Particle physics, CERN and the LHC — learn by simulation, then analyse like the experiments.**
A desktop app (Python + PySide6) with thirteen modules of guided, step-by-step lessons, a **statistics lab** for
research use (HistFactory likelihoods with pyhf: fits, discovery significance, CLs limits, scans, impacts), and
the same physics core for Node, Rust (with a native window) and the browser.

![Collision & Detector](https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/event-display.png)

```
pip install hadronz                        # desktop app:    hdz  (or hadronz)
pip install "hadronz[lab]"                 # + statistics:   hdz lab run analysis.toml
npm install -g hadronz                     # Node CLI:       hadronz higgs 10.1
cargo install hadronz                      # Rust CLI:       hadronz chain
cargo install hadronz --features gui       # native window:  hadronz-gui
```

Portable builds for Windows, macOS and Linux (the PySide6 app and the Rust window) are attached to every
[GitHub release](https://github.com/bayramkotan/hadronz/releases). The **web edition** runs in the browser:
<https://bayramkotan.github.io/hadronz/> (also attached to each release as a single HTML file).

| | |
|---|---|
| ![CERN Complex](https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/cern-complex.png) | ![Higgs Discovery](https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/higgs-discovery.png) |
| ![QCD & the Proton](https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/qcd-proton.png) | ![Neutrino Oscillations](https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/neutrino-oscillations.png) |
| ![Rust window](https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/rust-window.png) | ![Web edition](https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/web-edition.png) |

## Modules

| # | Module | What you do |
|---|--------|-------------|
| 01 | **Standard Model** | 17 elementary particles as cards (mass, charge, spin, decays, who discovered them where), the mass ladder over 12 orders of magnitude, antimatter |
| 02 | **Hadron Workshop** | Build hadrons from quarks and antiquarks; colour charge must balance; charge, baryon number, strangeness, and how 99% of the proton's mass is binding energy |
| 03 | **CERN Complex** | Follow one proton from a hydrogen bottle through Linac4, the PS Booster, PS, SPS and into the LHC — live energy, γ, speed, "race to the Moon" lag, revolution frequency, dipole field; the lead-ion path (Linac3 → LEIR → PS → SPS → LHC); ISOLDE, n_TOF, AD/ELENA, North Area, AWAKE; the timeline up to LS3 and the HL-LHC |
| 04 | **LHC Ring** | Octants and two counter-rotating bunch trains, the twin-aperture dipole cross-section, energy ↔ field (p = 0.3·B·ρ), luminosity and pile-up calculator, synchrotron radiation of protons vs electrons (LEP) |
| 05 | **Collision & Detector** | A small event generator (H→γγ, H→4ℓ, Z, W, tt̄, J/ψ, dijets, minimum bias) with pile-up, run through CMS-, ATLAS-, ALICE- (TPC) or LHCb-like (forward spectrometer) detectors with real radii: helical tracks, curlers, b-jet secondary vertices with a vertex magnifier, endcaps, ECAL/HCAL deposits, muon chambers, MET, trigger, reconstruction and invariant masses; x–y, r–z, η–φ and a rotatable 3D view; click a jet to list its particles |
| 06 | **Higgs Discovery** | γγ, 4ℓ, WW, ττ and bb̄ spectra fill up with luminosity (2011 hints → 4 July 2012 → beyond), sideband background fit, residuals, local p₀ scan, 3σ / 5σ, combined significance and a χ² mass fit with its uncertainty |
| 07 | **Feynman Diagrams** | Twelve diagrams drawn line by line, with particles flowing: QED, beta and muon decay, Drell–Yan, W production, gluon exchange, tt̄, gluon fusion, VBF, H→γγ, H→ZZ*→4ℓ |
| 08 | **Decay & Time** | Live Monte Carlo of the decay law, cosmic muons and time dilation, decay lengths at the LHC against detector layers, the lifetime ladder (27 orders of magnitude), a B⁰ decay chain |
| 09 | **QCD & the Proton** | Inside the proton (valence, sea, gluons), parton distributions, the energy that really collides (√ŝ), gluon–gluon luminosity at 13.6 vs 100 TeV, the running of αs and asymptotic freedom |
| 10 | **Matter & Antimatter** | Sakharov's conditions, B⁰ and B⁰ₛ oscillations, the time-dependent CP asymmetry (sin 2β) and the CKM unitarity triangle |
| 11 | **Neutrino Oscillations** | The solar neutrino problem, three-flavour PMNS oscillations against the baselines of real experiments (KamLAND, JUNO, T2K, NOvA, DUNE, Super-K), mass ordering |
| 12 | **HL-LHC & FCC** | LHC and the 90.7 km FCC ring to scale, collider comparison, FCC-ee synchrotron loss per stage, the dipole field each machine needs (the May 2026 European Strategy update; FCC-ee decision targeted for 2028) |
| 13 | **Statistics Lab** | The likelihood behind every LHC result: HistFactory models (stacked templates and data), the fit with pulls and correlations, the profile likelihood scan, the CLs "Brazil" plot and the impact ranking — computed with pyhf and MINUIT on example or your own scenarios (see below) |

Plus a **glossary** of 111 concepts (each with a plain-language version) and a **quiz** of 43 questions. Every
element on screen is clickable and opens a concept card. Lessons can be saved and reopened as `.hadronz`
sessions, and any module can be printed as a **PDF lesson report** (current view, every step, its concepts).
Five themes, bundled Inter / Space Grotesk / JetBrains Mono fonts, text scaling, full menus, settings and update
check.

Interface languages: Türkçe, English, Azərbaycanca, Deutsch, Français, Español, Русский, العربية, فارسی, 中文
(right-to-left layout for Arabic and Persian). Lesson, glossary and quiz texts are in Turkish and English;
other languages show the English texts.

## Statistics Lab (research use)

![Statistics Lab](https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/statistics-lab.png)

`pip install "hadronz[lab]"` adds `hadronz.lab`: binned likelihood analyses in the HistFactory form, computed
with [pyhf](https://pyhf.readthedocs.io) and MINUIT, following the LHC conventions (q₀ for discovery, CLs with
q̃μ for limits, asymptotic formulae of Cowan et al. 2011 or toy experiments). A **scenario file** (TOML, JSON or
YAML) names the model and the tasks:

```toml
[analysis]
name = "Two-channel shape analysis"

[[channels]]
name = "signal_region"
data = [53, 65, 74, 61, 50]
[[channels.samples]]
name = "signal"
yields = [2.0, 8.0, 15.0, 8.0, 2.0]
modifiers = [ { type = "normfactor", name = "mu" }, { type = "normsys", name = "xs", unc = 0.08 } ]
[[channels.samples]]
name = "background"
yields = [50.0, 55.0, 57.0, 54.0, 49.0]
modifiers = [ { type = "normsys", name = "bkg_norm", unc = 0.05 } ]

[tasks]
run = ["fit", "discovery", "limit", "scan", "impacts"]
```

The model can also be any pyhf JSON workspace (for example a published likelihood from HEPData), a counting
experiment, or the app's Higgs channels at any luminosity (2011, 2012, HL-LHC projections). The same scenario
runs in the terminal, in Python / Jupyter and in module 13 of the app:

```
hadronz lab example higgs -o higgs.toml       # also: counting, shape, hl-lhc, workspace
hadronz lab run higgs.toml -o results         # results.json, CSV tables, report.md, PNG figures
hadronz lab export higgs.toml -o ws.json      # the model as a standard pyhf workspace
```

```python
from hadronz import lab
res = lab.run(lab.Scenario.load("higgs.toml"))
lab.write(res, "results")
```

Every result can be reproduced with pyhf alone from the exported workspace; the tests check the discovery
significance against the closed formula, the limits against pyhf called directly and toys against asymptotics.
Full reference: [docs/lab.md](https://github.com/bayramkotan/hadronz/blob/main/docs/lab.md); notebook:
[examples/lab/hadronz_lab.ipynb](https://github.com/bayramkotan/hadronz/blob/main/examples/lab/hadronz_lab.ipynb).

## Command line

`hdz` is the short name of `hadronz`. Without a command it opens the app; with one, everything the app does is
available in the terminal, most of it with `--json` output:

```
hdz gui --page higgs --step 4 --lang en      open a module at a lesson step (also --theme, --session, --fullscreen)
hdz update                                  update in place (pip / pipx); --check, --lab, --to 0.0.3, --dry-run
hdz shortcut create                         application menu + desktop shortcut (Linux, Windows, macOS)
hdz doctor                                  check the installation and print the fixes
hdz config set lang en                      settings (list, get, set, reset, path, edit)
hdz particle H                              PDG 2024 data; --kind lepton, --search higgs
hdz chain --ions                            CERN chain for protons or lead ions
hdz ring --energy 6800                      field, revolution, synchrotron loss, luminosity, pile-up
hdz event --process h_4l --detector atlas   one collision, reconstructed
hdz higgs --lumi 10.1                       significance per channel, combination, mass fit
hdz decay B0 --p 20                         time dilation and decay length
hdz qcd alphas | pdf | lumi                 running αs, parton densities, gg luminosity ratio
hdz cp --meson Bs · hdz nu experiments · hdz future fcc-ee
hdz lesson higgs · hdz concept show cls · hdz quiz --topic lab
hdz screenshot detector --step 9 -o d.png   PNG of any module, no window needed (also: hdz report → PDF)
hdz lab run analysis.toml                   statistics lab (pip install "hadronz[lab]")
hdz completion bash --install               tab completion (bash, zsh, fish, powershell)
hdz commands                                the whole command tree
```

Full reference: [docs/cli.md](https://github.com/bayramkotan/hadronz/blob/main/docs/cli.md). The Node and Rust
packages install `hdz` too, for their command lines.

## Physics and data

Particle data: PDG Review of Particle Physics 2024. Accelerator values: CERN (LHC Design Report, LIU).
Detector radii: CMS and ATLAS technical papers. The event generator and the Higgs pseudo-data are simplified
teaching models: the Higgs yields are tuned so that, as for each experiment in 2012, the diphoton channel
reaches about 4σ and the combination about 5σ near 10 fb⁻¹.

The Python, Node and Rust cores share one random generator (mulberry32) and draw random numbers in the same
order, so the same seed gives the same collision everywhere; `tests/golden.json` checks it.

## Türkçe

hadronz; parçacık fiziğini, CERN'i ve LHC'yi adım adım derslerle, tıklanabilir kavram kartlarıyla ve gerçek
değerlerle çalışan simülasyonlarla öğreten bir masaüstü uygulamasıdır. On üç modül; dersler Türkçe ve
İngilizce, arayüz on dilde. İstatistik Lab (`pip install "hadronz[lab]"`) deneylerin kullandığı olabilirlik
analizlerini (pyhf ile uydurma, keşif anlamlılığı, CLs üst limitleri, taramalar, etkiler) senaryo dosyalarıyla
araştırma düzeyinde yapar. Aynı çekirdek Node, Rust (yerel pencere) ve tarayıcıda da çalışır.

## Development

```
pip install -e ".[dev]"
QT_QPA_PLATFORM=offscreen python -m pytest -q
node js/test.js
cargo test
cargo run --features gui --bin hadronz-gui     # native window
python tools/build_web.py                      # web edition -> web/dist/index.html
```

MIT © Bayram Kotan
