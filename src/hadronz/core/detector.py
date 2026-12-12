"""Detector simulation and reconstruction for the event display.

Two simplified general-purpose detectors with the real radii of their sub-detectors:
CMS-like (3.8 T solenoid, iron return yoke that bends muons back) and ATLAS-like (2 T solenoid,
air-core toroids). Charged particles follow helices in the solenoid field, electrons and photons
shower in the electromagnetic calorimeter, hadrons in the hadronic one, muons cross everything
and neutrinos escape — visible only as missing transverse momentum.
"""
import math

from . import kin
from .rng import Rng

GEOMETRIES = {
    "cms": {
        "b_in": 3.8, "b_out": -2.0, "solenoid_r": 2.95, "tracker_z": 2.7,
        "layers": [
            {"key": "beampipe", "r0": 0.0215, "r1": 0.0225},
            {"key": "pixel", "r0": 0.029, "r1": 0.160, "hits": [0.029, 0.068, 0.109, 0.160]},
            {"key": "strip", "r0": 0.25, "r1": 1.08,
             "hits": [0.255, 0.339, 0.418, 0.498, 0.608, 0.692, 0.780, 0.868, 0.965, 1.080]},
            {"key": "ecal", "r0": 1.29, "r1": 1.52},
            {"key": "hcal", "r0": 1.77, "r1": 2.95},
            {"key": "solenoid", "r0": 2.95, "r1": 3.8},
            {"key": "muon", "r0": 4.0, "r1": 7.4, "hits": [4.2, 5.1, 6.1, 7.2]},
        ],
    },
    "atlas": {
        "b_in": 2.0, "b_out": 0.0, "solenoid_r": 1.2, "tracker_z": 2.7,
        "layers": [
            {"key": "beampipe", "r0": 0.0235, "r1": 0.0245},
            {"key": "pixel", "r0": 0.033, "r1": 0.1225, "hits": [0.033, 0.0505, 0.0885, 0.1225]},
            {"key": "strip", "r0": 0.299, "r1": 0.514, "hits": [0.299, 0.371, 0.443, 0.514]},
            {"key": "trt", "r0": 0.554, "r1": 1.082,
             "hits": [0.56 + 0.0145 * i for i in range(36)]},
            {"key": "solenoid", "r0": 1.23, "r1": 1.28},
            {"key": "ecal", "r0": 1.5, "r1": 1.97},
            {"key": "hcal", "r0": 2.28, "r1": 4.25},
            {"key": "muon", "r0": 4.5, "r1": 10.5, "hits": [5.0, 7.5, 10.0]},
        ],
    },
}


def layer(geo, key):
    for L in geo["layers"]:
        if L["key"] == key:
            return L
    return None


def tracker_hit_radii(geo):
    out = []
    for L in geo["layers"]:
        if L["key"] in ("pixel", "strip", "trt"):
            out.extend(L["hits"])
    return out


# resolutions: sigma/E = a/sqrt(E) (+) b (stochastic, constant terms)
RES = {"ecal": (0.028, 0.003), "hcal": (1.0, 0.05)}


def _smear_energy(rng, e, kind):
    a, b = RES[kind]
    s = math.hypot(a / math.sqrt(max(e, 1e-3)), b)
    return max(0.0, e * (1.0 + rng.gauss(0.0, s)))


def _smear_pt(rng, ptv):
    # sigma(pT)/pT = 1.5% x pT/100 GeV (+) 0.5%: curvature resolution of a silicon tracker
    s = math.hypot(0.015 * ptv / 100.0, 0.005)
    return max(0.05, ptv * (1.0 + rng.gauss(0.0, s)))


