"""A small proton–proton event generator.

It is a teaching generator, not Pythia: resonances get Breit–Wigner masses, exponential pT
spectra and Gaussian rapidities, decays are isotropic two-body decays boosted to the lab, and
quarks and gluons turn into collimated sprays of pions and photons (jets). B hadrons fly a
little before decaying, so b jets start from a displaced vertex, as in real b-tagging.

The order of random draws is part of the contract: the Node and Rust ports reproduce every
event particle for particle (tests/golden.json).
"""
import math

from . import kin
from .rng import Rng

M_E = 0.00051099895
M_MU = 0.1056583755
M_PI = 0.13957039
M_Z = 91.1880
W_Z = 2.4955
M_W = 80.3692
W_W = 2.085
M_H = 125.20
W_H = 0.0037
M_T = 172.57
W_T = 1.42
M_JPSI = 3.0969
M_UPS = 9.4604
M_B_HADRON = 5.28
CTAU_B = 455e-6        # m, B meson
SIGMA_Z_VTX = 0.045    # m, luminous region length (rms)

LEPTON_MASS = {"e": M_E, "mu": M_MU}

# cross sections at 13.6 TeV (rounded, pb) for "how rare is this?"
PROCESSES = {
    "minbias": {"xs": 8.0e10, "group": "qcd"},
    "dijet":   {"xs": 1.5e8, "group": "qcd"},
    "jpsi":    {"xs": 5.0e4, "group": "ew"},
    "z_mumu":  {"xs": 2.1e3, "group": "ew"},
    "z_ee":    {"xs": 2.1e3, "group": "ew"},
    "w_enu":   {"xs": 2.1e4, "group": "ew"},
    "w_munu":  {"xs": 2.1e4, "group": "ew"},
    "ttbar":   {"xs": 9.2e2, "group": "top"},
    "h_gg":    {"xs": 0.13, "group": "higgs"},
    "h_4l":    {"xs": 0.0071, "group": "higgs"},
}
ORDER = ["h_gg", "h_4l", "z_mumu", "z_ee", "w_munu", "w_enu", "ttbar", "jpsi", "dijet", "minbias"]


class Event:
    __slots__ = ("process", "seed", "particles", "vertex")

    def __init__(self, process, seed):
        self.process = process
        self.seed = seed
        self.particles = []
        self.vertex = (0.0, 0.0, 0.0)

    def add(self, key, q, v, vtx, parent=-1, final=True, prompt=False, tag=""):
        self.particles.append({"key": key, "q": q, "p4": v, "vtx": vtx, "parent": parent,
                               "final": final, "prompt": prompt, "tag": tag})
        return len(self.particles) - 1

    def finals(self):
        return [p for p in self.particles if p["final"]]

    def to_dict(self):
        return {"process": self.process, "seed": self.seed, "vertex": list(self.vertex),
                "particles": [{**p, "p4": list(p["p4"]), "vtx": list(p["vtx"])}
                              for p in self.particles]}


def _lepton_key(flavor, q):
    if flavor == "e":
        return "e-" if q < 0 else "e+"
    return "mu-" if q < 0 else "mu+"


def _neutrino_key(flavor, anti):
    base = "nu_e" if flavor == "e" else "nu_mu"
    return ("anti_" + base) if anti else base


def _resonance(rng, m, w, lo, hi, mean_pt, sig_y):
    mm = rng.breit_wigner(m, w, lo, hi)
    ptv = rng.expo(mean_pt)
    y = rng.gauss(0.0, sig_y)
    ph = rng.uniform(-math.pi, math.pi)
    return kin.from_pt_y_phi_m(ptv, y, ph, mm)


def _decay(rng, parent, m1, m2):
    c = rng.uniform(-1.0, 1.0)
    ph = rng.uniform(-math.pi, math.pi)
    return kin.decay2(parent, m1, m2, c, ph)


