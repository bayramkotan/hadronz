"""CERN's accelerator complex and LHC beam physics.

Machine data: CERN (home.cern, LHC Design Report, LHC Injectors Upgrade). Kinetic energies are
for protons at extraction in Run 3; the LHC runs at 6.8 TeV per beam (13.6 TeV collisions).
"""
import math

M_P = 0.93827208816          # GeV
M_E = 0.00051099895          # GeV
C = 299_792_458.0            # m/s
E_CHARGE = 1.602176634e-19   # C
R_P = 1.53469857e-18         # classical proton radius, m
R_E = 2.8179403262e-15       # classical electron radius, m
MOON_M = 384_400_000.0       # Earth–Moon distance, m
SIGMA_INEL_MB = 80.0         # pp inelastic cross section at 13.6 TeV, mb

# name, first beam, circumference or length (m), kinetic energy out (GeV), bending radius (m),
# shape ("line" / "ring"), key for texts and drawing
CHAIN = [
    {"key": "source", "year": 2020, "size": 0.0, "ek": 45e-6, "rho": 0.0, "shape": "point",
     "particle": "H-"},
    {"key": "linac4", "year": 2020, "size": 86.0, "ek": 0.160, "rho": 0.0, "shape": "line",
     "particle": "H-"},
    {"key": "psb", "year": 1972, "size": 157.08, "ek": 2.0, "rho": 8.239, "shape": "ring",
     "particle": "p"},
    {"key": "ps", "year": 1959, "size": 628.32, "ek": 26.0 - M_P, "rho": 70.079, "shape": "ring",
     "particle": "p"},
    {"key": "sps", "year": 1976, "size": 6911.5, "ek": 450.0 - M_P, "rho": 741.26, "shape": "ring",
     "particle": "p"},
    {"key": "lhc", "year": 2008, "size": 26658.883, "ek": 6800.0 - M_P, "rho": 2803.95,
     "shape": "ring", "particle": "p"},
]

LHC = {
    "circumference": 26658.883,
    "rho": 2803.95,
    "dipoles": 1232,
    "dipole_length": 14.3,
    "quadrupoles": 392,
    "temperature_k": 1.9,
    "design_energy": 7000.0,
    "run3_energy": 6800.0,
    "design_bunches": 2808,
    "run3_bunches": 2464,
    "bunch_spacing_ns": 25.0,
    "rf_mhz": 400.79,
    "harmonic": 35640,
    "design_field_t": 8.33,
    "design_current_ka": 11.85,
}

EXPERIMENTS = [
    {"key": "atlas", "point": 1, "angle": 0.0},
    {"key": "alice", "point": 2, "angle": 45.0},
    {"key": "cms", "point": 5, "angle": 180.0},
    {"key": "lhcb", "point": 8, "angle": 315.0},
]


def gamma(ek, m=M_P):
    return 1.0 + ek / m


def beta(ek, m=M_P):
    g = gamma(ek, m)
    return math.sqrt(max(0.0, 1.0 - 1.0 / (g * g)))


def momentum(ek, m=M_P):
    e = ek + m
    return math.sqrt(max(0.0, e * e - m * m))


def speed_deficit(ek, m=M_P):
    """c - v in m/s, computed without cancellation: c (1 - beta) = c / (gamma^2 (1 + beta))."""
    g = gamma(ek, m)
    b = beta(ek, m)
    return C / (g * g * (1.0 + b))


def moon_race_lag(ek, m=M_P):
    """How far (m) the particle trails a light pulse after both travel to the Moon."""
    b = beta(ek, m)
    return MOON_M * (1.0 - b) if b < 0.999 else MOON_M / (gamma(ek, m) ** 2 * (1.0 + b))


def revolution_frequency(circumference, ek, m=M_P):
    return beta(ek, m) * C / circumference


def dipole_field(p_gev, rho):
    """B (T) that keeps momentum p (GeV/c) on a circle of radius rho (m): p = 0.2998 B rho."""
    return p_gev / (0.299792458 * rho) if rho > 0 else 0.0


def dipole_current_ka(b_t):
    """LHC main dipoles: current is close to linear in field (11.85 kA at 8.33 T)."""
    return LHC["design_current_ka"] * b_t / LHC["design_field_t"]


def synchrotron_loss_ev(e_gev, rho, m=M_P, r_class=R_P):
    """Energy radiated per turn, U0 = (4 pi / 3) r_c m c^2 gamma^4 / rho, in eV."""
    g = e_gev / m
    return (4.0 * math.pi / 3.0) * r_class * (m * 1e9) * g ** 4 / rho


def stored_energy_mj(n_per_bunch, bunches, e_gev):
    return n_per_bunch * bunches * e_gev * 1e9 * E_CHARGE / 1e6


