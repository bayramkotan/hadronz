<p align="center">
  <img src="https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/banner.png" alt="hadronz — particle physics, CERN and the LHC" width="100%">
</p>

<p align="center">
  <a href="https://pypi.org/project/hadronz/"><img src="https://img.shields.io/pypi/v/hadronz?label=PyPI&color=f5a524" alt="PyPI"></a>
  <a href="https://www.npmjs.com/package/hadronz"><img src="https://img.shields.io/npm/v/hadronz?label=npm&color=cb3837" alt="npm"></a>
  <a href="https://crates.io/crates/hadronz"><img src="https://img.shields.io/crates/v/hadronz?label=crates.io&color=e6852a" alt="crates.io"></a>
  <a href="https://pypi.org/project/hadronz/"><img src="https://img.shields.io/pypi/pyversions/hadronz?color=3fc1e6" alt="Python"></a>
  <a href="https://github.com/bayramkotan/hadronz/releases"><img src="https://img.shields.io/github/v/release/bayramkotan/hadronz?label=release&color=3ddc97" alt="release"></a>
  <a href="https://github.com/bayramkotan/hadronz/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-8a96ad" alt="MIT"></a>
</p>

<p align="center">
  <a href="https://bayramkotan.github.io/hadronz/"><b>Web edition</b></a> ·
  <a href="https://github.com/bayramkotan/hadronz/releases">Downloads</a> ·
  <a href="https://github.com/bayramkotan/hadronz/blob/main/docs/lab.md">Statistics Lab guide</a> ·
  <a href="https://github.com/bayramkotan/hadronz/blob/main/docs/cli.md">Command reference</a> ·
  <a href="#türkçe">Türkçe</a>
</p>

---

**hadronz** teaches particle physics the way it is done at CERN: you follow one proton from a hydrogen bottle into
the LHC, watch collisions in real detector geometries, see the Higgs peak grow out of the data — and then run the
same kind of likelihood analysis the experiments publish.

- **Learn** — thirteen modules of guided lessons. Every element on screen is clickable and opens a concept card;
  every number comes from a real calculation (PDG 2024, CERN design values).
- **Analyse** — a statistics lab on the tools physicists use: HistFactory likelihoods with pyhf and MINUIT,
  discovery significance, CLs limits with expected bands, profile likelihood scans and impact rankings.
- **Anywhere** — a desktop app for Windows, macOS and Linux, a complete command line (`hdz`), the same physics
  core for Node and Rust, a native Rust window and a web edition that runs in the browser.

<p align="center">
  <img src="https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/event-display.png" alt="Collision and detector module" width="92%">
</p>

## Install

