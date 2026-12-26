"""The Higgs discovery, step by step: mass spectra that fill up as luminosity grows.

Two channels, as in July 2012:
  * H -> gamma gamma: a small bump (resolution ~1.7 GeV) on a large falling background.
    The background shape is fitted from the data sidebands, as ATLAS and CMS did.
  * H -> ZZ* -> 4 leptons: the "golden channel": very few events, almost no background.
    Its background (Z -> 4l and ZZ) is taken from simulation.

The yields are a simplified model calibrated so that, like each experiment in 2012, the
diphoton channel reaches about 4 sigma and the combination about 5 sigma near 10 fb^-1.
"""
import json
import math
from importlib import resources

from .rng import Rng

M_H = 125.20

_SPEC = json.loads(resources.files("hadronz").joinpath("data/higgs_channels.json").read_text(encoding="utf-8"))
CHANNELS = _SPEC["channels"]
ORDER = _SPEC["order"]
SEED = {k: v["seed"] for k, v in CHANNELS.items()}   # seeds whose pseudo-data look like 2012

# integrated luminosity milestones (fb^-1, cumulative, per experiment) — LHC history
MILESTONES = [
    {"key": "2011", "lumi": 4.8, "sqrt_s": 7.0},
    {"key": "2012_july", "lumi": 10.1, "sqrt_s": 8.0},
    {"key": "2012_end", "lumi": 25.0, "sqrt_s": 8.0},
    {"key": "run2", "lumi": 165.0, "sqrt_s": 13.0},
]


def _gauss_pdf(x, mu, s):
    return math.exp(-0.5 * ((x - mu) / s) ** 2) / (s * math.sqrt(2.0 * math.pi))


def centers(ch):
    c = CHANNELS[ch]
    n = int(round((c["hi"] - c["lo"]) / c["width"]))
    return [c["lo"] + (i + 0.5) * c["width"] for i in range(n)]


def expected_bg(ch, m):
    """Background events per fb^-1 in a bin centred at m."""
    c = CHANNELS[ch]
    w = c["width"]
    total = 0.0
    for comp in c["bg"]:
        kind = comp[0]
        if kind == "exp":
            total += comp[1] * math.exp(-(m - c["lo"]) / comp[2]) * w
        elif kind == "gauss":
            total += comp[1] * _gauss_pdf(m, comp[2], comp[3]) * w
        elif kind == "sigmoid":
            total += comp[1] / (1.0 + math.exp(-(m - comp[2]) / comp[3])) * w
        else:
            total += comp[1] * w
    return total


def peak(ch):
    return CHANNELS[ch].get("mu", M_H)


def expected_sig(ch, m, mh=None):
    c = CHANNELS[ch]
    mu = peak(ch) if mh is None else mh + (peak(ch) - M_H)
    return c["sig"] * _gauss_pdf(m, mu, c["res"]) * c["width"]


def accumulate(ch, lumi_steps, seed=2012, with_signal=True):
    """Histograms after each luminosity step: list of (lumi, counts). Poisson per bin per step."""
    rng = Rng(seed)
    xs = centers(ch)
    counts = [0] * len(xs)
    out = []
    prev = 0.0
    for L in lumi_steps:
        dl = L - prev
        prev = L
        for i, m in enumerate(xs):
            lam = expected_bg(ch, m) * dl
            if with_signal:
                lam += expected_sig(ch, m) * dl
            counts[i] += rng.poisson(lam)
        out.append((L, list(counts)))
    return out


def fit_background(ch, counts, mask_center=M_H, mask_half=None):
    """Exponential fit n = A exp(-k (m - lo)) to the sidebands: weighted least squares on ln n.
    Returns (A, k) for the gamma-gamma channel; the 4-lepton channel uses the prediction."""
    c = CHANNELS[ch]
    if mask_half is None:
        mask_half = c.get("mask", 6.0)
    xs = centers(ch)
    sw = swx = swy = swxx = swxy = 0.0
    for m, n in zip(xs, counts):
        if abs(m - mask_center) < mask_half or n <= 0:
            continue
        x = m - c["lo"]
        y = math.log(n)
        w = float(n)
        sw += w
        swx += w * x
        swy += w * y
        swxx += w * x * x
        swxy += w * x * y
    d = sw * swxx - swx * swx
    if sw <= 0 or abs(d) < 1e-12:
        return 0.0, 0.0
    slope = (sw * swxy - swx * swy) / d
    inter = (swy - slope * swx) / sw
    return math.exp(inter), -slope


