"""Physics behind the four newer modules: the proton's partons (QCD), matter–antimatter (CP violation),
neutrino oscillations, and the next colliders (HL-LHC, FCC)."""
import cmath
import math

from .rng import Rng

# ---------------------------------------------------------------- QCD: a simple parton model
# Teaching parametrisation at Q^2 ~ 10 GeV^2 (shapes like a global fit; normalised by the sum rules):
#   u_v = A x^-0.2 (1-x)^3, ∫u_v = 2;  d_v = A x^-0.2 (1-x)^4, ∫d_v = 1;
#   x g = A x^-0.52 (1-x)^6 carrying 45% of the momentum (steep at small x, as at Q ~ 100 GeV);  x S (all sea quarks) takes the rest.


def _beta(a, b):
    return math.gamma(a) * math.gamma(b) / math.gamma(a + b)


A_UV = 2.0 / _beta(0.8, 4.0)
A_DV = 1.0 / _beta(0.8, 5.0)
G_MOM = 0.45
A_G = G_MOM / _beta(0.48, 7.0)
_MOM_UV = A_UV * _beta(1.8, 4.0)
_MOM_DV = A_DV * _beta(1.8, 5.0)
SEA_MOM = 1.0 - _MOM_UV - _MOM_DV - G_MOM
A_S = SEA_MOM / _beta(0.85, 8.0)
_SEA_NOTE = 'sea normalised to the momentum left over'


def xf(kind, x):
    """x times the parton density."""
    if kind == "uv":
        return A_UV * x ** 0.8 * (1 - x) ** 3
    if kind == "dv":
        return A_DV * x ** 0.8 * (1 - x) ** 4
    if kind == "g":
        return A_G * x ** -0.52 * (1 - x) ** 6
    return A_S * x ** -0.15 * (1 - x) ** 7


def momentum_fractions():
    return {"uv": _MOM_UV, "dv": _MOM_DV, "g": G_MOM, "sea": SEA_MOM}


def alpha_s(q, alpha_mz=0.1180, mz=91.1880, nf=5):
    """One-loop running strong coupling."""
    b0 = 11.0 - 2.0 * nf / 3.0
    return alpha_mz / (1.0 + alpha_mz * b0 / (2.0 * math.pi) * math.log(q * q / (mz * mz)))


def gg_luminosity(tau, n=400):
    """Gluon–gluon luminosity dL/dtau = ∫_tau^1 dx/x g(x) g(tau/x) (log-spaced trapezoid)."""
    if tau >= 1:
        return 0.0
    lo = math.log(tau)
    s = 0.0
    prev = None
    for i in range(n + 1):
        lx = lo + (0.0 - lo) * i / n
        x = math.exp(lx)
        x2 = tau / x
        if x >= 1 or x2 >= 1:
            val = 0.0
        else:
            val = (xf("g", x) / x) * (xf("g", x2) / x2)     # integrand times x (d ln x)
        if prev is not None:
            s += 0.5 * (val + prev) * (lo / -n)
        prev = val
    return abs(s)


def _gluon_cdf(xmin=1e-4, n=600):
    xs, cdf = [], []
    acc = 0.0
    lo = math.log(xmin)
    prev = None
    for i in range(n + 1):
        lx = lo * (1 - i / n)
        x = math.exp(lx)
        val = xf("g", x) if x < 1 else 0.0          # density in ln x is x g(x)
        if prev is not None:
            acc += 0.5 * (val + prev) * (-lo / n)
        xs.append(x)
        cdf.append(acc)
        prev = val
    return xs, [c / acc for c in cdf]


_CDF = _gluon_cdf()


def sample_gluon_x(rng):
    u = rng.next()
    xs, cdf = _CDF
    for i in range(1, len(cdf)):
        if cdf[i] >= u:
            f = (u - cdf[i - 1]) / max(1e-15, cdf[i] - cdf[i - 1])
            return xs[i - 1] + f * (xs[i] - xs[i - 1])
    return xs[-1]


def shat_sample(sqrt_s, n, seed=11):
    """Partonic collision energies √ŝ = √(x1 x2 s) of gluon–gluon collisions (x > 1e-4)."""
    rng = Rng(seed)
    return [math.sqrt(sample_gluon_x(rng) * sample_gluon_x(rng)) * sqrt_s for _ in range(n)]


# ---------------------------------------------------------------- CP violation: B mixing
B_MESONS = {
    "B0": {"tau_ps": 1.517, "dm": 0.5069, "label": "B⁰ ↔ B̄⁰"},
    "Bs": {"tau_ps": 1.520, "dm": 17.765, "label": "B⁰ₛ ↔ B̄⁰ₛ"},
}
SIN2BETA = 0.709


def mixing(meson, t_ps):
    """(unmixed, mixed) decay rates at proper time t for a meson produced as B (normalised at t=0)."""
    m = B_MESONS[meson]
    e = math.exp(-t_ps / m["tau_ps"])
    c = math.cos(m["dm"] * t_ps)
    return e * (1 + c) / 2.0, e * (1 - c) / 2.0


def cp_asymmetry(t_ps, s=SIN2BETA, meson="B0"):
    """Time-dependent CP asymmetry in B0 -> J/psi K0S: A(t) = S sin(Δm t)."""
    return s * math.sin(B_MESONS[meson]["dm"] * t_ps)


