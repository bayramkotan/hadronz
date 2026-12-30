"""Command line: `hadronz` opens the app; sub-commands print the physics in the terminal."""
import argparse
import json
import sys

from . import __version__


def _cmd_particle(a):
    from .core import particles as P
    if a.key == "list":
        for p in P.table()["particles"]:
            print(f"{p['key']:10s} {p['sym']:6s} {P.mass_text(p['mass']):>14s}  {p['name']['en']}")
        return 0
    p = P.get(a.key)
    tau = P.lifetime(p)
    print(f"{p['sym']}  {p['name']['en']} / {p['name']['tr']}  (PDG {p['pdg']})")
    print(f"  mass     {P.mass_text(p['mass'])}")
    print(f"  charge   {P.charge_text(p['q3'])} e     spin {p['spin']}")
    print(f"  lifetime {'stable' if tau is None else P.time_text(tau)}")
    for br, prods in p.get("decays", []):
        print(f"  → {' '.join(prods):28s} {br * 100:8.4g} %")
    d = p.get("disc")
    if d:
        print(f"  discovered {d['year']} · {d['where']} · {d['who']}")
    return 0


def _cmd_chain(_a):
    from .core import accel
    print(f"{'stage':8s} {'E_kin':>12s} {'gamma':>10s} {'beta':>14s} {'c - v (m/s)':>14s} {'f_rev (Hz)':>12s} {'B (T)':>8s}")
    for r in accel.chain_table():
        ek = r["ek"]
        e = f"{ek * 1e3:.3g} MeV" if ek < 1 else (f"{ek:.4g} GeV" if ek < 1000 else f"{ek / 1e3:.3g} TeV")
        print(f"{r['key']:8s} {e:>12s} {r['gamma']:10.4g} {r['beta']:14.10f} {r['deficit']:14.4g} "
              f"{r['frev']:12.0f} {r['field']:8.3f}")
    return 0


def _cmd_event(a):
    from .core import detector, events
    ev = events.generate(a.process, a.seed, a.pileup)
    s = events.summary(ev)
    sim = detector.simulate(ev, a.detector)
    if a.json:
        d = ev.to_dict()
        d["reconstructed"] = {"met": sim["reco"]["met"], "masses": sim["reco"]["masses"]}
        print(json.dumps(d, ensure_ascii=False, indent=1))
        return 0
    print(f"{a.process}  seed {a.seed}  pile-up {a.pileup}  detector {a.detector}")
    print(f"  final particles {s['n_final']}  charged {s['n_charged']}  tracks {len(sim['tracks'])}")
    r = sim["reco"]
    print(f"  leptons {len(r['leptons'])}  photons {len(r['photons'])}  jets {len(r['jets'])}  MET {r['met']:.1f} GeV")
    for k, v in r["masses"].items():
        print(f"  {k:6s} = {v:8.2f} GeV")
    return 0


def _cmd_higgs(a):
    from .core import higgs as H
    out = {ch: H.significance(ch, H.counts_at(H.history(ch), ch, a.lumi), a.lumi) for ch in H.ORDER}
    zc = H.combined(out["gg"], out["4l"])
    print(f"L = {a.lumi:g} fb^-1   " + "   ".join(f"{ch} {z:.2f}" for ch, z in out.items()) + " (sigma)")
    print(f"gamma-gamma + 4 leptons {zc:.2f} sigma (p0 = {H.p0(zc):.2e})   all channels "
          f"{H.combined_all(out.values()):.2f} sigma")
    if a.lumi >= 3:
        m, lo, hi, mu, _c = H.fit_mass("gg", H.counts_at(H.history("gg"), "gg", a.lumi), a.lumi)
        print(f"m_H (gamma-gamma fit) = {m:.2f} -{lo:.2f} +{hi:.2f} GeV, signal strength {mu:.2f}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="hadronz", description="Particle physics, CERN and the LHC — learn by simulation.")
    ap.add_argument("--version", action="version", version=f"hadronz {__version__}")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("gui", help="open the desktop app (default)")
    p = sub.add_parser("particle", help="particle data (PDG 2024); 'list' for all")
    p.add_argument("key")
    sub.add_parser("chain", help="CERN accelerator chain: energy, gamma, speed, field")
    p = sub.add_parser("event", help="generate and reconstruct one collision")
    p.add_argument("--process", default="h_gg")
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--pileup", type=int, default=0)
    p.add_argument("--detector", default="cms", choices=["cms", "atlas", "alice", "lhcb"])
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("higgs", help="significance of the Higgs toy data at a luminosity")
    p.add_argument("--lumi", type=float, default=10.1)
    from .lab.cli import add_parser as add_lab
    add_lab(sub)
    a = ap.parse_args(argv)
    if a.cmd in (None, "gui"):
        from .ui.app import run
        return run(sys.argv[:1])
    if a.cmd == "lab":
        return a.func(a)
    return {"particle": _cmd_particle, "chain": _cmd_chain, "event": _cmd_event, "higgs": _cmd_higgs}[a.cmd](a)


if __name__ == "__main__":
    raise SystemExit(main())