def background_curve(ch, counts, lumi):
    xs = centers(ch)
    if CHANNELS[ch]["fit"] == "sideband":
        A, k = fit_background(ch, counts)
        lo = CHANNELS[ch]["lo"]
        return [A * math.exp(-k * (m - lo)) for m in xs]
    return [expected_bg(ch, m) * lumi for m in xs]


def asimov_z(s, b):
    """Median discovery significance of s signal events on b background events."""
    if s <= 0 or b <= 0:
        return 0.0
    return math.sqrt(max(0.0, 2.0 * ((s + b) * math.log(1.0 + s / b) - s)))


def window(ch, counts, bg, mh):
    """Observed, background and excess events in mh +- 1.5 resolution."""
    c = CHANNELS[ch]
    half = c["window"] * c["res"]
    xs = centers(ch)
    n = b = 0.0
    for m, k, bb in zip(xs, counts, bg):
        if abs(m - mh) <= half + 0.5 * c["width"]:
            n += k
            b += bb
    return n, b, n - b


def significance(ch, counts, lumi, mh=None):
    bg = background_curve(ch, counts, lumi)
    n, b, s = window(ch, counts, bg, peak(ch) if mh is None else mh)
    z = asimov_z(s, b)
    return z if s > 0 else 0.0


def p0(z):
    """One-sided p-value of a significance z."""
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def mass_scan(ch, counts, lumi, lo=110.0, hi=150.0, step=0.5):
    """Local significance and p0 as a function of the hypothesised Higgs mass."""
    bg = background_curve(ch, counts, lumi)
    out = []
    m = lo
    while m <= hi + 1e-9:
        n, b, s = window(ch, counts, bg, m)
        z = asimov_z(s, b) if s > 0 else 0.0
        out.append((m, z, p0(z)))
        m += step
    return out


def combined(z1, z2):
    return math.sqrt(z1 * z1 + z2 * z2)


def lumi_steps(total=30.0, n=60):
    return [total * (i + 1) / n for i in range(n)]


LMAX = 30.0
NSTEP = 300


def history(ch, seed=None):
    """The pseudo-data the app shows: NSTEP luminosity steps up to LMAX fb^-1."""
    steps = [LMAX * (i + 1) / NSTEP for i in range(NSTEP)]
    return accumulate(ch, steps, SEED[ch] if seed is None else seed)


def counts_at(hist, ch, lumi):
    i = int(round(lumi / LMAX * NSTEP)) - 1
    if i < 0:
        return [0] * len(centers(ch))
    return hist[min(i, NSTEP - 1)][1]


def combined_all(zs):
    return math.sqrt(sum(z * z for z in zs))


def fit_mass(ch, counts, lumi, lo=118.0, hi=132.0, step=0.05):
    """Higgs mass from the spectrum: for each hypothesis m the signal strength mu is fitted by
    weighted least squares (n = b + mu s(m)); the best m minimises chi2, the 1-sigma interval is
    where chi2 rises by 1. Returns (m, minus, plus, mu, chi2 curve)."""
    bg = background_curve(ch, counts, lumi)
    xs = centers(ch)
    curve = []
    m = lo
    while m <= hi + 1e-9:
        s = [expected_sig(ch, x, m) * lumi for x in xs]
        var = [max(float(n), 1.0) for n in counts]
        num = sum((n - b) * si / v for n, b, si, v in zip(counts, bg, s, var))
        den = sum(si * si / v for si, v in zip(s, var))
        mu = num / den if den > 0 else 0.0
        chi2 = sum((n - b - mu * si) ** 2 / v for n, b, si, v in zip(counts, bg, s, var))
        curve.append((m, chi2, mu))
        m += step
    best = min(curve, key=lambda r: r[1])
    lim = best[1] + 1.0
    i0 = curve.index(best)
    lo_m = next((curve[i][0] for i in range(i0, -1, -1) if curve[i][1] > lim), curve[0][0])
    hi_m = next((curve[i][0] for i in range(i0, len(curve)) if curve[i][1] > lim), curve[-1][0])
    return best[0], best[0] - lo_m, hi_m - best[0], best[2], curve