def _fragment(ev, rng, key, v, vtx, parent):
    """Turn a quark or gluon (four-vector v) into a jet of pions and photons."""
    ptv = kin.pt(v)
    if ptv < 1e-6:
        return
    e0 = kin.eta(v)
    p0 = kin.phi(v)
    n = 3 + rng.poisson(2.0 + ptv / 12.0)
    if n > 40:
        n = 40
    # share pT with a "stick-breaking" sequence (harder leading particles, as in real jets)
    rest = ptv
    shares = []
    for i in range(n - 1):
        z = 0.15 + 0.5 * rng.next()
        shares.append(rest * z)
        rest -= rest * z
    shares.append(rest)
    origin = vtx
    if key == "b":
        # the B hadron flies gamma*beta*c*tau before decaying: a displaced secondary vertex
        bg = max(kin.pmag(v) / M_B_HADRON, 0.1)
        L = rng.expo(bg * CTAU_B)
        pm = kin.pmag(v)
        origin = (vtx[0] + L * v[1] / pm, vtx[1] + L * v[2] / pm, vtx[2] + L * v[3] / pm)
    for s in shares:
        et = e0 + rng.gauss(0.0, 0.07)
        ph = p0 + rng.gauss(0.0, 0.07)
        kind = rng.next()
        if kind < 0.34:
            ev.add("gamma", 0, kin.from_pt_eta_phi_m(s, et, ph, 0.0), origin, parent, tag="jet")
        else:
            q = 1 if rng.next() < 0.5 else -1
            ev.add("pi+" if q > 0 else "pi-", q, kin.from_pt_eta_phi_m(s, et, ph, M_PI), origin,
                   parent, tag="jet")


def _soft(ev, rng, n, vtx, tag):
    for _ in range(n):
        ptv = 0.25 + rng.expo(0.55)
        et = rng.uniform(-2.6, 2.6)
        ph = rng.uniform(-math.pi, math.pi)
        q = 1 if rng.next() < 0.5 else -1
        ev.add("pi+" if q > 0 else "pi-", q, kin.from_pt_eta_phi_m(ptv, et, ph, M_PI), vtx, -1,
               tag=tag)


def _flavor(rng):
    return "e" if rng.next() < 0.5 else "mu"


