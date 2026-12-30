"""Physics in the terminal: particles, accelerators, collisions, Higgs, decays, Feynman diagrams, QCD, CP
violation, neutrino oscillations and future colliders. Every command takes --json."""
import math

from . import out


# ---------------------------------------------------------------- particles
def _pdict(p, lang):
    from ..core import particles as P
    tau = P.lifetime(p)
    return {"key": p["key"], "symbol": p["sym"], "name": p["name"][lang], "pdg": p.get("pdg"), "kind": p["kind"],
            "mass_gev": p["mass"], "charge": p["q3"] / 3.0, "spin": p.get("spin"), "lifetime_s": tau,
            "ctau_m": P.ctau_m(p), "decays": [{"br": br, "products": prods} for br, prods in p.get("decays", [])],
            "discovered": p.get("disc"), "quarks": p.get("quarks")}


def cmd_particle(a):
    from ..core import particles as P
    lang = a.content_lang
    if a.key in (None, "list") or a.kind or a.search:
        ps = P.table()["particles"]
        if a.kind:
            ps = [p for p in ps if p["kind"] == a.kind]
        if a.search:
            t = a.search.lower()
            ps = [p for p in ps if t in p["key"].lower() or t in p["name"]["en"].lower()
                  or t in p["name"]["tr"].lower() or t in p["sym"].lower()]
        if a.json:
            out.emit([_pdict(p, lang) for p in ps])
            return 0
        out.table(["key", "symbol", "kind", "mass", "charge", "lifetime", "name"],
                  [(p["key"], p["sym"], p["kind"], P.mass_text(p["mass"]), P.charge_text(p["q3"]),
                    P.time_text(P.lifetime(p)) if P.lifetime(p) else "stable", p["name"][lang]) for p in ps],
                  ["l", "l", "l", "r", "r", "r", "l"])
        print(out.c(f"{len(ps)} particles · hdz particle KEY for details", "grey"))
        return 0
    try:
        p = P.get(a.key)
    except KeyError:
        cands = [q["key"] for q in P.table()["particles"] if a.key.lower() in q["key"].lower()
                 or a.key.lower() in q["name"]["en"].lower()]
        out.err(f"unknown particle {a.key!r}" + (f"; did you mean: {', '.join(cands[:8])}" if cands else ""))
        return 2
    d = _pdict(p, lang)
    if a.json:
        out.emit(d)
        return 0
    tau = d["lifetime_s"]
    out.title(f"{p['sym']}  {p['name']['en']} / {p['name']['tr']}")
    out.kv([("PDG id", p.get("pdg")), ("kind", p["kind"]), ("mass", P.mass_text(p["mass"])),
            ("charge", P.charge_text(p["q3"]) + " e"), ("spin", p.get("spin")),
            ("lifetime", "stable" if tau is None else P.time_text(tau)),
            ("cτ", None if d["ctau_m"] is None else P.length_text(d["ctau_m"])),
            ("quarks", " ".join(p["quarks"]) if p.get("quarks") else None),
            ("discovered", f"{p['disc']['year']} · {p['disc']['where']} · {p['disc']['who']}" if p.get("disc") else None)])
    if d["decays"]:
        print()
        out.table(["decay", "branching"], [("→ " + " ".join(x["products"]), f"{x['br'] * 100:.4g} %")
                                           for x in d["decays"]], ["l", "r"])
    return 0


# ---------------------------------------------------------------- accelerators
def cmd_chain(a):
    from ..core import accel
    rows = accel.ion_chain_table() if a.ions else accel.chain_table()
    if a.json:
        out.emit(rows)
        return 0
    out.title("CERN accelerator chain — " + ("lead ions (per nucleon)" if a.ions else "protons"))
    out.table(["stage", "since", "E_kin", "γ", "β", "c − v", "f_rev", "B"],
              [(r["key"], r["year"], out.fmt_e(r["ek"]) + ("/u" if a.ions else ""), f"{r['gamma']:.5g}",
                f"{r['beta']:.10f}", f"{r['deficit']:.4g} m/s", f"{r['frev']:,.0f} Hz" if r["frev"] else "—",
                f"{r['field']:.3f} T" if r["field"] else "—") for r in rows], ["l", "r", "r", "r", "r", "r", "r", "r"])
    if a.ions:
        print(out.c(f"LHC: {rows[-1]['total_tev']:.1f} TeV per Pb nucleus", "grey"))
    return 0


