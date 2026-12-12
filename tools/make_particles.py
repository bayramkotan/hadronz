"""Write src/hadronz/data/particles.json — the one particle table read by the Python app,
the Node port and the Rust port. Values: PDG Review of Particle Physics 2024.

mass in GeV, q3 = 3 x electric charge, width in GeV (resonances) or tau in seconds,
decays as [branching fraction, [daughters]], disc = discovery (year, place, people).
"""
import json
import pathlib

P = []


def add(key, sym, en, tr, pdg, mass, q3, spin, kind, **kw):
    d = {"key": key, "sym": sym, "name": {"en": en, "tr": tr}, "pdg": pdg, "mass": mass,
         "q3": q3, "spin": spin, "kind": kind}
    d.update(kw)
    P.append(d)


# ---- quarks -------------------------------------------------------------
add("u", "u", "up quark", "yukarı kuark", 2, 0.00216, 2, "1/2", "quark", gen=1, color=True,
    disc={"year": 1968, "where": "SLAC", "who": "deep inelastic scattering (Friedman, Kendall, Taylor)"})
add("d", "d", "down quark", "aşağı kuark", 1, 0.00470, -1, "1/2", "quark", gen=1, color=True,
    disc={"year": 1968, "where": "SLAC", "who": "deep inelastic scattering (Friedman, Kendall, Taylor)"})
add("c", "c", "charm quark", "tılsım kuark", 4, 1.2730, 2, "1/2", "quark", gen=2, color=True,
    disc={"year": 1974, "where": "SLAC + BNL", "who": "J/psi (Richter, Ting)"})
add("s", "s", "strange quark", "acayip kuark", 3, 0.0935, -1, "1/2", "quark", gen=2, color=True,
    disc={"year": 1947, "where": "Manchester", "who": "kaons in cosmic rays (Rochester, Butler)"})
add("t", "t", "top quark", "üst kuark", 6, 172.57, 2, "1/2", "quark", gen=3, color=True, width=1.42,
    decays=[[0.998, ["W+", "b"]]],
    disc={"year": 1995, "where": "Fermilab", "who": "CDF and D0"})
add("b", "b", "bottom quark", "alt kuark", 5, 4.183, -1, "1/2", "quark", gen=3, color=True,
    disc={"year": 1977, "where": "Fermilab", "who": "Upsilon (Lederman)"})
# ---- leptons ------------------------------------------------------------
add("e-", "e⁻", "electron", "elektron", 11, 0.00051099895, -3, "1/2", "lepton", gen=1, stable=True,
    disc={"year": 1897, "where": "Cavendish, Cambridge", "who": "J. J. Thomson"})
add("mu-", "μ⁻", "muon", "müon", 13, 0.1056583755, -3, "1/2", "lepton", gen=2, tau=2.1969811e-6,
    decays=[[1.0, ["e-", "anti_nu_e", "nu_mu"]]],
    disc={"year": 1936, "where": "Caltech", "who": "Anderson, Neddermeyer (cosmic rays)"})
add("tau-", "τ⁻", "tau", "tau", 15, 1.77686, -3, "1/2", "lepton", gen=3, tau=2.903e-13,
    decays=[[0.6479, ["hadrons", "nu_tau"]], [0.1782, ["e-", "anti_nu_e", "nu_tau"]],
            [0.1739, ["mu-", "anti_nu_mu", "nu_tau"]]],
    disc={"year": 1975, "where": "SLAC", "who": "Martin Perl"})
add("nu_e", "νₑ", "electron neutrino", "elektron nötrinosu", 12, 0.0, 0, "1/2", "lepton", gen=1,
    stable=True, disc={"year": 1956, "where": "Savannah River reactor", "who": "Cowan, Reines"})
add("nu_mu", "ν_μ", "muon neutrino", "müon nötrinosu", 14, 0.0, 0, "1/2", "lepton", gen=2,
    stable=True, disc={"year": 1962, "where": "BNL", "who": "Lederman, Schwartz, Steinberger"})
add("nu_tau", "ν_τ", "tau neutrino", "tau nötrinosu", 16, 0.0, 0, "1/2", "lepton", gen=3,
    stable=True, disc={"year": 2000, "where": "Fermilab", "who": "DONUT"})
# ---- bosons -------------------------------------------------------------
add("g", "g", "gluon", "gluon", 21, 0.0, 0, "1", "gauge", force="strong", color=True, stable=True,
    disc={"year": 1979, "where": "DESY (PETRA)", "who": "TASSO, three-jet events"})
add("gamma", "γ", "photon", "foton", 22, 0.0, 0, "1", "gauge", force="em", stable=True,
    disc={"year": 1923, "where": "Washington University", "who": "Compton (Einstein 1905)"})
