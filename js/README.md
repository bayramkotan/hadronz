<p align="center">
  <img src="https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/banner.png" alt="hadronz" width="100%">
</p>

<p align="center">
  <a href="https://www.npmjs.com/package/hadronz"><img src="https://img.shields.io/npm/v/hadronz?label=npm&color=cb3837" alt="npm"></a>
  <a href="https://pypi.org/project/hadronz/"><img src="https://img.shields.io/pypi/v/hadronz?label=desktop%20app%20(PyPI)&color=f5a524" alt="PyPI"></a>
  <a href="https://github.com/bayramkotan/hadronz/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-8a96ad" alt="MIT"></a>
</p>

# hadronz for Node

The physics core of [hadronz](https://github.com/bayramkotan/hadronz) — particle physics, CERN and the LHC — for
JavaScript: a seeded collision generator, relativistic kinematics, the PDG 2024 particle table, the CERN
accelerator chain and the Higgs pseudo-data of the 2012 discovery. No dependencies; the same seed gives the same
collision as the Python and Rust versions.

```
npm install hadronz          # library
npm install -g hadronz       # command line: hdz (or hadronz)
```

## Command line

```
$ hdz higgs 10.1
L = 10.1 fb^-1   gg 4.10   4l 3.23   ww 2.18   tautau 2.55   bb 2.43   (sigma)   gamma-gamma + 4l 5.22   all 6.66

hdz particle H               PDG data of one particle (hdz particle list: all)
hdz chain                    Linac4 → PS Booster → PS → SPS → LHC: energy, γ, speed, field
hdz event h_4l 7 20          one collision: process, seed, pile-up
hdz higgs 30                 Higgs significance at a luminosity (fb⁻¹)
```

## Library

```js
const H = require("hadronz");

// a collision: process, seed, pile-up
const ev = H.generate("h_gg", 1, 20);
const s = H.summary(ev);
console.log(s.n_final, s.n_charged, s.prompt_mass.toFixed(1));      // … 125.2

// particles (PDG 2024)
const higgs = H.particle("H");
console.log(higgs.mass, higgs.decays.slice(0, 3));

// the accelerator chain and kinematics
for (const st of H.accel.chainTable()) console.log(st.key, st.ek, st.gamma, st.field);
const p4 = H.kin.fromPtEtaPhiM(45, 0.8, 1.2, 0.105);
console.log(H.kin.mass(p4), H.kin.eta(p4));

// the Higgs discovery, channel by channel
const hist = H.higgs.history("gg");
const counts = H.higgs.countsAt(hist, "gg", 10.1);
console.log(H.higgs.significance("gg", counts, 10.1));               // ≈ 4.1 σ
```

Processes: `H.PROCESSES` — H→γγ, H→ZZ*→4ℓ, Z→μμ, Z→ee, W→μν, W→eν, tt̄, J/ψ→μμ, QCD dijets, minimum bias.
Higgs channels: `H.HIGGS.ORDER` — γγ, 4ℓ, WW, ττ, bb̄.

## The rest of hadronz

The desktop app (thirteen modules of lessons, detector displays, the statistics lab with pyhf) is the Python
package: `pip install "hadronz[lab]"`. The web edition runs in the browser:
[bayramkotan.github.io/hadronz](https://bayramkotan.github.io/hadronz/). The Rust crate is `hadronz` on
crates.io.

MIT © Bayram Kotan