def helix(v, q, vtx, b_t, r_stop, z_half, max_turn=2.2 * math.pi, step=0.01):
    """Points (x, y, z) of a charged track in a uniform field along z, until radius r_stop,
    |z| > z_half or max_turn radians of turning (low-pT particles loop: "curlers")."""
    ptv = kin.pt(v)
    x, y, z = vtx
    pts = [(x, y, z)]
    if ptv < 1e-9:
        return pts, 0.0
    R = ptv / (kin.GEV_PER_TESLA_METER * abs(b_t)) if b_t != 0 and q != 0 else 1e12
    h = 1.0 if q * b_t > 0 else -1.0
    phi0 = math.atan2(v[2], v[1])
    dzds = v[3] / ptv
    if R > 1e6:
        # straight line
        n = 200
        for i in range(1, n + 1):
            s = r_stop * 1.2 * i / n
            px, py = x + s * math.cos(phi0), y + s * math.sin(phi0)
            pz = z + s * dzds
            if math.hypot(px, py) > r_stop or abs(pz) > z_half:
                break
            pts.append((px, py, pz))
        return pts, R
    cx = x + h * R * math.sin(phi0)
    cy = y - h * R * math.cos(phi0)
    dt = min(step / R, 0.02)
    t = 0.0
    while t < max_turn:
        t += dt
        a = phi0 - h * t
        px = cx - h * R * math.sin(a)
        py = cy + h * R * math.cos(a)
        pz = z + dzds * R * t
        if math.hypot(px, py) > r_stop or abs(pz) > z_half:
            break
        pts.append((px, py, pz))
    return pts, R


def _crossings(pts, radii):
    """Interpolated points where the polyline first crosses each radius."""
    hits = []
    r_prev = math.hypot(pts[0][0], pts[0][1])
    want = sorted(radii)
    k = 0
    for i in range(1, len(pts)):
        r = math.hypot(pts[i][0], pts[i][1])
        while k < len(want) and r_prev < want[k] <= r:
            f = (want[k] - r_prev) / (r - r_prev) if r != r_prev else 0.0
            a, b = pts[i - 1], pts[i]
            hits.append((a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1]), a[2] + f * (b[2] - a[2])))
            k += 1
        if r < r_prev:
            # the particle is curling back in: no more outward crossings
            break
        r_prev = r
    return hits


def _straight_to(phi0, eta0, vtx, r):
    """Point of a straight line from vtx in direction (phi, eta) at radius r (vtx near the axis)."""
    x = vtx[0] + r * math.cos(phi0)
    y = vtx[1] + r * math.sin(phi0)
    z = vtx[2] + r * math.sinh(eta0)
    return (x, y, z)


