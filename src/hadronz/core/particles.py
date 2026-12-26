"""The particle table (data/particles.json) with lookups and formatting helpers."""
import json
import math
from functools import lru_cache
from importlib import resources

HBAR_GEV_S = 6.582119569e-25   # GeV s
C_M_S = 299_792_458.0


class Names(dict):
    """Per-language names; languages without their own entry show English."""

    def __missing__(self, lang):
        return dict.get(self, "en", "")


@lru_cache(maxsize=1)
def table():
    raw = resources.files("hadronz").joinpath("data/particles.json").read_text(encoding="utf-8")
    data = json.loads(raw)
    for p in data.get("particles", []):
        if isinstance(p.get("name"), dict):
            p["name"] = Names(p["name"])
    return data


@lru_cache(maxsize=1)
def by_key():
    return {p["key"]: p for p in table()["particles"]}


def get(key):
    """Particle record; antiparticles ('e+', 'pi-', 'anti_b') resolve to their partner with q3 flipped."""
    d = by_key()
    if key in d:
        return d[key]
    base = table()["anti"].get(key)
    if base and base in d:
        p = dict(d[base])
        p["q3"] = -p["q3"]
        p["key"] = key
        p["anti_of"] = base
        return p
    raise KeyError(key)


def charge(key):
    return get(key)["q3"] / 3.0


def mass(key):
    return get(key)["mass"]


def lifetime(p):
    """Mean lifetime in seconds (from tau or width); None when stable."""
    if p.get("stable"):
        return None
    if "tau" in p:
        return p["tau"]
    if p.get("width"):
        return HBAR_GEV_S / p["width"]
    return None


def ctau_m(p):
    t = lifetime(p)
    return None if t is None else t * C_M_S


def charge_text(q3):
    if q3 == 0:
        return "0"
    sign = "+" if q3 > 0 else "−"
    a = abs(q3)
    if a % 3 == 0:
        return f"{sign}{a // 3}"
    return f"{sign}{a}/3"


def mass_text(m):
    """Readable mass with a sensible unit."""
    if m <= 0:
        return "0"
    if m >= 1.0:
        return f"{m:,.2f} GeV".replace(",", " ")
    if m >= 1e-3:
        return f"{m * 1e3:.2f} MeV"
    if m >= 1e-6:
        return f"{m * 1e6:.1f} keV"
    return f"{m * 1e9:.2f} eV"


def time_text(t):
    if t is None:
        return "∞"
    units = [(1.0, "s"), (1e-3, "ms"), (1e-6, "μs"), (1e-9, "ns"), (1e-12, "ps"), (1e-15, "fs"),
             (1e-18, "as"), (1e-21, "zs"), (1e-24, "ys")]
    for scale, u in units:
        if t >= scale:
            return f"{t / scale:.3g} {u}"
    return f"{t:.2e} s"


def length_text(x):
    if x is None:
        return "∞"
    units = [(1e3, "km"), (1.0, "m"), (1e-2, "cm"), (1e-3, "mm"), (1e-6, "μm"), (1e-9, "nm"),
             (1e-12, "pm"), (1e-15, "fm")]
    for scale, u in units:
        if x >= scale:
            return f"{x / scale:.3g} {u}"
    return f"{x:.2e} m"


def standard_model():
    """The 17 fundamental particles in table order (columns: generations, then bosons)."""
    order = ["u", "c", "t", "g", "H",
             "d", "s", "b", "gamma",
             "e-", "mu-", "tau-", "Z",
             "nu_e", "nu_mu", "nu_tau", "W+"]
    return [get(k) for k in order]


def hadrons():
    return [p for p in table()["particles"] if p["kind"] in ("meson", "baryon")]


def log_mass(m):
    return math.log10(max(m, 1e-12))
