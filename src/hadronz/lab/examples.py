"""Example scenarios (`hadronz lab example NAME`). Each one runs as written."""

COUNTING = '''# Single-bin counting experiment with systematic uncertainties.
[analysis]
name = "Counting experiment"
description = "s = 12 expected signal events on b = 50 ± 10 % background, 1.7 % luminosity uncertainty"

[model.counting]
s = 12.0
b = 50.0
b_unc = 0.10       # relative background uncertainty (normsys)
s_unc = 0.05       # relative signal uncertainty (normsys)
lumi_unc = 0.017
observed = 62

[tasks]
run = ["fit", "discovery", "limit", "scan"]

[options]
limit_scan = [0.0, 5.0, 26]
scan = [0.0, 4.0, 41]
'''

SHAPE = '''# A binned shape analysis written out bin by bin, in the HistFactory vocabulary.
[analysis]
name = "Two-channel shape analysis"
poi = "mu"

[[channels]]
name = "signal_region"
data = [53, 65, 74, 61, 50]

[[channels.samples]]
name = "signal"
yields = [2.0, 8.0, 15.0, 8.0, 2.0]
modifiers = [
  { type = "normfactor", name = "mu" },
  { type = "lumi", name = "lumi" },
  { type = "normsys", name = "xs_signal", unc = 0.08 },
  { type = "histosys", name = "jes", hi = [2.4, 8.8, 14.6, 7.4, 1.6], lo = [1.6, 7.2, 15.4, 8.6, 2.4] },
]

[[channels.samples]]
name = "background"
yields = [50.0, 55.0, 57.0, 54.0, 49.0]
modifiers = [
  { type = "normsys", name = "bkg_norm", unc = 0.05 },
  { type = "staterror", name = "staterror_sr", unc = [2.5, 2.8, 2.9, 2.7, 2.5] },
]

[[channels]]
name = "control_region"
data = [205, 198]

[[channels.samples]]
name = "background"
yields = [200.0, 200.0]
modifiers = [ { type = "normsys", name = "bkg_norm", unc = 0.05 } ]

[measurement]
lumi_unc = 0.017

[tasks]
run = ["fit", "discovery", "limit", "scan", "impacts"]

[options]
limit_scan = [0.0, 3.0, 31]
scan = [0.0, 3.0, 31]
'''

HIGGS = '''# The Higgs discovery: the app's γγ and 4ℓ pseudo-data at the 4 July 2012 luminosity, as a likelihood.
[analysis]
name = "H -> γγ + ZZ* -> 4ℓ, 10.1 fb⁻¹"

[model.hadronz]
channels = ["gg", "4l"]
lumi = 10.1            # fb⁻¹; a table such as { gg = 10.1, 4l = 10.1 } sets each channel
data = "pseudo"        # the app's pseudo-data; or "asimov_b" / "asimov_sb" for projections
lumi_unc = 0.017
xs_unc = 0.10          # Higgs production cross-section (theory)
bkg_unc = 0.05         # background normalisation where it is not free
free_bkg = ["gg"]      # data-driven background normalisation in these channels
scale_unc = 0.005      # photon / lepton energy scale: moves the peak by ±0.5 %
staterror = 0.0

[tasks]
run = ["fit", "discovery", "limit", "scan", "impacts"]

[options]
scan = [0.0, 3.0, 31]
limit_scan = [0.0, 3.0, 31]
'''

HLLHC = '''# Projection: expected Higgs sensitivity in all five channels at HL-LHC luminosity (Asimov data).
[analysis]
name = "Five Higgs channels, 3000 fb⁻¹ projection"

[model.hadronz]
channels = ["gg", "4l", "ww", "tautau", "bb"]
lumi = 3000.0
data = "asimov_sb"
free_bkg = []
bkg_unc = 0.02
xs_unc = 0.05
scale_unc = 0.002

[tasks]
run = ["fit", "scan", "impacts"]

[options]
scan = [0.9, 1.1, 41]
'''

WORKSPACE = '''# Any pyhf / HistFactory JSON workspace, for example a published likelihood downloaded from HEPData.
[analysis]
name = "Published likelihood"

[model]
workspace = "workspace.json"     # path relative to this file
# measurement = "NormalMeasurement"

[tasks]
run = ["fit", "limit"]

[options]
calctype = "asymptotics"
'''

EXAMPLES = {"counting": COUNTING, "shape": SHAPE, "higgs": HIGGS, "hl-lhc": HLLHC, "workspace": WORKSPACE}