def cmd_ring(a):
    from ..core import accel
    m = accel.M_P if a.particle == "p" else 0.000510998950
    r_c = accel.R_P if a.particle == "p" else 2.8179403262e-15
    e = a.energy
    ek = e - m
    res = {"particle": a.particle, "energy_gev": e, "gamma": e / m, "beta": accel.beta(ek, m),
           "c_minus_v_m_s": accel.speed_deficit(ek, m), "momentum_gev": accel.momentum(ek, m),
           "field_t": accel.dipole_field(accel.momentum(ek, m), a.rho),
           "f_rev_hz": accel.revolution_frequency(a.circumference, ek, m),
           "sync_loss_ev_per_turn": accel.synchrotron_loss_ev(e, a.rho, m, r_c)}
    if a.particle == "p":
        L = accel.luminosity(a.protons, a.bunches, e, a.emittance, a.beta_star, a.crossing)
        res.update({"luminosity_cm2s": L, "pileup": accel.pileup(L, a.bunches),
                    "stored_energy_mj": accel.stored_energy_mj(a.protons, a.bunches, e),
                    "beam_size_um": accel.beam_size_m(a.emittance, a.beta_star, e) * 1e6,
                    "higgs_per_hour": accel.events_per_second(L, 55.0) * 3600})
    if a.json:
        out.emit(res)
        return 0
    out.title(f"Ring: {'protons' if a.particle == 'p' else 'electrons'} at {out.fmt_e(e)} "
              f"(ρ = {a.rho:g} m, C = {a.circumference:g} m)")
    rows = [("γ", f"{res['gamma']:.6g}"), ("β", f"{res['beta']:.12f}"), ("c − v", f"{res['c_minus_v_m_s']:.4g} m/s"),
            ("dipole field", f"{res['field_t']:.4f} T"), ("revolution", f"{res['f_rev_hz']:,.1f} Hz"),
            ("synchrotron loss", out.fmt_e(res["sync_loss_ev_per_turn"] * 1e-9) + " per turn")]
    if a.particle == "p":
        rows += [("luminosity", f"{res['luminosity_cm2s']:.3e} cm⁻² s⁻¹"), ("pile-up μ", f"{res['pileup']:.1f}"),
                 ("beam size at IP", f"{res['beam_size_um']:.2f} μm"),
                 ("stored energy / beam", f"{res['stored_energy_mj']:.0f} MJ"),
                 ("Higgs bosons / hour", f"{res['higgs_per_hour']:,.0f}")]
    out.kv(rows)
    return 0


# ---------------------------------------------------------------- collisions and the Higgs
def cmd_event(a):
    from ..core import detector, events
    if a.list:
        if a.json:
            out.emit({k: {kk: v for kk, v in p.items() if isinstance(v, (int, float, str))}
                      for k, p in events.PROCESSES.items()})
        else:
            out.table(["process", "group", "cross-section", "one collision in"], [
                (k, p["group"], f"{p['xs']:.3g} pb", f"{8.0e10 / p['xs']:.3g}") for k, p in events.PROCESSES.items()],
                ["l", "l", "r", "r"])
        return 0
    ev = events.generate(a.process, a.seed, a.pileup)
    s = events.summary(ev)
    sim = detector.simulate(ev, a.detector)
    r = sim["reco"]
    if a.json:
        d = ev.to_dict()
        d["reconstructed"] = {"met": r["met"], "masses": r["masses"], "leptons": len(r["leptons"]),
                              "photons": len(r["photons"]), "jets": len(r["jets"]), "tracks": len(sim["tracks"])}
        out.emit(d)
        return 0
    out.title(f"{a.process}  seed {a.seed}  pile-up {a.pileup}  detector {a.detector}")
    out.kv([("final particles", s["n_final"]), ("charged", s["n_charged"]), ("tracks", len(sim["tracks"])),
            ("leptons / photons / jets", f"{len(r['leptons'])} / {len(r['photons'])} / {len(r['jets'])}"),
            ("missing E_T", f"{r['met']:.1f} GeV")] + [(f"m({k})", f"{v:.2f} GeV") for k, v in r["masses"].items()])
    return 0


