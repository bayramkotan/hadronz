"""Module 05 — collisions and the detector: event display in x–y, r–z and η–φ, with reconstruction."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QPainterPath, QPainterPathStroker, QPen, QRadialGradient
from PySide6.QtWidgets import (QComboBox, QHBoxLayout, QLabel, QPushButton, QSpinBox, QVBoxLayout,
                               QWidget)

from ...core import detector as D, events as E, kin, particles as P
from ..widgets import Canvas, fmt_sci
from ...core.i18n import up
from .base import Page
from .detector_views import JetDialog, ThreeDCanvas, paint_forward, paint_vertex_inset

TRACK_COL = {"e": "t_e", "mu": "t_mu", "gamma": "t_gamma", "had": "t_had", "pu": "t_pu"}
LAYER_COL = {"beampipe": "beampipe", "pixel": "pixel", "strip": "strip", "trt": "trt", "ecal": "ecal",
             "hcal": "hcal", "solenoid": "solenoid", "muon": "muon", "tpc": "strip", "trd": "trt", "tof": "pixel"}
LAYER_CONCEPT = {"beampipe": "vacuum", "pixel": "pixel", "strip": "tracker", "trt": "trt", "ecal": "ecal",
                 "hcal": "hcal", "solenoid": "solenoid", "muon": "muon_chamber", "tpc": "tpc", "trd": "trt",
                 "tof": "tof"}


def kind_of(key, tag):
    if tag == "pu":
        return "pu"
    if key in ("e-", "e+"):
        return "e"
    if key in ("mu-", "mu+"):
        return "mu"
    if key == "gamma":
        return "gamma"
    return "had"


class XYCanvas(Canvas):
    """Transverse (x–y) event display."""

    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page
        self.selected = None

    def mapper(self, w, h):
        geo = D.GEOMETRIES[self.page.geo]
        rmax = geo["layers"][-1]["r1"] * 1.04
        R = min(w, h) / 2 - 18
        cx, cy = w / 2, h / 2
        fish = self.ctx.settings.get("fisheye", True)

        def f(r):
            if fish:
                return R * math.log1p(r / 0.15) / math.log1p(rmax / 0.15)
            return R * r / rmax

        def M(x, y):
            r = math.hypot(x, y)
            if r < 1e-12:
                return QPointF(cx, cy)
            k = f(r) / r
            return QPointF(cx + x * k, cy - y * k)
        return M, f, cx, cy, R

    def paint(self, p, w, h):
        th = self.th
        pg = self.page
        geo = D.GEOMETRIES[pg.geo]
        if geo.get("forward"):
            paint_forward(self, p, w, h)
            return
        self.paint_xy(p, w, h)
        paint_vertex_inset(self, p, QRectF(12, h - 172, 160, 160))

    def paint_xy(self, p, w, h):
        th = self.th
        pg = self.page
        geo = D.GEOMETRIES[pg.geo]
        M, f, cx, cy, R = self.mapper(w, h)
        st = pg.stage
        prog = pg.progress
        # detector layers
        for L in geo["layers"]:
            key = L["key"]
            col = th.c(LAYER_COL[key])
            r0, r1 = f(L["r0"]), f(L["r1"])
            if key in ("ecal", "hcal"):
                p.setPen(Qt.NoPen)
                p.setBrush(th.c(LAYER_COL[key], 0.18))
                path = QPainterPath()
                path.addEllipse(QPointF(cx, cy), r1, r1)
                inner = QPainterPath()
                inner.addEllipse(QPointF(cx, cy), r0, r0)
                ring = path.subtracted(inner)
                p.drawPath(ring)
                p.setPen(QPen(th.c(LAYER_COL[key], 0.35), 1))
                for i in range(72 if key == "ecal" else 36):
                    a = 2 * math.pi * i / (72 if key == "ecal" else 36)
                    p.drawLine(QPointF(cx + r0 * math.cos(a), cy + r0 * math.sin(a)),
                               QPointF(cx + r1 * math.cos(a), cy + r1 * math.sin(a)))
                self.add_hit(ring, ("layer", key))
            elif key == "muon":
                for st_r in L["hits"]:
                    rr = f(st_r)
                    p.setPen(QPen(th.c("muon", 0.75), max(3.0, (f(L["r1"]) - f(L["r0"])) / 16)))
                    for k in range(12):
                        a0 = k * 30 + 3
                        p.drawArc(QRectF(cx - rr, cy - rr, 2 * rr, 2 * rr), int(a0 * 16), int(24 * 16))
                path = QPainterPath()
                path.addEllipse(QPointF(cx, cy), f(L["r1"]) + 4, f(L["r1"]) + 4)
                inner = QPainterPath()
                inner.addEllipse(QPointF(cx, cy), f(L["r0"]) - 4, f(L["r0"]) - 4)
                self.add_hit(path.subtracted(inner), ("layer", key))
            elif key == "solenoid":
                p.setPen(Qt.NoPen)
                p.setBrush(th.c("solenoid", 0.35))
                path = QPainterPath()
                path.addEllipse(QPointF(cx, cy), r1, r1)
                inner = QPainterPath()
                inner.addEllipse(QPointF(cx, cy), r0, r0)
                ring = path.subtracted(inner)
                p.drawPath(ring)
                self.add_hit(ring, ("layer", key))
            else:
                p.setBrush(Qt.NoBrush)
                for hr in L.get("hits", [L["r0"]]):
                    p.setPen(QPen(th.c(LAYER_COL[key], 0.55), 1))
                    p.drawEllipse(QPointF(cx, cy), f(hr), f(hr))
                path = QPainterPath()
                path.addEllipse(QPointF(cx, cy), r1 + 3, r1 + 3)
                inner = QPainterPath()
                inner.addEllipse(QPointF(cx, cy), max(0.5, r0 - 3), max(0.5, r0 - 3))
                self.add_hit(path.subtracted(inner), ("layer", key))
        sim = pg.sim
        if sim is None:
            return
        # bunch crossing flash
        if st == 0:
            a = 0.5 + 0.5 * math.sin(pg.t * 5)
            for sgn in (-1, 1):
                x = cx + sgn * 60 * (1 - prog)
                g = QRadialGradient(QPointF(x, cy), 26)
                g.setColorAt(0, th.c("accent" if sgn < 0 else "accent2", 0.9))
                g.setColorAt(1, th.c("accent" if sgn < 0 else "accent2", 0.0))
                p.setPen(Qt.NoPen)
                p.setBrush(g)
                p.drawEllipse(QPointF(x, cy), 26, 26)
        if st >= 1:
            g = QRadialGradient(QPointF(cx, cy), 40)
            fl = max(0.0, 1.0 - pg.t * 0.5) if st == 1 else 0.15
            g.setColorAt(0, th.c("warn", 0.9 * fl))
            g.setColorAt(1, th.c("warn", 0.0))
            p.setPen(Qt.NoPen)
            p.setBrush(g)
            p.drawEllipse(QPointF(cx, cy), 40, 40)
        # tracks
        if st >= 2:
            frac = prog if st == 2 else 1.0
            for i, tr_ in enumerate(sim["tracks"]):
                pts = tr_["points"]
                if len(pts) < 2:
                    continue
                k = kind_of(tr_["key"], tr_["tag"])
                n = max(2, int(len(pts) * frac))
                path = QPainterPath(M(pts[0][0], pts[0][1]))
                for x, y, _z in pts[1:n]:
                    path.lineTo(M(x, y))
                sel = self.selected == tr_["index"]
                width = 1.0 if k == "pu" else (2.6 if tr_["prompt"] else 1.4)
                if sel:
                    width += 2
                p.setBrush(Qt.NoBrush)
                p.setPen(QPen(th.c(TRACK_COL[k], 1.0 if k != "pu" else 0.8), width))
                p.drawPath(path)
                if k != "pu":
                    for (x, y, _z) in tr_["hits"]:
                        if math.hypot(x, y) <= math.hypot(*pts[n - 1][:2]):
                            p.setPen(Qt.NoPen)
                            p.setBrush(th.c(TRACK_COL[k]))
                            p.drawEllipse(M(x, y), 1.8, 1.8)
                stroker = QPainterPathStroker()
                stroker.setWidth(9)
                self.add_hit(stroker.createStroke(path), ("track", tr_["index"]))
            # neutral particles (photons) as dashed lines to the ECAL
            ecal = D.layer(D.GEOMETRIES[pg.geo], "ecal")
            for i, part in enumerate(pg.ev.particles):
                if part["final"] and part["key"] == "gamma" and kin.pt(part["p4"]) > 2.0 and abs(kin.eta(part["p4"])) < 2.6:
                    ph = kin.phi(part["p4"])
                    rr = ecal["r0"] * frac
                    p.setPen(QPen(th.c("t_gamma", 0.9 if part["prompt"] else 0.4),
                                  2.4 if part["prompt"] else 1.0, Qt.DashLine))
                    p.drawLine(M(0, 0), M(rr * math.cos(ph), rr * math.sin(ph)))
        # calorimeter towers
        for kind, smin in (("ecal", 3), ("hcal", 4)):
            if st < smin:
                continue
            frac = prog if st == smin else 1.0
            L = D.layer(D.GEOMETRIES[pg.geo], kind)
            if L is None:
                continue
            r0 = f(L["r0"])
            depth = R * (0.10 if kind == "ecal" else 0.12)
            for d in sim["deposits"]:
                if d["kind"] != kind or d["e"] < 0.4:
                    continue
                ln = depth * min(1.6, math.log1p(d["e"]) / math.log1p(120.0)) * frac
                a = d["phi"]
                tag = pg.ev.particles[d["index"]]["tag"]
                col = th.c("ecal" if kind == "ecal" else "hcal", 0.95 if tag != "pu" else 0.4)
                col = col.lighter(150)
                p.setPen(QPen(col, 4.5 if d["e"] > 10 else 3.0, Qt.SolidLine, Qt.FlatCap))
                p.drawLine(QPointF(cx + r0 * math.cos(a), cy - r0 * math.sin(a)),
                           QPointF(cx + (r0 + ln) * math.cos(a), cy - (r0 + ln) * math.sin(a)))
        # muon chamber hits
        if st >= 5:
            for (x, y, _z) in sim["muon_hits"]:
                q = M(x, y)
                p.setPen(QPen(th.c("t_mu"), 1.5))
                p.setBrush(th.c("t_mu", 0.6))
                p.drawRect(QRectF(q.x() - 4, q.y() - 4, 8, 8))
        # MET
        if st >= 6:
            mx, my = sim["met"]
            met = math.hypot(mx, my)
            if met > 8:
                ln = min(R * 0.95, f(0.6) + met * 2.2)
                a = math.atan2(my, mx)
                end = QPointF(cx + ln * math.cos(a), cy - ln * math.sin(a))
                p.setPen(QPen(th.c("t_nu"), 3, Qt.DashLine))
                p.drawLine(QPointF(cx, cy), end)
                for s in (-1, 1):
                    b = a + math.pi + s * 0.35
                    p.drawLine(end, QPointF(end.x() + 14 * math.cos(b), end.y() - 14 * math.sin(b)))
                self.text(p, end.x() + 8, end.y() - 18, f"MET {met:.0f} GeV", 9.5, "t_nu", QFont.DemiBold, "mono")
                self.add_hit(QRectF(end.x() - 20, end.y() - 20, 40, 40), ("concept", "met"))
        # trigger stamp and reco labels
        if st >= 7:
            acc = pg.trigger_ok()
            r = QRectF(14, 14, 230, 32)
            p.setPen(QPen(th.c("good" if acc else "bad"), 1.5))
            p.setBrush(th.c("good" if acc else "bad", 0.12))
            p.drawRoundedRect(r, 6, 6)
            self.text(p, r.center().x(), r.center().y(), pg.T("trigger_accept" if acc else "trigger_reject"), 10,
                      "good" if acc else "bad", QFont.DemiBold, "mono", Qt.AlignHCenter | Qt.AlignVCenter)
            self.add_hit(r, ("concept", "trigger"))
        if st >= 8:
            reco = sim["reco"]
            for obj in reco["leptons"] + reco["photons"] + reco["jets"]:
                v = obj["p4"]
                a = kin.phi(v)
                rr = R * 0.86
                q = QPointF(cx + rr * math.cos(a), cy - rr * math.sin(a))
                if obj["type"] == "jet":
                    lab = ("b-jet" if obj["btag"] else "jet") + f" {kin.pt(v):.0f}"
                    col = "t_had"
                    cone = QPainterPath(QPointF(cx, cy))
                    rr2 = R * 0.80
                    for s in (-0.4, 0.4):
                        cone.lineTo(cx + rr2 * math.cos(a + s), cy - rr2 * math.sin(a + s))
                    cone.closeSubpath()
                    p.setPen(Qt.NoPen)
                    p.setBrush(th.c("t_had", 0.08))
                    p.drawPath(cone)
                else:
                    sym = {"e": "e", "mu": "μ", "gamma": "γ"}[obj["type"]]
                    sign = "" if obj["type"] == "gamma" else ("⁺" if obj["q"] > 0 else "⁻")
                    lab = f"{sym}{sign} {kin.pt(v):.0f}"
                    col = TRACK_COL[obj["type"]]
                r_ = self.text(p, q.x(), q.y(), lab + " GeV", 9.5, col, QFont.DemiBold, "mono",
                               Qt.AlignHCenter | Qt.AlignVCenter)
                if obj["type"] == "jet":
                    self.add_hit(r_.adjusted(-6, -4, 6, 4), ("jet", reco["jets"].index(obj)),
                                 pg.T("jet_members"))

    def on_hover(self, payload):
        pass


class RZCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page
        self.setMinimumHeight(160)

    def paint(self, p, w, h):
        th = self.th
        pg = self.page
        geo = D.GEOMETRIES[pg.geo]
        if geo.get("forward"):
            p.setPen(QPen(th.c("line"), 1))
            p.setBrush(th.c("panel"))
            p.drawRoundedRect(QRectF(0, 0, w, h), 8, 8)
            self.text(p, w / 2, h / 2, pg.T("forward_note"), 9, "muted", QFont.Normal, "ui",
                      Qt.AlignHCenter | Qt.AlignVCenter, w=w - 20)
            return
        rmax = geo["layers"][-1]["r1"] * 1.05
        zmax = {"atlas": 23.0, "cms": 11.0, "alice": 6.5}.get(pg.geo, 11.0)
        cx, cy = w / 2, h / 2
        sx = (w / 2 - 8) / zmax
        sy = (h / 2 - 8) / rmax
        p.setPen(QPen(th.c("line"), 1))
        p.setBrush(th.c("panel"))
        p.drawRoundedRect(QRectF(0, 0, w, h), 8, 8)
        zl = {"beampipe": 7.0, "pixel": 0.6, "strip": 2.7, "trt": 2.7, "ecal": 3.2, "hcal": 4.4,
              "solenoid": 6.3, "muon": 10.0 if pg.geo == "atlas" else 6.6, "tpc": 2.5, "trd": 3.5, "tof": 3.7}
        if pg.geo == "alice":
            zl.update({"ecal": 3.0, "solenoid": 6.0, "pixel": 0.75})
        for L in geo["layers"]:
            key = L["key"]
            zz = zl[key]
            for sgn in (-1, 1):
                r0, r1 = L["r0"], L["r1"]
                rect = QRectF(cx - zz * sx, cy - sgn * r1 * sy if sgn > 0 else cy + r0 * sy, 2 * zz * sx,
                              (r1 - r0) * sy)
                if sgn < 0:
                    rect = QRectF(cx - zz * sx, cy + r0 * sy, 2 * zz * sx, max(1.0, (r1 - r0) * sy))
                else:
                    rect = QRectF(cx - zz * sx, cy - r1 * sy, 2 * zz * sx, max(1.0, (r1 - r0) * sy))
                p.setPen(Qt.NoPen)
                p.setBrush(th.c(LAYER_COL[key], 0.28))
                p.drawRect(rect)
        for ec in geo.get("endcaps", []):
            for sz in (-1, 1):
                for sr in (-1, 1):
                    z0, z1 = sorted((sz * ec["z0"], sz * ec["z1"]))
                    r0, r1 = sorted((sr * ec["r0"], sr * ec["r1"]))
                    rect = QRectF(cx + z0 * sx, cy - r1 * sy, (z1 - z0) * sx, (r1 - r0) * sy)
                    p.setPen(Qt.NoPen)
                    p.setBrush(th.c(LAYER_COL[ec["key"]], 0.42))
                    p.drawRect(rect)
        p.setPen(QPen(th.c("muted", 0.5), 1, Qt.DashLine))
        p.drawLine(QPointF(4, cy), QPointF(w - 4, cy))
        sim = pg.sim
        if sim and pg.stage >= 2:
            for tr_ in sim["tracks"]:
                pts = tr_["points"]
                if len(pts) < 2:
                    continue
                k = kind_of(tr_["key"], tr_["tag"])
                path = QPainterPath()
                for i, (x, y, z) in enumerate(pts):
                    ph = math.atan2(y, x)
                    r = math.hypot(x, y) * (1 if math.sin(ph) >= 0 else -1)
                    q = QPointF(cx + z * sx, cy - r * sy)
                    path.moveTo(q) if i == 0 else path.lineTo(q)
                p.setPen(QPen(th.c(TRACK_COL[k], 0.9 if k != "pu" else 0.6), 1.6 if tr_["prompt"] else 0.9))
                p.setBrush(Qt.NoBrush)
                p.drawPath(path)
        self.text(p, 10, 6, up(self.page.T("view_rz")), 7.5, "muted", QFont.DemiBold, "mono")
        self.add_hit(QRectF(0, 0, w, h), ("concept", "eta"))


class LegoCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page
        self.setMinimumHeight(140)

    def paint(self, p, w, h):
        th = self.th
        pg = self.page
        p.setPen(QPen(th.c("line"), 1))
        p.setBrush(th.c("panel"))
        p.drawRoundedRect(QRectF(0, 0, w, h), 8, 8)
        self.text(p, 10, 6, up(self.page.T("view_lego")), 7.5, "muted", QFont.DemiBold, "mono")
        sim = pg.sim
        if not sim or pg.stage < 3:
            return
        if sim.get("forward"):
            grid, n_eta, n_phi = D.towers(sim["deposits"], eta_max=5.0, eta_min=2.0)
        else:
            grid, n_eta, n_phi = D.towers(sim["deposits"])
        L, T, W, H = 26, 22, w - 36, h - 34
        cw, ch = W / n_eta, H / n_phi
        emax = max((a + b for a, b in grid.values()), default=1.0)
        for (ie, ip), (e1, e2) in grid.items():
            e = e1 + e2
            if e < 0.3:
                continue
            k = min(1.0, math.log1p(e) / math.log1p(emax))
            col = QColor(th.c("hcal")) if e2 > e1 else QColor(th.c("ecal"))
            col = col.lighter(100 + int(100 * k))
            col.setAlphaF(0.35 + 0.65 * k)
            p.setPen(Qt.NoPen)
            p.setBrush(col)
            p.drawRect(QRectF(L + ie * cw, T + (n_phi - 1 - ip) * ch, max(cw, 2.5), max(ch, 2.5)))
        p.setPen(QPen(th.c("line"), 1))
        p.setBrush(Qt.NoBrush)
        p.drawRect(QRectF(L, T, W, H))
        self.text(p, L + W / 2, h - 12, "η", 8, "muted", QFont.Normal, "mono", Qt.AlignHCenter)
        self.text(p, 8, T + H / 2, "φ", 8, "muted", QFont.Normal, "mono", Qt.AlignVCenter)
        self.add_hit(QRectF(0, 0, w, h), ("concept", "eta"))


class DetectorPage(Page):
    key = "detector"

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        s = ctx.settings
        self.geo = s.get("detector", "cms")
        self.process = "h_gg"
        self.seed = 7
        self.pileup = int(s.get("pileup", 12))
        self.stage = 8
        self.progress = 1.0
        self.ev = None
        self.sim = None
        # toolbar
        self.cb_proc = QComboBox()
        for k in E.ORDER:
            self.cb_proc.addItem(self.T("p_" + k), k)
        self.cb_proc.currentIndexChanged.connect(self._proc)
        self.cb_geo = QComboBox()
        self.cb_geo.addItem(self.T("geo_cms"), "cms")
        self.cb_geo.addItem(self.T("geo_atlas"), "atlas")
        self.cb_geo.addItem(self.T("geo_alice"), "alice")
        self.cb_geo.addItem(self.T("geo_lhcb"), "lhcb")
        self.cb_geo.setCurrentIndex(max(0, ["cms", "atlas", "alice", "lhcb"].index(self.geo)
                                        if self.geo in ("cms", "atlas", "alice", "lhcb") else 0))
        self.cb_geo.currentIndexChanged.connect(self._geo)
        self.sp_pu = QSpinBox()
        self.sp_pu.setRange(0, 80)
        self.sp_pu.setValue(self.pileup)
        self.sp_pu.setPrefix(self.T("pileup_n") + " ")
        self.sp_pu.valueChanged.connect(self._pu)
        self.btn_new = QPushButton(self.T("new_event") + "  (N)")
        self.btn_new.setObjectName("Primary")
        self.btn_new.clicked.connect(self.new_event)
        self.cb_proc.setMinimumWidth(int(170 * self.th.scale))
        self.cb_geo.setMinimumWidth(int(180 * self.th.scale))
        self.btn_3d = QPushButton(self.T("view_3d"))
        self.btn_3d.setCheckable(True)
        self.btn_3d.toggled.connect(self._toggle_3d)
        for wdg in (self.cb_proc, self.cb_geo, self.sp_pu, self.btn_3d, self.btn_new):
            self.toolbar.addWidget(wdg)
        row = QHBoxLayout()
        row.setSpacing(14)
        self.xy = XYCanvas(self)
        self.xy.clicked.connect(self._click)
        row.addWidget(self.xy, 3)
        self.d3 = ThreeDCanvas(self)
        self.d3.hide()
        row.addWidget(self.d3, 3)
        side = QVBoxLayout()
        side.setSpacing(10)
        self.rz = RZCanvas(self)
        self.rz.clicked.connect(lambda pl: self.ctx.show_concept(pl[1]))
        side.addWidget(self.rz, 1)
        self.lego = LegoCanvas(self)
        self.lego.clicked.connect(lambda pl: self.ctx.show_concept(pl[1]))
        side.addWidget(self.lego, 1)
        self.info = QLabel("")
        self.info.setWordWrap(True)
        self.info.setTextFormat(Qt.RichText)
        self.info.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        side.addWidget(self.info, 1)
        wrap = QWidget()
        wrap.setLayout(side)
        wrap.setFixedWidth(int(380 * self.th.scale))
        row.addWidget(wrap)
        self.body.addLayout(row, 1)
        self.sel_label = QLabel("")
        self.sel_label.setObjectName("Muted")
        self.sel_label.setStyleSheet("font-family: 'JetBrains Mono';")
        self.body.addWidget(self.sel_label)
        self.generate()

    # ---- event handling
    def generate(self):
        self.ev = E.generate(self.process, self.seed, self.pileup)
        self.sim = D.simulate(self.ev, self.geo, float(self.ctx.settings.get("b_scale", 1.0)))
        if D.GEOMETRIES[self.geo].get("forward"):
            # only a few per cent of collisions throw their products into LHCb's cone: look for one
            for _ in range(60):
                if any(t["prompt"] for t in self.sim["tracks"]) or self.sim["reco"]["masses"]:
                    break
                self.seed += 1
                self.ev = E.generate(self.process, self.seed, self.pileup)
                self.sim = D.simulate(self.ev, self.geo)
        self.xy.selected = None
        self.sel_label.setText("")
        self.refresh_info()
        self.update_all()

    def new_event(self):
        self.seed += 1
        self.stage = 8
        self.progress = 1.0
        self.generate()

    def _toggle_3d(self, on):
        self.xy.setVisible(not on)
        self.d3.setVisible(on)

    def _proc(self, _i):
        self.process = self.cb_proc.currentData()
        self.generate()

    def _geo(self, _i):
        self.geo = self.cb_geo.currentData()
        self.generate()

    def _pu(self, v):
        self.pileup = v
        self.generate()

    def _click(self, payload):
        kind, val = payload
        if kind == "layer":
            self.ctx.show_concept(LAYER_CONCEPT[val])
        elif kind == "concept":
            self.ctx.show_concept(val)
        elif kind == "jet":
            JetDialog(self, self.sim["reco"]["jets"][val]).exec()
        elif kind == "track":
            self.xy.selected = val
            part = self.ev.particles[val]
            tr_ = next((t for t in self.sim["tracks"] if t["index"] == val), None)
            try:
                name = P.get(part["key"])["name"][self.lang]
            except KeyError:
                name = part["key"]
            origin = {"pu": "pile-up", "ue": "underlying event", "jet": "jet"}.get(part["tag"], "")
            if part["prompt"]:
                parent = self.ev.particles[part["parent"]]["key"] if part["parent"] >= 0 else ""
                origin = f"← {parent}"
            R = tr_["radius"] if tr_ else 0
            self.sel_label.setText(self.T("track_info", name=name, q=f"{part['q']:+d}", pt=kin.pt(part["p4"]),
                                          eta=kin.eta(part["p4"]),
                                          r=f"{R:.2f} m" if R < 1e5 else "∞") + f"   {origin}")
            self.xy.update()

    def apply_state(self, state, index):
        self.stage = int(state.get("stage", 8))
        self.progress = 0.0
        geos = ["cms", "atlas", "alice", "lhcb"]
        want = state.get("geo")
        if want and want != self.geo:
            if getattr(self, "_geo_before", None) is None:
                self._geo_before = self.geo
            self.cb_geo.setCurrentIndex(geos.index(want))
        elif not want and getattr(self, "_geo_before", None):
            back, self._geo_before = self._geo_before, None
            self.cb_geo.setCurrentIndex(geos.index(back))
        if index == 0:
            self.generate()

    def tick(self, dt):
        super().tick(dt)
        if self.progress < 1.0:
            self.progress = min(1.0, self.progress + dt * 0.5)
            self.update_all()
        elif self.stage <= 1 or self.stage == 6:
            self.xy.update()

    def trigger_ok(self):
        r = self.sim["reco"]
        if any(kin.pt(l["p4"]) > 20 for l in r["leptons"]) or len(r["photons"]) >= 2:
            return True
        if any(l["type"] == "mu" and kin.pt(l["p4"]) > 3 for l in r["leptons"]) and len(r["leptons"]) >= 2:
            return True
        if r["jets"] and kin.pt(r["jets"][0]["p4"]) > 50:
            return True
        return r["met"] > 60

    def refresh_info(self):
        th = self.th
        lang = self.lang
        r = self.sim["reco"]
        xs = E.PROCESSES[self.process]["xs"]
        n = 8.0e10 / xs
        mut = th.p["muted"]
        a = th.p["accent"]
        lines = [f"<div style='color:{mut}; font-family: JetBrains Mono; font-size: 8pt; letter-spacing:1px'>"
                 f"{up(self.T('xs'))}</div>",
                 f"<div style='font-family: JetBrains Mono'>{fmt_sci(xs)} pb · "
                 f"{self.T('rare_one_in', n=fmt_sci(max(1.0, n), 2))}</div><br>",
                 f"<div style='color:{mut}; font-family: JetBrains Mono; font-size: 8pt; letter-spacing:1px'>"
                 f"{up(self.T('reco_objects'))}</div>"]
        rows = []
        for o in r["leptons"]:
            sym = "μ" if o["type"] == "mu" else "e"
            col = th.p[TRACK_COL[o["type"]]]
            rows.append((col, f"{sym}{'⁺' if o['q'] > 0 else '⁻'}", o["p4"]))
        for o in r["photons"]:
            rows.append((th.p["t_gamma"], "γ", o["p4"]))
        for o in r["jets"][:5]:
            rows.append((th.p["t_had"], "b-jet" if o["btag"] else "jet", o["p4"]))
        tbl = "<table cellspacing=0 cellpadding=2 style='font-family: JetBrains Mono; font-size: 9pt'>"
        for col, name, v in rows:
            tbl += (f"<tr><td style='color:{col}; padding-right:10px'><b>{name}</b></td>"
                    f"<td align=right>pT {kin.pt(v):6.1f}</td><td align=right>&nbsp;η {kin.eta(v):+5.2f}</td>"
                    f"<td align=right>&nbsp;φ {kin.phi(v):+5.2f}</td></tr>")
        tbl += f"<tr><td style='color:{th.p['t_nu']}'><b>MET</b></td><td align=right>{r['met']:6.1f}</td></tr></table>"
        lines.append(tbl)
        if r["masses"]:
            lines.append(f"<br><div style='color:{mut}; font-family: JetBrains Mono; font-size: 8pt; "
                         f"letter-spacing:1px'>{up(self.T('masses'))}</div>")
            names = {"m_gg": "m(γγ)", "m_ll": "m(ℓℓ)", "m_4l": "m(4ℓ)", "mt_w": "m_T(ℓ,ν)", "m_jjj": "m(jjj)"}
            for k, v in r["masses"].items():
                lines.append(f"<div style='font-family: JetBrains Mono; font-size: 11pt'>{names[k]} = "
                             f"<b style='color:{a}'>{v:.1f} GeV</b></div>")
        self.info.setText("".join(lines))

    def export_event(self):
        d = self.ev.to_dict()
        d["detector"] = self.geo
        d["reconstructed"] = {"met": self.sim["reco"]["met"], "masses": self.sim["reco"]["masses"]}
        return d

    def export_widget(self):
        return self.xy
