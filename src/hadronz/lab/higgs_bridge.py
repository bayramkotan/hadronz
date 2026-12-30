"""The Higgs pseudo-data of the app as a HistFactory model.

Each channel becomes one pyhf channel with the app's binning:

* signal: the channel's Gaussian peak (resolution and yield from data/higgs_channels.json) scaled by the
  POI, with a luminosity uncertainty, a cross-section (theory) uncertainty and, optionally, an energy-scale
  shape uncertainty that moves the peak by ±scale_unc;
* background: the channel's background model, with either a free normalisation per channel (data-driven,
  as the γγ sideband fit) or a normsys of bkg_unc; optional per-bin statistical uncertainty of the templates;
* observed data: the same Poisson pseudo-data the Higgs module shows at that luminosity (or an Asimov set).

Luminosity per channel can be set separately, so the 2011/2012 milestones and HL-LHC projections
(e.g. 3000 fb⁻¹, with data = "asimov_b" or "asimov_sb") are the same few lines.
"""
from ..core import higgs as H
from .scenario import SCHEMA_VERSION, ScenarioError


def _templates(ch, lumi, mh=None):
    xs = H.centers(ch)
    sig = [H.expected_sig(ch, m, mh) * lumi for m in xs]
    bkg = [H.expected_bg(ch, m) * lumi for m in xs]
    return xs, sig, bkg


def _pseudo_data(ch, lumi, seed=None):
    if lumi <= H.LMAX:
        return list(map(float, H.counts_at(H.history(ch, seed), ch, lumi)))
    # beyond the app's 30 fb^-1 history: one Poisson draw per bin at that luminosity
    return list(map(float, H.accumulate(ch, [lumi], H.SEED[ch] if seed is None else seed)[0][1]))


def higgs_spec(channels=("gg", "4l"), lumi=10.1, poi="mu", data="pseudo", seed=None, lumi_unc=0.017,
               xs_unc=0.10, bkg_unc=0.05, free_bkg=("gg",), scale_unc=0.005, mh=None, staterror=False):
    if isinstance(channels, str):
        channels = [channels]
    lumis = lumi if isinstance(lumi, dict) else {ch: float(lumi) for ch in channels}
    spec = {"channels": [], "observations": [], "version": SCHEMA_VERSION}
    for ch in channels:
        if ch not in H.CHANNELS:
            raise ScenarioError(f"unknown hadronz channel {ch!r}; known: {', '.join(H.ORDER)}")
        L = float(lumis[ch])
        _xs, sig, bkg = _templates(ch, L, mh)
        sig_mods = [{"name": poi, "type": "normfactor", "data": None},
                    {"name": "lumi", "type": "lumi", "data": None}]
        if xs_unc:
            sig_mods.append({"name": "xs_higgs", "type": "normsys",
                             "data": {"hi": 1 + xs_unc, "lo": 1 - xs_unc}})
        if scale_unc:
            m0 = H.M_H if mh is None else mh
            _x, hi, _b = _templates(ch, L, m0 * (1 + scale_unc))
            _x, lo, _b = _templates(ch, L, m0 * (1 - scale_unc))
            sig_mods.append({"name": "energy_scale", "type": "histosys",
                             "data": {"hi_data": hi, "lo_data": lo}})
        if ch in free_bkg:
            bkg_mods = [{"name": f"bkg_norm_{ch}", "type": "normfactor", "data": None}]
        else:
            bkg_mods = [{"name": f"bkg_unc_{ch}", "type": "normsys",
                         "data": {"hi": 1 + bkg_unc, "lo": 1 - bkg_unc}}] if bkg_unc else []
        if staterror:
            rel = float(staterror)
            bkg_mods.append({"name": f"staterror_{ch}", "type": "staterror", "data": [b * rel for b in bkg]})
        if data == "pseudo":
            obs = _pseudo_data(ch, L, seed)
        elif data == "asimov_b":
            obs = bkg
        elif data == "asimov_sb":
            obs = [s + b for s, b in zip(sig, bkg)]
        else:
            raise ScenarioError("hadronz data must be pseudo, asimov_b or asimov_sb")
        name = f"higgs_{ch}"
        spec["channels"].append({"name": name, "samples": [
            {"name": "signal", "data": sig, "modifiers": sig_mods},
            {"name": "background", "data": bkg, "modifiers": bkg_mods}]})
        spec["observations"].append({"name": name, "data": obs})
    spec["measurements"] = [{"name": "meas", "config": {"poi": poi, "parameters": [
        {"name": "lumi", "auxdata": [1.0], "sigmas": [lumi_unc], "bounds": [[0.5, 1.5]], "inits": [1.0]},
        {"name": poi, "bounds": [[0.0, 20.0]], "inits": [1.0]}]
        + [{"name": f"bkg_norm_{ch}", "bounds": [[0.0, 10.0]], "inits": [1.0]} for ch in channels if ch in free_bkg]}}]
    return spec