def cmd_higgs(a):
    from ..core import higgs as H
    chans = a.channels.split(",") if a.channels else H.ORDER
    zs = {ch: H.significance(ch, H.counts_at(H.history(ch), ch, a.lumi), a.lumi) for ch in chans}
    res = {"lumi_fb": a.lumi, "z": zs, "z_gg_4l": H.combined(zs.get("gg", 0.0), zs.get("4l", 0.0)),
           "z_all": H.combined_all(zs.values())}
    res["p0_all"] = H.p0(res["z_all"])
    if a.lumi >= 3 and "gg" in chans:
        m, lo, hi, mu, _c = H.fit_mass("gg", H.counts_at(H.history("gg"), "gg", a.lumi), a.lumi)
        res["mass_fit_gg"] = {"m": m, "minus": lo, "plus": hi, "mu": mu}
    if a.json:
        out.emit(res)
        return 0
    out.title(f"Higgs pseudo-data at {a.lumi:g} fb⁻¹")
    out.table(["channel", "local significance"], [(ch, f"{z:.2f} σ") for ch, z in zs.items()], ["l", "r"])
    out.kv([("γγ + 4ℓ", f"{res['z_gg_4l']:.2f} σ"), ("all listed", f"{res['z_all']:.2f} σ (p₀ = {res['p0_all']:.2e})")])
    if "mass_fit_gg" in res:
        f = res["mass_fit_gg"]
        out.kv([("m_H (γγ fit)", f"{f['m']:.2f} −{f['minus']:.2f} +{f['plus']:.2f} GeV, μ = {f['mu']:.2f}")])
    print(out.c("full likelihood analysis: hdz lab example higgs -o higgs.toml && hdz lab run higgs.toml", "grey"))
    return 0


def cmd_decay(a):
    from ..core import particles as P
    try:
        p = P.get(a.key)
    except KeyError:
        out.err(f"unknown particle {a.key!r}")
        return 2
    tau = P.lifetime(p)
    m = p["mass"]
    res = {"particle": a.key, "lifetime_s": tau, "momentum_gev": a.p}
    if tau is not None and m > 0:
        bg = a.p / m
        L = bg * tau * 299792458.0
        res.update({"beta_gamma": bg, "gamma": math.sqrt(1 + bg * bg), "decay_length_m": L,
                    "lab_lifetime_s": tau * math.sqrt(1 + bg * bg)})
        if a.distance is not None:
            res["survive_fraction"] = math.exp(-a.distance / L) if L > 0 else 0.0
    if a.json:
        out.emit(res)
        return 0
    out.title(f"{p['sym']} at p = {a.p:g} GeV")
    if tau is None:
        out.kv([("lifetime", "stable")])
        return 0
    out.kv([("lifetime (rest)", P.time_text(tau)), ("γ", f"{res['gamma']:.5g}"), ("βγ", f"{res['beta_gamma']:.5g}"),
            ("lifetime (lab)", P.time_text(res["lab_lifetime_s"])), ("mean decay length", P.length_text(res["decay_length_m"])),
            ("surviving after " + (f"{a.distance:g} m" if a.distance is not None else "—"),
             f"{res['survive_fraction'] * 100:.4g} %" if "survive_fraction" in res else None)])
    return 0