add("Z", "Z⁰", "Z boson", "Z bozonu", 23, 91.1880, 0, "1", "gauge", force="weak", width=2.4955,
    decays=[[0.6991, ["hadrons"]], [0.2000, ["nu", "anti_nu"]], [0.03363, ["e-", "e+"]],
            [0.03366, ["mu-", "mu+"]], [0.03370, ["tau-", "tau+"]]],
    disc={"year": 1983, "where": "CERN (SPS collider)", "who": "UA1 and UA2 (Rubbia, van der Meer)"})
add("W+", "W⁺", "W boson", "W bozonu", 24, 80.3692, 3, "1", "gauge", force="weak", width=2.085,
    decays=[[0.6741, ["hadrons"]], [0.1071, ["e+", "nu_e"]], [0.1063, ["mu+", "nu_mu"]],
            [0.1138, ["tau+", "nu_tau"]]],
    disc={"year": 1983, "where": "CERN (SPS collider)", "who": "UA1 and UA2 (Rubbia, van der Meer)"})
add("H", "H", "Higgs boson", "Higgs bozonu", 25, 125.20, 0, "0", "scalar", width=0.0037,
    decays=[[0.582, ["b", "anti_b"]], [0.214, ["W+", "W-"]], [0.082, ["g", "g"]],
            [0.0627, ["tau-", "tau+"]], [0.0289, ["c", "anti_c"]], [0.0262, ["Z", "Z"]],
            [0.00227, ["gamma", "gamma"]], [0.00153, ["Z", "gamma"]], [0.000218, ["mu-", "mu+"]]],
    disc={"year": 2012, "where": "CERN (LHC)", "who": "ATLAS and CMS, announced 4 July 2012"})
# ---- hadrons ------------------------------------------------------------
add("p", "p", "proton", "proton", 2212, 0.93827208816, 3, "1/2", "baryon", quarks="uud", stable=True,
    disc={"year": 1919, "where": "Manchester", "who": "Rutherford"})
add("n", "n", "neutron", "nötron", 2112, 0.93956542052, 0, "1/2", "baryon", quarks="udd", tau=878.4,
    decays=[[1.0, ["p", "e-", "anti_nu_e"]]],
    disc={"year": 1932, "where": "Cavendish, Cambridge", "who": "Chadwick"})
add("pi+", "π⁺", "charged pion", "yüklü pion", 211, 0.13957039, 3, "0", "meson", quarks="u d̄",
    tau=2.6033e-8, decays=[[0.99988, ["mu+", "nu_mu"]], [0.000123, ["e+", "nu_e"]]],
    disc={"year": 1947, "where": "Bristol", "who": "Powell, Lattes, Occhialini (cosmic rays)"})
add("pi0", "π⁰", "neutral pion", "nötr pion", 111, 0.1349768, 0, "0", "meson", quarks="uū/dd̄",
    tau=8.43e-17, decays=[[0.98823, ["gamma", "gamma"]], [0.01174, ["e+", "e-", "gamma"]]],
    disc={"year": 1950, "where": "Berkeley", "who": "Bjorklund et al."})
add("K+", "K⁺", "charged kaon", "yüklü kaon", 321, 0.493677, 3, "0", "meson", quarks="u s̄",
    tau=1.2380e-8, decays=[[0.6356, ["mu+", "nu_mu"]], [0.2067, ["pi+", "pi0"]],
                           [0.05583, ["pi+", "pi+", "pi-"]], [0.0507, ["pi0", "e+", "nu_e"]]],
    disc={"year": 1947, "where": "Manchester", "who": "Rochester, Butler"})
add("K0S", "K⁰ₛ", "K-short", "K-kısa", 310, 0.497611, 0, "0", "meson", quarks="ds̄ ± sd̄",
    tau=8.954e-11, decays=[[0.6920, ["pi+", "pi-"]], [0.3069, ["pi0", "pi0"]]],
    disc={"year": 1947, "where": "Manchester", "who": "Rochester, Butler (V particles)"})
add("eta", "η", "eta meson", "eta mezonu", 221, 0.547862, 0, "0", "meson", quarks="uū+dd̄−2ss̄",
    width=1.31e-6, decays=[[0.3936, ["gamma", "gamma"]], [0.3257, ["pi0", "pi0", "pi0"]],
                           [0.2292, ["pi+", "pi-", "pi0"]]],
    disc={"year": 1961, "where": "Berkeley", "who": "Pevsner et al."})
add("rho0", "ρ⁰", "rho meson", "rho mezonu", 113, 0.77526, 0, "1", "meson", quarks="uū/dd̄",
    width=0.1491, decays=[[1.0, ["pi+", "pi-"]]],
    disc={"year": 1961, "where": "BNL", "who": "Erwin et al."})