| | command | then |
|---|---|---|
| **Desktop app** | `pip install hadronz` | `hdz` (or `hadronz`) · `hdz shortcut create` adds menu and desktop icons |
| **+ Statistics Lab** | `pip install "hadronz[lab]"` | `hdz lab example higgs -o higgs.toml && hdz lab run higgs.toml` |
| **Isolated install** | `pipx install "hadronz[lab]"` | the same commands; `hdz update` keeps it current |
| **Portable** | [GitHub releases](https://github.com/bayramkotan/hadronz/releases) | unzip and run — no Python needed |
| **Node** | `npm install -g hadronz` | `hdz higgs 10.1` · `require("hadronz")` |
| **Rust** | `cargo install hadronz` | `hdz chain` · with `--features gui`: `hadronz-gui` |
| **Browser** | — | [bayramkotan.github.io/hadronz](https://bayramkotan.github.io/hadronz/) |

Python 3.10 or newer. `hdz doctor` checks an installation and prints the fix for anything missing.

## A tour

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/cern-complex.png" alt="CERN complex"><br><sub><b>CERN Complex</b> — Linac4 → PS Booster → PS → SPS → LHC with live energy, γ and field; the lead-ion path too</sub></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/higgs-discovery.png" alt="Higgs discovery"><br><sub><b>Higgs Discovery</b> — five channels fill up with luminosity, from the 2011 hints to the discovery of 4 July 2012</sub></td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/statistics-lab.png" alt="Statistics lab"><br><sub><b>Statistics Lab</b> — the CLs “Brazil” plot of a two-channel analysis, computed with pyhf</sub></td>
    <td><img src="https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/statistics-lab-impacts.png" alt="Impacts"><br><sub><b>Impact ranking</b> — which systematic uncertainty moves the signal strength most</sub></td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/qcd-proton.png" alt="QCD"><br><sub><b>QCD & the Proton</b> — partons, the energy that really collides, the running of αs</sub></td>
    <td><img src="https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/neutrino-oscillations.png" alt="Neutrinos"><br><sub><b>Neutrino Oscillations</b> — three-flavour PMNS against the baselines of real experiments</sub></td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/rust-window.png" alt="Rust window"><br><sub><b>Native Rust window</b> — event display, Higgs channels and the CERN chain in egui</sub></td>
    <td><img src="https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/web-edition.png" alt="Web edition"><br><sub><b>Web edition</b> — one HTML file built from the Node core</sub></td>
  </tr>
</table>

## Thirteen modules

| # | Module | What you do |
|---|---|---|
| 01 | **Standard Model** | 17 elementary particles as cards (mass, charge, spin, decays, who discovered them where), the mass ladder over 12 orders of magnitude, antimatter |
| 02 | **Hadron Workshop** | Build hadrons from quarks; colour charge must balance; charge, baryon number, strangeness — and why 99 % of the proton's mass is binding energy |
| 03 | **CERN Complex** | One proton from a hydrogen bottle into the LHC: energy, γ, speed, "race to the Moon" lag, revolution frequency, dipole field; lead ions via Linac3 and LEIR; ISOLDE, n_TOF, AD/ELENA, North Area, AWAKE; the timeline to LS3 and the HL-LHC |
| 04 | **LHC Ring** | Octants and counter-rotating bunch trains, the twin-aperture dipole, p = 0.3·B·ρ, luminosity and pile-up, synchrotron radiation of protons against LEP's electrons |
| 05 | **Collision & Detector** | An event generator (H→γγ, H→4ℓ, Z, W, tt̄, J/ψ, dijets, minimum bias) with pile-up in CMS-, ATLAS-, ALICE- and LHCb-like detectors: helices, curlers, secondary vertices, calorimeters, muon chambers, MET, trigger, invariant masses; x–y, r–z, η–φ and 3D views |
| 06 | **Higgs Discovery** | γγ, 4ℓ, WW, ττ and bb̄ spectra growing with luminosity, sideband fit, p₀ scan, 3σ / 5σ, combination and a χ² mass fit |
| 07 | **Feynman Diagrams** | Twelve diagrams drawn line by line with flowing particles, from QED to H→ZZ*→4ℓ |
| 08 | **Decay & Time** | The live decay law, cosmic muons and time dilation, decay lengths against detector layers, the lifetime ladder, a B⁰ decay chain |
| 09 | **QCD & the Proton** | Valence, sea and gluons, parton densities, √ŝ, gluon–gluon luminosity at 13.6 vs 100 TeV, asymptotic freedom |
| 10 | **Matter & Antimatter** | Sakharov's conditions, B⁰ and B⁰ₛ oscillations, the time-dependent CP asymmetry and the CKM triangle |
| 11 | **Neutrino Oscillations** | The solar neutrino problem, PMNS oscillations at the KamLAND, JUNO, T2K, NOvA, DUNE and Super-K baselines, mass ordering |
| 12 | **HL-LHC & FCC** | The 90.7 km FCC ring to scale, collider comparison, FCC-ee synchrotron loss, the dipole field each machine needs |
| 13 | **Statistics Lab** | The likelihood behind every LHC result: model, fit with pulls and correlations, scan, Brazil plot, impacts |

Also: a glossary of 111 concepts (each with a plain-language version), a quiz of 43 questions, lesson sessions
(`.hadronz`) and PDF lesson reports, five themes, and an interface in ten languages — Türkçe, English,
Azərbaycanca, Deutsch, Français, Español, Русский, العربية, فارسی, 中文 (right-to-left for Arabic and Persian;
lesson texts in Turkish and English).

## Statistics Lab

Binned likelihood analyses in the HistFactory form, computed with [pyhf](https://pyhf.readthedocs.io) and
MINUIT and following the LHC conventions: q₀ for discovery, CLs with q̃μ for limits, the asymptotic formulae of
Cowan, Cranmer, Gross and Vitells or toy experiments. One scenario file describes the model and the tasks
(`hdz lab example shape` writes this one, with a few more systematics):

```toml
[analysis]
name = "Two-channel shape analysis"

[[channels]]
name = "signal_region"
data = [53, 65, 74, 61, 50]

[[channels.samples]]
name = "signal"
yields = [2.0, 8.0, 15.0, 8.0, 2.0]
modifiers = [ { type = "normfactor", name = "mu" }, { type = "normsys", name = "xs_signal", unc = 0.08 } ]

[[channels.samples]]
name = "background"
yields = [50.0, 55.0, 57.0, 54.0, 49.0]
modifiers = [ { type = "normsys", name = "bkg_norm", unc = 0.05 } ]

[tasks]
run = ["fit", "discovery", "limit", "scan", "impacts"]
```

```
$ hdz lab run shape.toml -o results
fit        mu = 1.086 ± 0.505
discovery  Z_obs = 2.26 σ (p0 1.20e-02)   Z_exp = 2.08 σ
limit      95% CL  obs 1.979   exp 0.976 [0.692, 1.390] ±1σ  [0.512, 1.933] ±2σ
scan       68%: [0.593, 1.610]   95%: [0.139, 2.154]
impacts    bkg_norm 0.191, xs_signal 0.094, jes 0.026, lumi 0.019

wrote 10 files to results/: results.json, workspace.json, fit.csv, limit.csv, scan.csv, impacts.csv,
report.md, limit_brazil.png, scan.png, impacts.png
```

The model can also be any pyhf JSON workspace — a published likelihood from HEPData runs as it is — a counting
experiment, or the app's Higgs channels at any luminosity, including HL-LHC projections with Asimov data. The
same scenario runs from Python and Jupyter:

```python
from hadronz import lab
res = lab.run(lab.Scenario.load("shape.toml"))
lab.write(res, "results")
```

Every model is exported as a standard pyhf workspace, so each result can be reproduced with pyhf alone. The test
suite checks the discovery significance against the closed formula, the limits against pyhf called directly and
toy experiments against the asymptotic formulae. Guide: [docs/lab.md](https://github.com/bayramkotan/hadronz/blob/main/docs/lab.md) ·
notebook: [examples/lab/hadronz_lab.ipynb](https://github.com/bayramkotan/hadronz/blob/main/examples/lab/hadronz_lab.ipynb).

## Command line

`hdz` is the short name of `hadronz`. Without a command it opens the app; with one, everything is available in
the terminal, most of it with `--json` output for scripts:

```
hdz gui --page higgs --step 4 --lang en      open a module at a lesson step (--theme, --session, --fullscreen)
hdz update                                  update in place (pip / pipx); --check, --lab, --to VERSION
hdz shortcut create                         application menu and desktop shortcut (Linux, Windows, macOS)
hdz doctor · hdz config set lang en · hdz paths
hdz particle H                              PDG 2024 data; --kind lepton, --search higgs
hdz chain --ions                            the CERN chain for protons or lead ions
hdz ring --energy 6800                      field, revolution, synchrotron loss, luminosity, pile-up
hdz event --process h_4l --detector atlas   one collision, reconstructed
hdz higgs --lumi 10.1                       significance per channel, combination, mass fit
hdz decay B0 --p 20 · hdz qcd alphas · hdz cp --meson Bs · hdz nu experiments · hdz future fcc-ee
hdz lesson higgs · hdz concept show cls · hdz quiz --topic lab
hdz screenshot detector --step 9 -o d.png   any module as PNG, no window needed (hdz report → PDF)
hdz lab run analysis.toml                   statistics lab
hdz completion bash --install               tab completion for bash, zsh, fish, PowerShell
hdz commands                                the whole command tree
```

```
$ hdz ring --energy 6800
Ring: protons at 6.8 TeV (ρ = 2803.95 m, C = 26658.9 m)
  γ                     7247.36
  β                     0.999999990481
  c − v                 2.854 m/s
  dipole field          8.0894 T
  revolution            11,245.5 Hz
  synchrotron loss      5.935 keV per turn
  luminosity            1.976e+34 cm⁻² s⁻¹
  pile-up μ             57.1
  beam size at IP       10.17 μm
  stored energy / beam  322 MJ
  Higgs bosons / hour   3,913
```

Full reference: [docs/cli.md](https://github.com/bayramkotan/hadronz/blob/main/docs/cli.md).

## Node, Rust and the browser

The physics core — random generator, kinematics, particle table, accelerator chain, event generator and Higgs
pseudo-data — exists in Python, JavaScript and Rust. All three draw random numbers in the same order, so the same
seed gives the same collision everywhere (`tests/golden.json` checks it).

```js
const H = require("hadronz");
const ev = H.generate("h_gg", 1, 20);            // process, seed, pile-up
console.log(H.summary(ev).prompt_mass);           // 125.2 GeV
```

```rust
let ev = hadronz::generate("h_4l", 7, 0, true);  // process, seed, pile-up, underlying event
println!("{:.1} GeV", hadronz::prompt_mass(&ev));
```

The web edition is the Node core with a canvas front end in a single HTML file:
[bayramkotan.github.io/hadronz](https://bayramkotan.github.io/hadronz/) — also attached to every release.

## Physics and data

Particle data: PDG Review of Particle Physics 2024. Accelerator values: CERN (LHC Design Report, LIU). Detector
radii: CMS, ATLAS, ALICE and LHCb technical papers. Future colliders: the May 2026 update of the European
Strategy for Particle Physics (FCC-ee preferred; decision targeted for 2028). The event generator and the Higgs
pseudo-data are teaching models: the Higgs yields are tuned so that, as for each experiment in 2012, the diphoton
channel reaches about 4σ and the combination about 5σ near 10 fb⁻¹. The Statistics Lab computes with pyhf and
can be used for real analyses.

## Roadmap

| version | job |
|---|---|
| ✓ 0.0.3 | Statistics Lab (pyhf) |
| ✓ 0.0.4 | `hdz` command line, shortcuts, `hdz update` |
| 0.0.5 | Real data: CERN Open Data NanoAOD with uproot, awkward and hist, straight into the lab model |
| 0.0.6 | Event generation and fast simulation: LHE / HepMC readers, a Delphes-like detector |
| 0.0.7 | Accelerator physics: Twiss functions, particle tracking, MAD-X-like lattices |

## Development

```
git clone https://github.com/bayramkotan/hadronz && cd hadronz
pip install -e ".[dev,lab]"
QT_QPA_PLATFORM=offscreen python -m pytest -q        # Python: core, app, lab, command line
node js/test.js                                      # Node port against the golden file
cargo test                                           # Rust port against the golden file
cargo run --features gui --bin hadronz-gui           # native window
python tools/build_web.py                            # web edition → web/dist/index.html
```

Releases are built and published by GitHub Actions: PyPI (Trusted Publishing), npm, crates.io, portable builds
and GitHub Pages.

## Türkçe

**hadronz**, parçacık fiziğini CERN'de yapıldığı gibi öğretir: bir protonu hidrojen tüpünden LHC'ye kadar
izlersiniz, çarpışmaları gerçek dedektör geometrilerinde görürsünüz, Higgs tepesinin veriden doğuşunu izlersiniz —
sonra deneylerin yayımladığı türden olabilirlik analizini kendiniz yaparsınız.

- **Öğren** — on üç modül, adım adım dersler; ekrandaki her öğe tıklanınca kavram kartı açar.
- **Analiz et** — İstatistik Lab: pyhf ile uydurma, keşif anlamlılığı, CLs üst limitleri, taramalar, etki
  sıralaması; senaryo dosyaları, Jupyter ve HEPData olabilirlikleri.
- **Her yerde** — Windows, macOS ve Linux masaüstü uygulaması, `hdz` komut satırı, Node ve Rust paketleri,
  yerel Rust penceresi ve tarayıcıda çalışan web sürümü.

```
pip install "hadronz[lab]"      # kurulum
hdz                             # uygulamayı aç
hdz shortcut create             # menü ve masaüstü kısayolu
hdz update                      # güncelle
```

Dersler, sözlük ve sınav Türkçe ve İngilizce; arayüz on dilde.

---

<p align="center"><sub>MIT © Bayram Kotan · <a href="https://bayramkotan.com">bayramkotan.com</a></sub></p>