def cmd_feynman(a):
    from ..core import feynman as F
    if not a.key:
        rows = [(d["key"], d["title"], d["force"], d["order"]) for d in F.DIAGRAMS]
        if a.json:
            out.emit([{"key": r[0], "title": r[1], "force": r[2], "order": r[3]} for r in rows])
        else:
            out.table(["key", "process", "force", "vertices"], rows)
        return 0
    try:
        d = F.get(a.key)
    except Exception:
        d = None
    if not d:
        out.err(f"unknown diagram {a.key!r}; see: hdz feynman")
        return 2
    if a.json:
        out.emit({k: v for k, v in d.items() if k != "points"})
        return 0
    out.title(d["title"])
    out.kv([("force", d["force"]), ("coupling order", d["order"]), ("vertices", len(F.vertices(d)))])
    print()
    out.table(["from", "to", "line", "particle"], [(l[0], l[1], l[2], l[3] if len(l) > 3 else "") for l in d["lines"]])
    return 0


# ---------------------------------------------------------------- frontier physics
def cmd_qcd(a):
    from ..core import frontier as F
    if a.qcd_cmd == "alphas":
        qs = a.q or [5.0, 10.0, 91.188, 1000.0, 13600.0]
        res = []
        for q in qs:
            v = F.alpha_s(q)
            # one-loop running with five flavours: below a few GeV it leaves the perturbative region
            res.append({"Q_gev": q, "alpha_s": v if 0 < v < 1 else None})
        if a.json:
            out.emit(res)
        else:
            out.table(["Q", "αs(Q)"], [(out.fmt_e(r["Q_gev"]), f"{r['alpha_s']:.4f}" if r["alpha_s"] is not None
                                        else "non-perturbative") for r in res], ["r", "r"])
            print(out.c("one-loop running, 5 flavours, αs(m_Z) = 0.118", "grey"))
        return 0
    if a.qcd_cmd == "lumi":
        # σ ∝ (1/s) dL/dτ at τ = m²/s
        big = a.sqrt_s * 1000.0
        r = (F.gg_luminosity((a.mass / big) ** 2) / big ** 2) / (F.gg_luminosity((a.mass / 13600.0) ** 2) / 13600.0 ** 2)
        res = {"mass_gev": a.mass, "sqrt_s_tev": a.sqrt_s, "gg_lumi_ratio_vs_13_6": r}
        if a.json:
            out.emit(res)
        else:
            out.kv([(f"gg luminosity at {a.sqrt_s:g} TeV / 13.6 TeV (m = {out.fmt_e(a.mass)})", f"× {r:.3g}")])
        return 0
    if a.qcd_cmd == "pdf":
        xs = a.x or [0.001, 0.01, 0.1, 0.3, 0.5]
        res = [{"x": x, **{k: F.xf(k, x) for k in ("uv", "dv", "g", "sea")}} for x in xs]
        if a.json:
            out.emit(res)
        else:
            out.table(["x", "x·u_v", "x·d_v", "x·g", "x·sea"],
                      [(f"{r['x']:g}", f"{r['uv']:.4f}", f"{r['dv']:.4f}", f"{r['g']:.4f}", f"{r['sea']:.4f}") for r in res],
                      ["r"] * 5)
            fr = F.momentum_fractions()
            print(out.c("momentum fractions: " + ", ".join(f"{k} {v * 100:.0f} %" for k, v in fr.items()), "grey"))
        return 0
    return 2


def cmd_cp(a):
    from ..core import frontier as F
    ts = a.t or [0.0, 0.5, 1.0, 2.0, 4.0]
    res = []
    for t in ts:
        u, m = F.mixing(a.meson, t)
        res.append({"t_ps": t, "unmixed": u, "mixed": m, "asymmetry": F.cp_asymmetry(t, meson=a.meson)})
    if a.json:
        out.emit({"meson": a.meson, **F.B_MESONS[a.meson], "sin2beta": F.SIN2BETA, "points": res})
        return 0
    b = F.B_MESONS[a.meson]
    out.title(f"{b['label']}: τ = {b['tau_ps']} ps, Δm = {b['dm']} ps⁻¹, period {2 * math.pi / b['dm']:.3f} ps")
    out.table(["t (ps)", "still B", "now B̄", "A_CP(t)"],
              [(f"{r['t_ps']:g}", f"{r['unmixed']:.4f}", f"{r['mixed']:.4f}", f"{r['asymmetry']:+.4f}") for r in res],
              ["r"] * 4)
    return 0


