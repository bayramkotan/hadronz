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
        "endcaps": [
            {"key": "pixel", "z0": 0.29, "z1": 0.52, "r0": 0.045, "r1": 0.16},
            {"key": "strip", "z0": 1.24, "z1": 2.8, "r0": 0.22, "r1": 1.13},
            {"key": "ecal", "z0": 3.15, "z1": 3.5, "r0": 0.31, "r1": 1.71},
            {"key": "hcal", "z0": 3.9, "z1": 5.0, "r0": 0.4, "r1": 2.9},
            {"key": "muon", "z0": 6.6, "z1": 10.6, "r0": 0.9, "r1": 7.0},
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
        "endcaps": [
            {"key": "pixel", "z0": 0.5, "z1": 0.65, "r0": 0.09, "r1": 0.15},
            {"key": "strip", "z0": 0.85, "z1": 2.7, "r0": 0.27, "r1": 0.56},
            {"key": "ecal", "z0": 3.6, "z1": 4.25, "r0": 0.33, "r1": 2.1},
            {"key": "hcal", "z0": 4.3, "z1": 6.1, "r0": 0.47, "r1": 2.03},
            {"key": "muon", "z0": 7.0, "z1": 22.0, "r0": 1.0, "r1": 11.0},
        ],
    },
    # ALICE: large-volume TPC in a 0.5 T solenoid, built for the thousands of tracks of lead–lead
    "alice": {
        "b_in": 0.5, "b_out": 0.0, "solenoid_r": 6.0, "tracker_z": 2.5,
        "layers": [
            {"key": "beampipe", "r0": 0.018, "r1": 0.019},
            {"key": "pixel", "r0": 0.022, "r1": 0.405,
             "hits": [0.023, 0.031, 0.039, 0.194, 0.247, 0.353, 0.405]},
            {"key": "tpc", "r0": 0.85, "r1": 2.47, "hits": [0.85 + 0.0405 * i for i in range(41)]},
            {"key": "trd", "r0": 2.9, "r1": 3.68, "hits": [2.95 + 0.14 * i for i in range(6)]},
            {"key": "tof", "r0": 3.7, "r1": 3.99, "hits": [3.8]},
            {"key": "ecal", "r0": 4.3, "r1": 4.55},
            {"key": "solenoid", "r0": 5.9, "r1": 6.2},
        ],
        "endcaps": [
            {"key": "tpc", "z0": 2.47, "z1": 2.5, "r0": 0.85, "r1": 2.47},
        ],
    },
    # LHCb: a forward spectrometer (2 < eta < 5) with a 4 Tm dipole; drawn in the z–x plane
    "lhcb": {
        "forward": True, "b_in": 0.0, "b_out": 0.0, "solenoid_r": 0.0, "tracker_z": 20.0,
        "field_integral_tm": 4.0, "magnet_z": (3.0, 7.5), "kick_z": 5.25,
        "stations": [
            {"key": "velo", "z0": -0.2, "z1": 0.8, "x": 0.05},
            {"key": "rich", "z0": 1.0, "z1": 2.2, "x": 0.6},
            {"key": "strip", "z0": 2.3, "z1": 2.7, "x": 0.8},
            {"key": "magnet", "z0": 3.0, "z1": 7.5, "x": 2.0},
            {"key": "strip", "z0": 7.7, "z1": 9.4, "x": 2.6},
            {"key": "rich", "z0": 9.5, "z1": 11.8, "x": 3.0},
            {"key": "ecal", "z0": 12.5, "z1": 13.3, "x": 3.9},
            {"key": "hcal", "z0": 13.3, "z1": 14.6, "x": 4.3},
            {"key": "muon", "z0": 15.2, "z1": 19.9, "x": 6.0},
        ],
        "layers": [],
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
        if L["key"] in ("pixel", "strip", "trt", "tpc", "trd"):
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
    if geo.get("forward"):
        return simulate_forward(ev, geo_key, rng)
    b_in = geo["b_in"] * b_scale
    b_out = geo["b_out"] * b_scale
    ecal = layer(geo, "ecal")
    hcal = layer(geo, "hcal")
    muon = layer(geo, "muon")
    trk_r = [r for r in tracker_hit_radii(geo)]
    mu_r1 = muon["r1"] if muon else geo["layers"][-1]["r1"]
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
        stop = ecal["r0"] if (is_e or not is_mu) else mu_r1
        if q != 0 and abs(et) < 2.5:
            r_end = min(stop, geo["solenoid_r"]) if not is_mu else min(geo["solenoid_r"], mu_r1)
            pts, R = helix(v, q, p["vtx"], b_in, r_end, z_half if not is_mu else 6.5)
            hits = _crossings(pts, trk_r)
            rec.update({"points": pts, "hits": hits, "radius": R,
                        "pt_meas": _smear_pt(rng, ptv), "reach": math.hypot(*pts[-1][:2])})
            if is_mu and muon and pts and rec["reach"] >= geo["solenoid_r"] - 0.01:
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
            if hcal:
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
                if hcal:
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


def _station(geo, key, last=False):
    st = [s for s in geo["stations"] if s["key"] == key]
    return st[-1] if last else st[0]


def simulate_forward(ev, geo_key, rng):
    """LHCb-like forward spectrometer: straight tracks that get a sideways kick in the dipole
    (Δp_x = 0.3·∫B dl), photons and electrons stop in the ECAL, hadrons in the HCAL, muons reach
    the muon stations. Points are (x, y, z) with z along the beam."""
    geo = GEOMETRIES[geo_key]
    kick = 0.299792458 * geo["field_integral_tm"]
    zk = geo["kick_z"]
    z_ecal = _station(geo, "ecal")["z0"]
    z_hcal = _station(geo, "hcal")["z0"]
    z_mu = _station(geo, "muon")["z1"]
    z_t = _station(geo, "strip", last=True)
    tracks, deposits, muon_hits, objects = [], [], [], []
    met_x = met_y = 0.0
    for idx, p in enumerate(ev.particles):
        if not p["final"]:
            continue
        key, v, q = p["key"], p["p4"], p["q"]
        et = kin.eta(v)
        ph = kin.phi(v)
        ptv = kin.pt(v)
        if key.startswith("nu") or key.startswith("anti_nu"):
            met_x -= v[1]
            met_y -= v[2]
            continue
        if not (2.0 < et < 5.0) or v[3] <= 0:
            continue
        is_mu = key.startswith("mu")
        is_e = key in ("e-", "e+")
        z_end = z_mu if is_mu else (z_ecal if (is_e or key == "gamma") else z_hcal)
        x0, y0, z0 = p["vtx"]
        tx, ty = v[1] / v[3], v[2] / v[3]
        pts = []
        n = 120
        for i in range(n + 1):
            z = z_end * i / n
            if q != 0 and z > zk:
                txk = (v[1] + q * kick) / v[3]
                x = x0 + tx * zk + txk * (z - zk)
            else:
                x = x0 + tx * z
            pts.append((x, y0 + ty * z, z0 + z))
        rec = {"index": idx, "key": key, "q": q, "pt": ptv, "eta": et, "phi": ph, "tag": p["tag"],
               "prompt": p["prompt"], "points": pts, "hits": [], "radius": 1e12, "pt_meas": ptv,
               "reach": z_end}
        if q != 0:
            rec["hits"] = [pt for pt in pts if 0.0 < pt[2] < 0.8 or z_t["z0"] <= pt[2] <= z_t["z1"]][::6]
            if is_mu:
                mh = [pt for pt in pts if pt[2] >= 15.2][::8]
                rec["muon_hits"] = mh
                muon_hits.extend(mh)
            tracks.append(rec)
        if is_e or key == "gamma":
            deposits.append({"index": idx, "kind": "ecal", "e": _smear_energy(rng, v[0], "ecal"), "phi": ph,
                             "eta": et, "x": pts[-1][0], "y": pts[-1][1]})
        elif not is_mu:
            deposits.append({"index": idx, "kind": "hcal", "e": _smear_energy(rng, v[0], "hcal"), "phi": ph,
                             "eta": et, "x": pts[-1][0], "y": pts[-1][1]})
        objects.append(rec)
    reco = reconstruct(ev, objects, met_x, met_y, eta_range=(2.0, 5.0))
    return {"geo": geo_key, "forward": True, "b_in": 0.0, "b_out": 0.0, "tracks": tracks, "deposits": deposits,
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


def reconstruct(ev, objects, met_x, met_y, eta_range=(-2.5, 2.5)):
    """Particle identification plus cone jets (R = 0.4) and the invariant masses that matter."""
    leptons, photons, used = [], [], set()
    mu_pt = 1.0 if eta_range[0] >= 2.0 else 3.0     # the forward muon trigger goes much lower
    for o in objects:
        k = o["key"]
        i = o["index"]
        if not (eta_range[0] <= o["eta"] <= eta_range[1]):
            continue
        if k.startswith("mu") and o["pt"] > mu_pt and _isolated(ev, i, 0.3, 0.5):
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


def towers(deposits, n_phi=72, eta_max=2.6, d_eta=0.087, eta_min=None):
    """Sum deposits into calorimeter towers (eta x phi grid) for the lego plot."""
    lo = -eta_max if eta_min is None else eta_min
    n_eta = int(round((eta_max - lo) / d_eta))
    grid = {}
    for d in deposits:
        if not (lo <= d["eta"] < eta_max):
            continue
        ie = int((d["eta"] - lo) / d_eta)
        ip = int(((d["phi"] + math.pi) / (2 * math.pi)) * n_phi) % n_phi
        k = (ie, ip)
        a = grid.setdefault(k, [0.0, 0.0])
        a[0 if d["kind"] == "ecal" else 1] += d["e"]
    return grid, n_eta, n_phi