def generate(process="h_gg", seed=1, pileup=0, underlying=True):
    """One proton–proton bunch crossing: the hard collision, its underlying event and pile-up."""
    rng = Rng(seed)
    ev = Event(process, seed)
    vz = rng.gauss(0.0, SIGMA_Z_VTX)
    pv = (0.0, 0.0, vz)
    ev.vertex = pv

    if process in ("z_mumu", "z_ee"):
        fl = "mu" if process == "z_mumu" else "e"
        Z = _resonance(rng, M_Z, W_Z, 60.0, 120.0, 8.0, 1.6)
        iz = ev.add("Z", 0, Z, pv, final=False)
        m = LEPTON_MASS[fl]
        a, b = _decay(rng, Z, m, m)
        ev.add(_lepton_key(fl, -1), -1, a, pv, iz, prompt=True)
        ev.add(_lepton_key(fl, 1), 1, b, pv, iz, prompt=True)
    elif process in ("w_enu", "w_munu"):
        fl = "e" if process == "w_enu" else "mu"
        W = _resonance(rng, M_W, W_W, 50.0, 110.0, 7.0, 1.6)
        q = 1 if rng.next() < 0.58 else -1  # more W+ than W- at the LHC (two u quarks per proton)
        iw = ev.add("W+" if q > 0 else "W-", q, W, pv, final=False)
        a, b = _decay(rng, W, LEPTON_MASS[fl], 0.0)
        ev.add(_lepton_key(fl, q), q, a, pv, iw, prompt=True)
        ev.add(_neutrino_key(fl, q < 0), 0, b, pv, iw, prompt=True)
    elif process == "h_gg":
        H = _resonance(rng, M_H, W_H, 120.0, 130.0, 25.0, 1.4)
        ih = ev.add("H", 0, H, pv, final=False)
        a, b = _decay(rng, H, 0.0, 0.0)
        ev.add("gamma", 0, a, pv, ih, prompt=True)
        ev.add("gamma", 0, b, pv, ih, prompt=True)
    elif process == "h_4l":
        H = _resonance(rng, M_H, W_H, 120.0, 130.0, 25.0, 1.4)
        ih = ev.add("H", 0, H, pv, final=False)
        m1 = rng.breit_wigner(M_Z, W_Z, 40.0, M_H - 14.0)
        m2 = rng.uniform(12.0, kin.mass(H) - m1 - 0.5)
        z1, z2 = _decay(rng, H, m1, m2)
        for zz in (z1, z2):
            iz = ev.add("Z", 0, zz, pv, ih, final=False)
            fl = _flavor(rng)
            m = LEPTON_MASS[fl]
            a, b = _decay(rng, zz, m, m)
            ev.add(_lepton_key(fl, -1), -1, a, pv, iz, prompt=True)
            ev.add(_lepton_key(fl, 1), 1, b, pv, iz, prompt=True)
    elif process == "ttbar":
        ph1 = rng.uniform(-math.pi, math.pi)
        for k in range(2):
            mt = rng.breit_wigner(M_T, W_T, 160.0, 185.0)
            ptv = 15.0 + rng.expo(85.0)
            y = rng.gauss(0.0, 1.1)
            ph = ph1 if k == 0 else ph1 + math.pi + rng.gauss(0.0, 0.35)
            T = kin.from_pt_y_phi_m(ptv, y, ph, mt)
            q = 1 if k == 0 else -1
            it = ev.add("t" if q > 0 else "anti_t", q, T, pv, final=False)
            mw = rng.breit_wigner(M_W, W_W, 60.0, 100.0)
            W, bq = _decay(rng, T, mw, 4.18)
            iw = ev.add("W+" if q > 0 else "W-", q, W, pv, it, final=False)
            ib = ev.add("b" if q > 0 else "anti_b", 0, bq, pv, it, final=False)
            _fragment(ev, rng, "b", bq, pv, ib)
            if k == 0:
                fl = _flavor(rng)
                a, b = _decay(rng, W, LEPTON_MASS[fl], 0.0)
                ev.add(_lepton_key(fl, q), q, a, pv, iw, prompt=True)
                ev.add(_neutrino_key(fl, q < 0), 0, b, pv, iw, prompt=True)
            else:
                a, b = _decay(rng, W, 0.0, 0.0)
                ia = ev.add("q", 0, a, pv, iw, final=False)
                ib2 = ev.add("q", 0, b, pv, iw, final=False)
                _fragment(ev, rng, "q", a, pv, ia)
                _fragment(ev, rng, "q", b, pv, ib2)
    elif process == "jpsi":
        J = _resonance(rng, M_JPSI, 0.0, 3.0, 3.2, 6.0, 1.8)
        ij = ev.add("Jpsi", 0, J, pv, final=False)
        a, b = _decay(rng, J, M_MU, M_MU)
        ev.add("mu-", -1, a, pv, ij, prompt=True)
        ev.add("mu+", 1, b, pv, ij, prompt=True)
    elif process == "dijet":
        ptv = 25.0 + rng.expo(30.0)
        y1 = rng.gauss(0.0, 1.3)
        y2 = rng.gauss(0.0, 1.3)
        ph = rng.uniform(-math.pi, math.pi)
        for y, p_ in ((y1, ph), (y2, ph + math.pi)):
            key = "g" if rng.next() < 0.6 else "q"
            v = kin.from_pt_y_phi_m(ptv * (1.0 + rng.gauss(0.0, 0.05)), y, p_, 0.0)
            i = ev.add(key, 0, v, pv, final=False)
            _fragment(ev, rng, key, v, pv, i)
    # minbias: only the soft part below

    if underlying:
        _soft(ev, rng, rng.poisson(9.0 if process != "minbias" else 14.0), pv, "ue")
    for _ in range(int(pileup)):
        vtx = (0.0, 0.0, rng.gauss(0.0, SIGMA_Z_VTX))
        _soft(ev, rng, rng.poisson(5.0), vtx, "pu")
    return ev


def summary(ev):
    """Counts and the invariant mass of the prompt visible decay products."""
    fin = ev.finals()
    prompt = [p for p in fin if p["prompt"] and not p["key"].startswith(("nu", "anti_nu"))]
    m = kin.mass(kin.add(*[p["p4"] for p in prompt])) if len(prompt) >= 2 else 0.0
    charged = sum(1 for p in fin if p["q"] != 0)
    return {"process": ev.process, "seed": ev.seed, "n_final": len(fin), "n_charged": charged,
            "prompt_mass": m}