def cmd_nu(a):
    from ..core import frontier as F
    if a.nu_cmd == "experiments":
        rows = []
        for e in F.EXPERIMENTS:
            p = F.oscillation(e["flavour"][0], e["flavour"][1], e["L"], e["E"], e["anti"])
            rows.append({**e, "flavour": "→".join(e["flavour"]), "probability": p})
        if a.json:
            out.emit(rows)
        else:
            out.table(["experiment", "L (km)", "E", "channel", "P"],
                      [(r["key"], f"{r['L']:g}", out.fmt_e(r["E"]), ("ν̄ " if r["anti"] else "ν ") + r["flavour"],
                        f"{r['probability']:.4f}") for r in rows], ["l", "r", "r", "l", "r"])
        return 0
    ps = {b: F.oscillation(a.source, b, a.L, a.E, a.anti, inverted=a.inverted) for b in ("e", "mu", "tau")}
    first_max = math.pi / (2 * 1.267 * F.NU["dm31"] / a.E)
    res = {"source": a.source, "L_km": a.L, "E_gev": a.E, "anti": a.anti, "inverted": a.inverted,
           "probabilities": ps, "first_max_km": first_max}
    if a.json:
        out.emit(res)
        return 0
    out.title(f"P({'ν̄' if a.anti else 'ν'}_{a.source} → ν_x) at L = {a.L:g} km, E = {out.fmt_e(a.E)}"
              + (" (inverted ordering)" if a.inverted else ""))
    out.table(["to", "probability"], [(b, f"{p:.5f}") for b, p in ps.items()], ["l", "r"])
    print(out.c(f"first atmospheric oscillation maximum at L ≈ {first_max:.0f} km", "grey"))
    return 0


def cmd_future(a):
    from ..core import frontier as F
    if a.future_cmd == "fcc-ee":
        rows = [{"stage": s, "sqrt_s_gev": e, "loss_gev_per_turn": F.fcc_ee_loss_gev(e / 2)} for s, e in F.FCC_EE_STAGES]
        if a.json:
            out.emit(rows)
        else:
            out.table(["stage", "√s", "beam E", "loss / turn"],
                      [(r["stage"], f"{r['sqrt_s_gev']:g} GeV", f"{r['sqrt_s_gev'] / 2:g} GeV",
                        f"{r['loss_gev_per_turn']:.4g} GeV") for r in rows], ["l", "r", "r", "r"])
        return 0
    if a.future_cmd == "field":
        b = F.field_for(a.sqrt_s, a.rho)
        if a.json:
            out.emit({"sqrt_s_tev": a.sqrt_s, "rho_m": a.rho, "field_t": b})
        else:
            out.kv([(f"dipole field for √s = {a.sqrt_s:g} TeV on ρ = {a.rho:g} m", f"{b:.2f} T")])
        return 0
    if a.json:
        out.emit(F.COLLIDERS)
        return 0
    out.table(["collider", "ring", "√s", "beams", "dipole", "luminosity", "pile-up", "Higgs / year", "start"],
              [(c["key"], f"{c['circ_km']} km", out.fmt_e(c["sqrt_s_tev"] * 1000), c["particles"], f"{c['field_t']} T",
                f"{c['lumi']:.1e}", c["pileup"], f"{c['higgs_per_year']:.2g}", c["start"]) for c in F.COLLIDERS],
              ["l", "r", "r", "l", "r", "r", "r", "r", "r"])
    return 0
