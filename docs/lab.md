# hadronz lab — user guide

`hadronz lab` is the research side of hadronz: binned likelihood analyses in the HistFactory form, computed
with [pyhf](https://pyhf.readthedocs.io) and MINUIT ([iminuit](https://scikit-hep.org/iminuit)). Every model is
converted to a standard pyhf JSON workspace, so any result can be reproduced with pyhf alone.

```
pip install "hadronz[lab]"
hadronz lab example shape -o shape.toml
hadronz lab run shape.toml -o shape_results
```

The same scenarios run in Python (`from hadronz import lab`), in Jupyter
(`examples/lab/hadronz_lab.ipynb`) and in the desktop app (module 13, *Statistics Lab*).

## What it computes

| task | method | output |
|---|---|---|
| `fit` | maximum likelihood with MINUIT (MIGRAD + HESSE) | POI and nuisance parameters with errors, pulls (θ̂ − θ₀)/Δθ, constraints σ̂/Δθ, correlation matrix, −2 ln L |
| `discovery` | test statistic q₀, asymptotic formulae or toys | observed and expected (Asimov, μ = 1) p₀ and Z |
| `limit` | CLs with q̃μ (or qμ), asymptotics or toys | observed limit, expected median and ±1σ / ±2σ bands, CLs curves |
| `scan` | profile likelihood −2 Δ ln L(μ) | curve, 68 % and 95 % intervals |
| `impacts` | refit with each constrained nuisance parameter fixed at θ̂ ± σ̂ (post-fit) and θ₀ ± Δθ (pre-fit) | Δμ̂ per parameter, ranked |

Conventions follow G. Cowan, K. Cranmer, E. Gross, O. Vitells, *Asymptotic formulae for likelihood-based tests
of new physics*, Eur. Phys. J. C 71 (2011) 1554, and A. L. Read, *Presentation of search results: the CLs
technique*, J. Phys. G 28 (2002) 2693. Interpolation: `code4` for normsys and `code4p` for histosys (the ATLAS
defaults).

## Scenario files

TOML (shown here), JSON or YAML (needs PyYAML). Sections:

```toml
[analysis]
name = "My search"
poi = "mu"                     # optional; default from the workspace

# exactly ONE model source:
[model]
workspace = "BkgOnly.json"     # a pyhf JSON workspace (e.g. from HEPData), path relative to this file
# measurement = "NormalMeasurement"

# or: [model.counting]  s, b, b_unc, s_unc, lumi_unc, observed
# or: [model.hadronz]   the app's Higgs channels (see below)
# or: [[channels]]      written out bin by bin (see below)

[tasks]
run = ["fit", "discovery", "limit", "scan", "impacts"]

[options]
calctype = "asymptotics"       # or "toybased"
ntoys = 2000
seed = 1
test_stat = "qtilde"           # limits: "qtilde" or "q"
cl = 0.95
limit_scan = "auto"            # "auto" (root finding + curves), [lo, hi, n], or no curves when omitted
scan = [0.0, 3.0, 61]          # profile likelihood scan: lo, hi, points
impacts_include_staterror = false
```

### Channels bin by bin

```toml
[[channels]]
name = "signal_region"
data = [53, 65, 74, 61, 50]    # or "asimov_b" (background only) / "asimov_sb" (μ = 1)

[[channels.samples]]
name = "signal"
yields = [2.0, 8.0, 15.0, 8.0, 2.0]
modifiers = [
  { type = "normfactor", name = "mu" },
  { type = "lumi", name = "lumi" },
  { type = "normsys", name = "xs_signal", unc = 0.08 },            # or hi = 1.08, lo = 0.93
  { type = "histosys", name = "jes", hi = [...], lo = [...] },      # shifted templates
]

[[channels.samples]]
name = "background"
yields = [50.0, 55.0, 57.0, 54.0, 49.0]
modifiers = [
  { type = "staterror", name = "staterror_sr", unc = [2.5, 2.8, 2.9, 2.7, 2.5] },  # absolute
  { type = "shapesys", name = "bkg_shape", unc = [...] },                         # absolute, Poisson
]

[measurement]
lumi_unc = 0.017
```

The same nuisance-parameter name in several samples or channels is one correlated parameter.

### The app's Higgs channels

```toml
[model.hadronz]
channels = ["gg", "4l", "ww", "tautau", "bb"]
lumi = 10.1                 # fb⁻¹, or a table: { gg = 25.0, 4l = 20.0 }
data = "pseudo"             # the Higgs module's pseudo-data; "asimov_b" / "asimov_sb" for projections
lumi_unc = 0.017
xs_unc = 0.10               # signal cross-section (normsys)
bkg_unc = 0.05              # background normalisation (normsys) where not free
free_bkg = ["gg"]           # free background normalisation (data-driven) in these channels
scale_unc = 0.005           # energy scale: histosys moving the peak by ±0.5 %
staterror = 0.0             # relative template statistical uncertainty per bin (0 = none)
mh = 125.09                 # optional: signal templates at another mass
```

## Command line

```
hadronz lab example {counting,shape,higgs,hl-lhc,workspace} [-o FILE]
hadronz lab info SCENARIO
hadronz lab export SCENARIO -o workspace.json
hadronz lab run SCENARIO [-o DIR] [--tasks fit,limit] [--toys N] [--json]
```

`run` writes `results.json` (everything, with the software versions), `workspace.json`, `fit.csv`,
`limit.csv`, `scan.csv`, `impacts.csv`, `report.md` and the figures `limit_brazil.png`, `scan.png`,
`impacts.png`.

## Python

```python
from hadronz import lab

sc = lab.Scenario.load("analysis.toml")          # or lab.example("higgs"), lab.Scenario({...})
an = lab.analysis(sc)
fit = an.fit()
lim = an.limit()
res = an.run()                                   # all tasks of the scenario
lab.write(res, "results", sc.spec)

published = lab.Scenario.from_workspace(spec_dict, name="published", tasks=["fit", "limit"])
```

## Validation

The test suite (`tests/test_lab.py`) checks the expected discovery significance against the closed formula
Z = √(2((s+b) ln(1+s/b) − s)) for counting experiments, the CLs limits against pyhf called directly, that
Asimov data return the injected signal, that toy experiments agree with the asymptotic formulae, and that the
exported workspace reproduces the fit with pyhf alone.
