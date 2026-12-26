import json
import math
import pathlib
import re

from hadronz.core import accel, concepts, detector, events, higgs, i18n, kin, lessons, particles, quiz
from hadronz.core.rng import Rng

GOLDEN = json.loads((pathlib.Path(__file__).parent / "golden.json").read_text())


def test_rng_golden():
    r = Rng(42)
    assert [r.next() for _ in range(20)] == GOLDEN["rng42"]


def test_events_golden():
    for proc, ref in GOLDEN["events_seed5_pu3"].items():
        ev = events.generate(proc, 5, 3)
        assert len(ev.particles) == len(ref["particles"])
        for p, r in zip(ev.particles, ref["particles"]):
            assert p["key"] == r[0]
            assert all(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12) for a, b in zip(p["p4"], r[2:6]))


def test_resonance_masses():
    for seed in range(1, 30):
        ev = events.generate("h_gg", seed)
        assert abs(events.summary(ev)["prompt_mass"] - 125.2) < 0.5
        ev = events.generate("z_mumu", seed)
        assert 60 <= events.summary(ev)["prompt_mass"] <= 120


def test_four_momentum_conservation_in_decays():
    parent = kin.from_pt_y_phi_m(40.0, 0.7, 1.1, 91.19)
    a, b = kin.decay2(parent, 0.105, 0.105, 0.3, -2.0)
    s = kin.add(a, b)
    assert all(math.isclose(x, y, abs_tol=1e-9) for x, y in zip(s, parent))
    assert math.isclose(kin.mass(s), 91.19, rel_tol=1e-9)


def test_reconstruction_finds_the_higgs():
    hits = 0
    for seed in range(1, 40):
        ev = events.generate("h_gg", seed, 10)
        sim = detector.simulate(ev, "cms")
        m = sim["reco"]["masses"].get("m_gg")
        if m is not None and abs(m - 125.2) < 6:
            hits += 1
    assert hits > 25


def test_track_radius():
    v = kin.from_pt_eta_phi_m(1.0, 0.0, 0.0, 0.13957)
    _pts, R = detector.helix(v, 1, (0.0, 0.0, 0.0), 3.8, 5.0, 5.0)
    assert math.isclose(R, 1.0 / (0.299792458 * 3.8), rel_tol=1e-9)


def test_accelerator_numbers():
    rows = {r["key"]: r for r in accel.chain_table()}
    assert abs(rows["lhc"]["frev"] - 11245) < 2
    assert abs(rows["lhc"]["field"] - 8.09) < 0.02
    assert abs(rows["linac4"]["beta"] - 0.52) < 0.01
    B7 = accel.dipole_field(accel.momentum(7000 - accel.M_P), accel.LHC["rho"])
    assert abs(B7 - 8.33) < 0.02
    assert abs(accel.synchrotron_loss_ev(6800.0, accel.LHC["rho"]) - 5900) < 300
    assert 3.0e9 < accel.synchrotron_loss_ev(104.5, 3026.0, accel.M_E, accel.R_E) < 3.6e9
    assert 340 < accel.stored_energy_mj(1.15e11, 2808, 7000.0) < 380


def test_higgs_discovery_story():
    gg, fl = higgs.history("gg"), higgs.history("4l")
    z = lambda L: higgs.combined(higgs.significance("gg", higgs.counts_at(gg, "gg", L), L),
                                 higgs.significance("4l", higgs.counts_at(fl, "4l", L), L))
    assert 2.0 < z(4.8) < 4.0
    assert z(10.1) > 5.0
    assert z(30.0) > z(10.1)
    assert math.isclose(higgs.significance("gg", GOLDEN["higgs"]["gg"]["counts_10_1"], 10.1),
                        GOLDEN["higgs"]["gg"]["z_10_1"])


def test_particles_table():
    sm = particles.standard_model()
    assert len(sm) == 17
    assert particles.get("e+")["q3"] == 3
    assert particles.charge("u") == 2 / 3
    t = particles.lifetime(particles.get("Z"))
    assert 2e-25 < t < 3e-25


def test_texts_complete_and_links_valid():
    link = re.compile(r"\[\[(\w+)\|")
    for page in i18n.PAGES:
        st = lessons.steps(page)
        assert st, page
        for s in st:
            for lang in ("tr", "en"):
                title, body = lessons.text(s, lang)
                assert title and body
                for k in link.findall(body):
                    assert k in concepts.C, (page, k)
            for k in s["concepts"]:
                assert k in concepts.C
    for k, c in concepts.C.items():
        for lang in ("tr", "en"):
            assert len(c[lang]) == 3 and all(c[lang])
            for kk in link.findall(c[lang][1]):
                assert kk in concepts.C, (k, kk)
    for key, (a, b) in i18n.S.items():
        assert a and b, key
    for q in quiz.Q:
        assert q["concept"] in concepts.C
        assert len(q["tr"][1]) == len(q["en"][1]) == 4


def test_all_higgs_channels_and_mass_fit():
    zs = []
    for ch in higgs.ORDER:
        h = higgs.history(ch)
        c = higgs.counts_at(h, ch, 30.0)
        z = higgs.significance(ch, c, 30.0)
        assert z > 2.0, ch
        zs.append(z)
    assert higgs.combined_all(zs) > 10.0
    h = higgs.history("gg")
    m, minus, plus, mu, curve = higgs.fit_mass("gg", higgs.counts_at(h, "gg", 30.0), 30.0)
    assert abs(m - 125.2) < 1.0 and 0 < minus < 1.5 and 0 < plus < 1.5


def test_frontier_physics():
    from hadronz.core import frontier as F
    # three-flavour probabilities add up to one, T2K appearance is a few per cent
    for a in ("e", "mu"):
        tot = sum(F.oscillation(a, b, 810.0, 2.0) for b in ("e", "mu", "tau"))
        assert abs(tot - 1.0) < 1e-9
    assert 0.03 < F.oscillation("mu", "e", 295.0, 0.6) < 0.08
    assert abs(F.oscillation_avg("mu", "e", 294.99, 295.01, 0.6) - F.oscillation("mu", "e", 295.0, 0.6)) < 1e-4
    # alpha_s falls with scale; heavier final states gain more from a bigger collider
    assert F.alpha_s(10.0) > F.alpha_s(91.19) > F.alpha_s(1000.0)
    r_h = F.gg_luminosity((125.0 / 100000.0) ** 2) / F.gg_luminosity((125.0 / 13600.0) ** 2)
    assert r_h > 5
    # synchrotron loss grows as E^4
    assert abs(F.fcc_ee_loss_gev(182.5) / F.fcc_ee_loss_gev(91.25) - 16.0) < 1e-6


def test_ion_chain():
    rows = {r["key"]: r for r in accel.ion_chain_table()}
    assert list(rows) == ["linac3", "leir", "ps", "sps", "lhc"]
    assert abs(rows["lhc"]["field"] - 8.09) < 0.05
    assert 550 < rows["lhc"]["total_tev"] < 565


def test_alice_and_lhcb_simulation():
    ev = events.generate("jpsi", 5, 0)
    for geo in ("alice", "lhcb", "cms", "atlas"):
        sim = detector.simulate(ev, geo)
        assert "reco" in sim and "deposits" in sim
