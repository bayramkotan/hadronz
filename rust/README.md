<p align="center">
  <img src="https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/banner.png" alt="hadronz" width="100%">
</p>

<p align="center">
  <a href="https://crates.io/crates/hadronz"><img src="https://img.shields.io/crates/v/hadronz?label=crates.io&color=e6852a" alt="crates.io"></a>
  <a href="https://docs.rs/hadronz"><img src="https://img.shields.io/docsrs/hadronz?label=docs.rs" alt="docs.rs"></a>
  <a href="https://pypi.org/project/hadronz/"><img src="https://img.shields.io/pypi/v/hadronz?label=desktop%20app%20(PyPI)&color=f5a524" alt="PyPI"></a>
  <a href="https://github.com/bayramkotan/hadronz/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-8a96ad" alt="MIT"></a>
</p>

# hadronz for Rust

The physics core of [hadronz](https://github.com/bayramkotan/hadronz) — particle physics, CERN and the LHC — in
Rust: a seeded collision generator, relativistic kinematics, the PDG 2024 particle table, the CERN accelerator
chain and the Higgs pseudo-data of the 2012 discovery. The same seed gives the same collision as the Python and
Node versions. Optionally a native window (egui) with an event display, the Higgs channels and the CERN chain.

```
cargo install hadronz                    # command line: hdz (or hadronz)
cargo install hadronz --features gui     # + native window: hadronz-gui
```

<p align="center">
  <img src="https://raw.githubusercontent.com/bayramkotan/hadronz/main/docs/screenshots/rust-window.png" alt="hadronz-gui" width="90%">
</p>

## Command line

```
hdz particle H               PDG data of one particle (hdz particle list: all)
hdz chain                    Linac4 → PS Booster → PS → SPS → LHC: energy, γ, speed, field
hdz event h_4l 7 20          one collision: process, seed, pile-up
hdz higgs 10.1               Higgs significance per channel at a luminosity (fb⁻¹)
hadronz-gui                  native window (feature "gui")
```

## Library

```toml
[dependencies]
hadronz = "0.0"
```

```rust
use hadronz::{accel, generate, higgs, kin, prompt_mass};

fn main() {
    // a collision: process, seed, pile-up, underlying event
    let ev = generate("h_4l", 7, 20, true);
    println!("{} particles, m(4ℓ) = {:.1} GeV", ev.particles.len(), prompt_mass(&ev));

    // the accelerator chain: (stage, [E_kin, γ, β, p, c−v, …, f_rev, B])
    for (stage, v) in accel::table() {
        println!("{stage:8} {:>12.3} GeV  γ = {:.1}", v[0], v[1]);
    }

    // the Higgs discovery, channel by channel
    for ch in higgs::order() {
        let counts = higgs::counts_at(&higgs::history(&ch), &ch, 10.1);
        println!("{ch:7} {:.2} σ", higgs::significance(&ch, &counts, 10.1));
    }

    // kinematics
    let mu = kin::from_pt_eta_phi_m(45.0, 0.8, 1.2, 0.1057);
    println!("η = {:.2}", kin::eta(&mu));
}
```

Processes: `hadronz::PROCESSES` — H→γγ, H→ZZ*→4ℓ, Z→μμ, Z→ee, W→μν, W→eν, tt̄, J/ψ→μμ, QCD dijets, minimum bias.

## The rest of hadronz

The desktop app (thirteen modules of lessons, detector displays, the statistics lab with pyhf, the `hdz`
command line with everything) is the Python package: `pip install "hadronz[lab]"`. The web edition runs in the
browser: [bayramkotan.github.io/hadronz](https://bayramkotan.github.io/hadronz/). The Node package is `hadronz`
on npm.

MIT © Bayram Kotan