def simulate(ev, geo_key="cms", b_scale=1.0, seed_offset=7919):
    """Run the event through the detector: tracks, calorimeter deposits, muon hits, objects."""
    geo = GEOMETRIES[geo_key]
    rng = Rng(ev.seed * 2654435761 + seed_offset)
    b_in = geo["b_in"] * b_scale
    b_out = geo["b_out"] * b_scale
    ecal = layer(geo, "ecal")
    hcal = layer(geo, "hcal")
    muon = layer(geo, "muon")
    trk_r = [r for r in tracker_hit_radii(geo)]
    r_trk_out = max(trk_r)
    z_half = geo["tracker_z"]

    tracks, deposits, muon_hits, objects = [], [], [], []
    vis_px = vis_py = 0.0
    for idx, p in enumerate(ev.particles):
        if not p["final"]:
            continue
        key = p["key"]
        v = p["p4"]
        q = p["q"]
        et = kin.eta(v)
        ph = kin.phi(v)
        ptv = kin.pt(v)
        invisible = key.startswith("nu") or key.startswith("anti_nu")
        if invisible or abs(et) > 4.9:
            # the generator has no initial-state radiation to balance the hard system, so the true
            # missing momentum is taken directly from the invisible particles (and lost forward ones)
            vis_px -= v[1]
            vis_py -= v[2]
            continue
        is_mu = key.startswith("mu")
        is_e = key in ("e-", "e+")
        is_g = key == "gamma"
        rec = {"index": idx, "key": key, "q": q, "pt": ptv, "eta": et, "phi": ph,
               "tag": p["tag"], "prompt": p["prompt"]}
        stop = ecal["r0"] if (is_e or not is_mu) else muon["r1"]
        if q != 0 and abs(et) < 2.5:
            r_end = min(stop, geo["solenoid_r"]) if not is_mu else geo["solenoid_r"]
            pts, R = helix(v, q, p["vtx"], b_in, r_end, z_half if not is_mu else 6.5)
            hits = _crossings(pts, trk_r)
            rec.update({"points": pts, "hits": hits, "radius": R,
                        "pt_meas": _smear_pt(rng, ptv), "reach": math.hypot(*pts[-1][:2])})
            if is_mu and pts and rec["reach"] >= geo["solenoid_r"] - 0.01:
                # continue outside the solenoid; the CMS yoke field bends the other way
                last = pts[-1]
                prev = pts[-2] if len(pts) > 1 else (0.0, 0.0, 0.0)
                d = math.atan2(last[1] - prev[1], last[0] - prev[0])
                pt_dir = (0.0, ptv * math.cos(d), ptv * math.sin(d), v[3])
                pts2, _ = helix(pt_dir, q, last, b_out, muon["r1"], 12.0)
                rec["points"] = pts + pts2[1:]
                mh = _crossings(pts2, muon["hits"])
                rec["muon_hits"] = mh
                muon_hits.extend(mh)
            tracks.append(rec)
        elif q != 0:
            rec["points"] = []
            rec["hits"] = []
        # calorimetry
        if is_mu:
            deposits.append({"index": idx, "kind": "ecal", "e": 0.3, "phi": _phi_at(rec, ecal["r0"], ph),
                             "eta": et})
            deposits.append({"index": idx, "kind": "hcal", "e": 2.0, "phi": _phi_at(rec, hcal["r0"], ph),
                             "eta": et})
        elif is_e or is_g:
            deposits.append({"index": idx, "kind": "ecal", "e": _smear_energy(rng, v[0], "ecal"),
                             "phi": _phi_at(rec, ecal["r0"], ph), "eta": et})
        else:
            # hadrons: start showering in the ECAL, most energy in the HCAL
            if q != 0 and rec.get("reach", 0) < ecal["r0"] - 0.05:
                pass  # curled up in the tracker
            else:
                f = 0.25 + 0.2 * rng.next()
                deposits.append({"index": idx, "kind": "ecal", "e": v[0] * f,
                                 "phi": _phi_at(rec, ecal["r0"], ph), "eta": et})
                deposits.append({"index": idx, "kind": "hcal",
                                 "e": _smear_energy(rng, v[0] * (1.0 - f), "hcal"),
                                 "phi": _phi_at(rec, hcal["r0"], ph), "eta": et})
        objects.append(rec)

    met_x, met_y = -vis_px, -vis_py
    met_x += rng.gauss(0.0, 3.0)
    met_y += rng.gauss(0.0, 3.0)
    reco = reconstruct(ev, objects, met_x, met_y)
    return {"geo": geo_key, "b_in": b_in, "b_out": b_out, "tracks": tracks, "deposits": deposits,
            "muon_hits": muon_hits, "met": (met_x, met_y), "reco": reco}


def _phi_at(rec, r, fallback):
    pts = rec.get("points")
    if not pts:
        return fallback
    for (x, y, _z) in pts:
        if math.hypot(x, y) >= r:
            return math.atan2(y, x)
    x, y, _ = pts[-1]
    if math.hypot(x, y) < 0.05:
        return fallback
    return math.atan2(y, x)


def _isolated(ev, i, cone=0.3, frac=0.15):
    v = ev.particles[i]["p4"]
    s = 0.0
    for j, p in enumerate(ev.particles):
        if j == i or not p["final"] or p["key"].startswith(("nu", "anti_nu")):
            continue
        if kin.delta_r(v, p["p4"]) < cone:
            s += kin.pt(p["p4"])
    return s < frac * kin.pt(v)