# ---------------------------------------------------------------- neutrino oscillations (vacuum)
NU = {"th12": 33.68, "th23": 48.5, "th13": 8.52, "delta": 212.0, "dm21": 7.41e-5, "dm31": 2.511e-3}
EXPERIMENTS = [
    {"key": "kamland", "L": 180.0, "E": 0.004, "flavour": ("e", "e"), "anti": True},
    {"key": "juno", "L": 52.5, "E": 0.004, "flavour": ("e", "e"), "anti": True},
    {"key": "t2k", "L": 295.0, "E": 0.6, "flavour": ("mu", "e"), "anti": False},
    {"key": "nova", "L": 810.0, "E": 2.0, "flavour": ("mu", "e"), "anti": False},
    {"key": "dune", "L": 1300.0, "E": 2.5, "flavour": ("mu", "e"), "anti": False},
    {"key": "superk", "L": 12742.0, "E": 5.0, "flavour": ("mu", "mu"), "anti": False},
]
FLAV = {"e": 0, "mu": 1, "tau": 2}


def pmns(p=NU):
    s12, c12 = math.sin(math.radians(p["th12"])), math.cos(math.radians(p["th12"]))
    s23, c23 = math.sin(math.radians(p["th23"])), math.cos(math.radians(p["th23"]))
    s13, c13 = math.sin(math.radians(p["th13"])), math.cos(math.radians(p["th13"]))
    ed = cmath.exp(1j * math.radians(p["delta"]))
    return [
        [c12 * c13, s12 * c13, s13 / ed],
        [-s12 * c23 - c12 * s23 * s13 * ed, c12 * c23 - s12 * s23 * s13 * ed, s23 * c13],
        [s12 * s23 - c12 * c23 * s13 * ed, -c12 * s23 - s12 * c23 * s13 * ed, c23 * c13],
    ]


def oscillation(a, b, L_km, E_gev, anti=False, p=NU, inverted=False):
    """P(ν_a -> ν_b) in vacuum for baseline L (km) and energy E (GeV)."""
    U = pmns(p)
    if anti:
        U = [[x.conjugate() if isinstance(x, complex) else x for x in row] for row in U]
    m2 = [0.0, p["dm21"], -p["dm31"] + p["dm21"] if inverted else p["dm31"]]
    ia, ib = FLAV[a], FLAV[b]
    amp = 0j
    for i in range(3):
        phase = 2.534 * m2[i] * L_km / E_gev
        amp += U[ib][i] * complex(U[ia][i]).conjugate() * cmath.exp(-1j * phase)
    return abs(amp) ** 2


def oscillation_avg(a, b, L1, L2, E_gev, anti=False, p=NU, inverted=False):
    """P(ν_a -> ν_b) averaged over baselines uniformly between L1 and L2 (km).

    Each interference term exp(-iΔφ) is replaced by its average over the interval, which is the value
    at the centre times sinc(half the phase spread): oscillations too fast for the interval wash out to
    their mean instead of aliasing.
    """
    U = pmns(p)
    if anti:
        U = [[x.conjugate() if isinstance(x, complex) else x for x in row] for row in U]
    m2 = [0.0, p["dm21"], -p["dm31"] + p["dm21"] if inverted else p["dm31"]]
    ia, ib = FLAV[a], FLAV[b]
    c = [U[ib][i] * complex(U[ia][i]).conjugate() for i in range(3)]
    Lc = 0.5 * (L1 + L2)
    dL = abs(L2 - L1)
    tot = 0j
    for i in range(3):
        for j in range(3):
            k = 2.534 * (m2[i] - m2[j]) / E_gev
            x = 0.5 * k * dL
            damp = 1.0 if abs(x) < 1e-9 else math.sin(x) / x
            tot += c[i] * c[j].conjugate() * cmath.exp(-1j * k * Lc) * damp
    return max(0.0, min(1.0, tot.real))


# ---------------------------------------------------------------- colliders: today and tomorrow
COLLIDERS = [
    {"key": "lhc", "circ_km": 26.7, "sqrt_s_tev": 13.6, "particles": "pp", "field_t": 8.1, "lumi": 2.0e34,
     "pileup": 60, "int_fb": 550, "higgs_per_year": 5.5e6, "start": 2010},
    {"key": "hllhc", "circ_km": 26.7, "sqrt_s_tev": 14.0, "particles": "pp", "field_t": 8.3, "lumi": 5.0e34,
     "pileup": 140, "int_fb": 3000, "higgs_per_year": 1.8e7, "start": 2030},
    {"key": "fccee", "circ_km": 90.7, "sqrt_s_tev": 0.240, "particles": "e⁺e⁻", "field_t": 0.06, "lumi": 7.5e34,
     "pileup": 0, "int_fb": 10800, "higgs_per_year": 7.0e5, "start": 2045},
    {"key": "fcchh", "circ_km": 90.7, "sqrt_s_tev": 85.0, "particles": "pp", "field_t": 14.0, "lumi": 3.0e35,
     "pileup": 1000, "int_fb": 20000, "higgs_per_year": 6.4e8, "start": 2070},
]
FCC_EE_STAGES = [("Z", 91.2), ("WW", 160.0), ("ZH", 240.0), ("t t̄", 365.0)]
FCC_RHO_M = 10760.0


def fcc_ee_loss_gev(e_beam_gev, rho=FCC_RHO_M):
    """Synchrotron loss per turn of an electron: U0 = 8.85e-5 E^4 / rho (GeV, m)."""
    return 8.846e-5 * e_beam_gev ** 4 / rho


def field_for(sqrt_s_tev, rho_m):
    """Dipole field that bends each beam (E = √s/2) on the ring's bending radius: B = p / (0.3 ρ)."""
    return (sqrt_s_tev * 500.0) / (0.299792458 * rho_m)