def geometric_factor(theta_c_urad, sigma_z_m, sigma_xy_m):
    """Luminosity reduction from the crossing angle (Piwinski)."""
    phi_p = (theta_c_urad * 1e-6) * sigma_z_m / (2.0 * sigma_xy_m)
    return 1.0 / math.sqrt(1.0 + phi_p * phi_p)


def beam_size_m(eps_n_um, beta_star_m, e_gev, m=M_P):
    g = e_gev / m
    b = math.sqrt(max(0.0, 1.0 - 1.0 / (g * g)))
    return math.sqrt(eps_n_um * 1e-6 * beta_star_m / (b * g))


def luminosity(n_per_bunch, bunches, e_gev, eps_n_um, beta_star_m, theta_c_urad=320.0,
               sigma_z_m=0.0755, m=M_P):
    """Peak luminosity in cm^-2 s^-1 for round beams: L = N^2 n_b f gamma F / (4 pi eps_n beta*)."""
    g = e_gev / m
    f = revolution_frequency(LHC["circumference"], e_gev - m, m)
    sig = beam_size_m(eps_n_um, beta_star_m, e_gev, m)
    F = geometric_factor(theta_c_urad, sigma_z_m, sig)
    L_m2 = n_per_bunch ** 2 * bunches * f * g * F / (4.0 * math.pi * eps_n_um * 1e-6 * beta_star_m)
    return L_m2 * 1e-4


def pileup(lumi_cm2s, bunches, sigma_mb=SIGMA_INEL_MB):
    f = revolution_frequency(LHC["circumference"], 6800.0, M_P)
    return lumi_cm2s * sigma_mb * 1e-27 / (bunches * f)


def events_per_second(lumi_cm2s, sigma_pb):
    return lumi_cm2s * sigma_pb * 1e-36


def chain_table(m=M_P):
    """Per stage: energy, gamma, beta, momentum, c - v, revolution frequency, dipole field."""
    rows = []
    for st in CHAIN:
        ek = st["ek"]
        mm = m
        row = {
            "key": st["key"], "year": st["year"], "size": st["size"], "shape": st["shape"],
            "ek": ek, "gamma": gamma(ek, mm), "beta": beta(ek, mm), "p": momentum(ek, mm),
            "deficit": speed_deficit(ek, mm), "moon_lag": moon_race_lag(ek, mm),
        }
        row["frev"] = revolution_frequency(st["size"], ek, mm) if st["shape"] == "ring" else 0.0
        row["field"] = dipole_field(row["p"], st["rho"]) if st["rho"] > 0 else 0.0
        rows.append(row)
    return rows


def ramp_energy(t_s, e0=450.0, e1=6800.0, duration=1200.0):
    """LHC energy ramp (GeV) — parabolic start, linear middle, parabolic end (about 20 min)."""
    if t_s <= 0:
        return e0
    if t_s >= duration:
        return e1
    x = t_s / duration
    s = x * x * (3.0 - 2.0 * x)
    return e0 + (e1 - e0) * s


# ---------------------------------------------------------------- lead ions
M_U = 0.9314941          # atomic mass unit, GeV
PB_A, PB_Z = 208, 82
# kinetic energy per nucleon at extraction (GeV/u), charge state, bending radius (m)
ION_CHAIN = [
    {"key": "linac3", "year": 1994, "size": 30.0, "ek_u": 0.0042, "q": 29, "rho": 0.0, "shape": "line"},
    {"key": "leir", "year": 2005, "size": 78.54, "ek_u": 0.0722, "q": 54, "rho": 4.26, "shape": "ring"},
    {"key": "ps", "year": 1959, "size": 628.32, "ek_u": 5.9, "q": 54, "rho": 70.079, "shape": "ring"},
    {"key": "sps", "year": 1976, "size": 6911.5, "ek_u": 176.4, "q": 82, "rho": 741.26, "shape": "ring"},
    {"key": "lhc", "year": 2010, "size": 26658.883, "ek_u": 6800.0 * PB_Z / PB_A - M_U, "q": 82,
     "rho": 2803.95, "shape": "ring"},
]


def ion_chain_table():
    """Lead ions per stage: energy per nucleon, gamma, beta, field for the charge state in that machine."""
    rows = []
    for st in ION_CHAIN:
        ek = st["ek_u"]
        g = gamma(ek, M_U)
        b = beta(ek, M_U)
        p_u = momentum(ek, M_U)
        row = {"key": st["key"], "year": st["year"], "size": st["size"], "shape": st["shape"], "ek": ek,
               "gamma": g, "beta": b, "p": p_u, "q": st["q"], "deficit": speed_deficit(ek, M_U),
               "moon_lag": moon_race_lag(ek, M_U),
               "frev": revolution_frequency(st["size"], ek, M_U) if st["shape"] == "ring" else 0.0,
               "field": dipole_field(PB_A * p_u / st["q"], st["rho"]) if st["rho"] > 0 else 0.0,
               "total_tev": (ek + M_U) * PB_A / 1000.0}
        rows.append(row)
    return rows