def reconstruct(ev, objects, met_x, met_y):
    """Particle identification plus cone jets (R = 0.4) and the invariant masses that matter."""
    leptons, photons, used = [], [], set()
    for o in objects:
        k = o["key"]
        i = o["index"]
        if abs(o["eta"]) > 2.5:
            continue
        if k.startswith("mu") and o["pt"] > 3.0 and _isolated(ev, i, 0.3, 0.3):
            leptons.append({"type": "mu", "q": o["q"], "index": i,
                            "p4": _scaled(ev.particles[i]["p4"], o.get("pt_meas", o["pt"]) / o["pt"])})
            used.add(i)
        elif k in ("e-", "e+") and o["pt"] > 5.0 and _isolated(ev, i):
            leptons.append({"type": "e", "q": o["q"], "index": i, "p4": ev.particles[i]["p4"]})
            used.add(i)
        elif k == "gamma" and o["pt"] > 10.0 and _isolated(ev, i):
            photons.append({"type": "gamma", "q": 0, "index": i, "p4": ev.particles[i]["p4"]})
            used.add(i)
    # cone jets from everything else (pile-up excluded by vertex association)
    cands = [o for o in objects if o["index"] not in used and o["tag"] != "pu"]
    cands.sort(key=lambda o: -o["pt"])
    jets = []
    taken = set()
    for seed in cands:
        if seed["index"] in taken or seed["pt"] < 2.0:
            continue
        members = []
        sv = ev.particles[seed["index"]]["p4"]
        for o in cands:
            if o["index"] in taken:
                continue
            if kin.delta_r(sv, ev.particles[o["index"]]["p4"]) < 0.4:
                members.append(o["index"])
        for m in members:
            taken.add(m)
        jv = kin.add(*[ev.particles[m]["p4"] for m in members])
        if kin.pt(jv) > 20.0 and abs(kin.eta(jv)) < 4.5:
            disp = 0.0
            for m in members:
                x, y, _ = ev.particles[m]["vtx"]
                disp = max(disp, math.hypot(x, y))
            jets.append({"type": "jet", "p4": jv, "members": members, "btag": disp > 0.0015})
    leptons.sort(key=lambda o: -kin.pt(o["p4"]))
    photons.sort(key=lambda o: -kin.pt(o["p4"]))
    jets.sort(key=lambda o: -kin.pt(o["p4"]))
    met = math.hypot(met_x, met_y)
    masses = {}
    if len(photons) >= 2:
        masses["m_gg"] = kin.mass(kin.add(photons[0]["p4"], photons[1]["p4"]))
    os_pairs = [(a, b) for ia, a in enumerate(leptons) for b in leptons[ia + 1:]
                if a["type"] == b["type"] and a["q"] == -b["q"]]
    if os_pairs:
        best = min(os_pairs, key=lambda ab: abs(kin.mass(kin.add(ab[0]["p4"], ab[1]["p4"])) - 91.19))
        masses["m_ll"] = kin.mass(kin.add(best[0]["p4"], best[1]["p4"]))
    if len(leptons) >= 4:
        masses["m_4l"] = kin.mass(kin.add(*[l["p4"] for l in leptons[:4]]))
    if len(leptons) >= 1 and met > 15.0:
        masses["mt_w"] = kin.transverse_mass(leptons[0]["p4"], met_x, met_y)
    if len(jets) >= 3:
        best = None
        for a in range(len(jets)):
            for b in range(a + 1, len(jets)):
                for c in range(b + 1, len(jets)):
                    m = kin.mass(kin.add(jets[a]["p4"], jets[b]["p4"], jets[c]["p4"]))
                    if best is None or abs(m - 172.5) < abs(best - 172.5):
                        best = m
        masses["m_jjj"] = best
    return {"leptons": leptons, "photons": photons, "jets": jets, "met": met,
            "met_phi": math.atan2(met_y, met_x), "masses": masses}


def _scaled(v, f):
    return (v[0] * f, v[1] * f, v[2] * f, v[3] * f)


def towers(deposits, n_phi=72, eta_max=2.6, d_eta=0.087):
    """Sum deposits into calorimeter towers (eta x phi grid) for the lego plot."""
    n_eta = int(round(2 * eta_max / d_eta))
    grid = {}
    for d in deposits:
        if abs(d["eta"]) >= eta_max:
            continue
        ie = int((d["eta"] + eta_max) / d_eta)
        ip = int(((d["phi"] + math.pi) / (2 * math.pi)) * n_phi) % n_phi
        k = (ie, ip)
        a = grid.setdefault(k, [0.0, 0.0])
        a[0 if d["kind"] == "ecal" else 1] += d["e"]
    return grid, n_eta, n_phi