add("phi", "φ", "phi meson", "phi mezonu", 333, 1.019461, 0, "1", "meson", quarks="s s̄",
    width=0.004249, decays=[[0.491, ["K+", "K-"]], [0.339, ["K0L", "K0S"]]],
    disc={"year": 1962, "where": "BNL", "who": "Connolly et al."})
add("Jpsi", "J/ψ", "J/psi", "J/psi", 443, 3.096900, 0, "1", "meson", quarks="c c̄", width=9.26e-5,
    decays=[[0.877, ["hadrons"]], [0.05971, ["e+", "e-"]], [0.05961, ["mu+", "mu-"]]],
    disc={"year": 1974, "where": "SLAC + BNL", "who": "Richter, Ting — the November Revolution"})
add("D0", "D⁰", "D meson", "D mezonu", 421, 1.86484, 0, "0", "meson", quarks="c ū", tau=4.103e-13,
    decays=[[0.03947, ["K-", "pi+"]], [0.1446, ["K-", "pi+", "pi0"]]],
    disc={"year": 1976, "where": "SLAC", "who": "Mark I (Goldhaber, Pierre et al.)"})
add("B0", "B⁰", "B meson", "B mezonu", 511, 5.27966, 0, "0", "meson", quarks="d b̄", tau=1.517e-12,
    decays=[[0.000891, ["Jpsi", "K0S"]], [0.00002, ["K+", "pi-"]]],
    disc={"year": 1983, "where": "Cornell (CESR)", "who": "CLEO"})
add("Upsilon", "Υ", "Upsilon", "Upsilon", 553, 9.46040, 0, "1", "meson", quarks="b b̄", width=5.402e-5,
    decays=[[0.0248, ["mu+", "mu-"]], [0.0238, ["e+", "e-"]], [0.026, ["tau+", "tau-"]]],
    disc={"year": 1977, "where": "Fermilab", "who": "Lederman (E288)"})
add("Lambda", "Λ⁰", "Lambda baryon", "Lambda baryonu", 3122, 1.115683, 0, "1/2", "baryon",
    quarks="uds", tau=2.632e-10, decays=[[0.641, ["p", "pi-"]], [0.359, ["n", "pi0"]]],
    disc={"year": 1950, "where": "Manchester", "who": "Hopper, Biswas (V particles)"})
add("Delta++", "Δ⁺⁺", "Delta baryon", "Delta baryonu", 2224, 1.232, 6, "3/2", "baryon", quarks="uuu",
    width=0.117, decays=[[0.994, ["p", "pi+"]]],
    disc={"year": 1952, "where": "Chicago", "who": "Fermi et al. (pion–nucleon scattering)"})
add("Xi-", "Ξ⁻", "Xi baryon", "Ksi baryonu", 3312, 1.32171, -3, "1/2", "baryon", quarks="dss",
    tau=1.639e-10, decays=[[0.99887, ["Lambda", "pi-"]]],
    disc={"year": 1952, "where": "Manchester", "who": "Armenteros et al. (cosmic rays)"})
add("Omega-", "Ω⁻", "Omega baryon", "Omega baryonu", 3334, 1.67245, -3, "3/2", "baryon", quarks="sss",
    tau=8.21e-11, decays=[[0.678, ["Lambda", "K-"]], [0.236, ["Xi0", "pi-"]], [0.086, ["Xi-", "pi0"]]],
    disc={"year": 1964, "where": "BNL", "who": "Barnes et al. — predicted by Gell-Mann in 1962"})
add("Lambda_b", "Λ_b⁰", "Lambda-b baryon", "Lambda-b baryonu", 5122, 5.61960, 0, "1/2", "baryon",
    quarks="udb", tau=1.471e-12, decays=[[0.0049, ["Lambda_c+", "pi-"]]],
    disc={"year": 1991, "where": "CERN (SPS collider)", "who": "UA1"})

# antiparticle names used in decay lists resolve through this map
ANTI = {"e+": "e-", "mu+": "mu-", "tau+": "tau-", "W-": "W+", "pi-": "pi+", "K-": "K+",
        "anti_nu_e": "nu_e", "anti_nu_mu": "nu_mu", "anti_nu_tau": "nu_tau",
        "anti_b": "b", "anti_c": "c", "anti_t": "t", "anti_p": "p"}

out = {"source": "PDG Review of Particle Physics 2024 (S. Navas et al., Phys. Rev. D 110, 030001)",
       "units": {"mass": "GeV", "width": "GeV", "tau": "s", "q3": "3 x charge in units of e"},
       "anti": ANTI, "particles": P}
path = pathlib.Path(__file__).resolve().parents[1] / "src" / "hadronz" / "data" / "particles.json"
path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(path, len(P), "particles")
