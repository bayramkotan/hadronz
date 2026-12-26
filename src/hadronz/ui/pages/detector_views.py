"""Extra views of the event display: the LHCb-style forward view, the vertex magnifier, a rotatable
3D view and the list of a jet's particles."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QFont, QPainterPath, QPainterPathStroker, QPen
from PySide6.QtWidgets import QDialog, QLabel, QPushButton, QTableWidget, QTableWidgetItem, QVBoxLayout

from ...core import detector as D, kin, particles as P
from ...core.i18n import tr, up
from ..widgets import Canvas

TRACK_COL = {"e": "t_e", "mu": "t_mu", "gamma": "t_gamma", "had": "t_had", "pu": "t_pu"}
STATION_COL = {"velo": "pixel", "rich": "trt", "strip": "strip", "magnet": "solenoid", "ecal": "ecal",
               "hcal": "hcal", "muon": "muon"}
STATION_CONCEPT = {"velo": "pixel", "rich": "lhcb", "strip": "tracker", "magnet": "dipole", "ecal": "ecal",
                   "hcal": "hcal", "muon": "muon_chamber"}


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


def paint_forward(canvas, p, w, h):
    """z–x side view of the LHCb-like spectrometer; tracks bend in the dipole."""
    th = canvas.th
    pg = canvas.page
    geo = D.GEOMETRIES[pg.geo]
    L, R, T, B = 50, w - 30, 40, h - 50
    zmax, xmax = 20.5, 6.5
    cy = (T + B) / 2
    X = lambda z: L + (z + 0.5) / (zmax + 0.5) * (R - L)
    Y = lambda x: cy - x / xmax * (B - T) / 2
    for st in geo["stations"]:
        r = QRectF(X(st["z0"]), Y(st["x"]), X(st["z1"]) - X(st["z0"]), Y(-st["x"]) - Y(st["x"]))
        p.setPen(QPen(th.c(STATION_COL[st["key"]], 0.8), 1))
        p.setBrush(th.c(STATION_COL[st["key"]], 0.16 if st["key"] != "magnet" else 0.08))
        p.drawRect(r)
        canvas.add_hit(r, ("concept", STATION_CONCEPT[st["key"]]), st["key"])
        canvas.text(p, r.center().x(), r.top() - 14, st["key"].upper(), 7.5, STATION_COL[st["key"]], QFont.DemiBold,
                    "mono", Qt.AlignHCenter)
    p.setPen(QPen(th.c("muted", 0.5), 1, Qt.DashLine))
    p.drawLine(QPointF(L, cy), QPointF(R, cy))
    sim = pg.sim
    if sim and pg.stage >= 2:
        frac = pg.progress if pg.stage == 2 else 1.0
        for tr_ in sim["tracks"]:
            pts = tr_["points"]
            n = max(2, int(len(pts) * frac))
            k = kind_of(tr_["key"], tr_["tag"])
            path = QPainterPath(QPointF(X(pts[0][2]), Y(pts[0][0])))
            for x, _y, z in pts[1:n]:
                path.lineTo(X(z), Y(x))
            p.setBrush(Qt.NoBrush)
            p.setPen(QPen(th.c(TRACK_COL[k], 0.9 if k != "pu" else 0.6), 2.2 if tr_["prompt"] else 1.1))
            p.drawPath(path)
            st = QPainterPathStroker()
            st.setWidth(9)
            canvas.add_hit(st.createStroke(path), ("track", tr_["index"]))
        if pg.stage >= 3:
            for d in sim["deposits"]:
                if d["e"] < 0.5:
                    continue
                z0 = 12.5 if d["kind"] == "ecal" else 13.3
                ln = (0.8 if d["kind"] == "ecal" else 1.3) * min(1.0, math.log1p(d["e"]) / math.log1p(200))
                p.setPen(QPen(th.c(d["kind"]).lighter(150), 4))
                p.drawLine(QPointF(X(z0), Y(d["x"])), QPointF(X(z0 + ln), Y(d["x"])))
    canvas.text(p, L, h - 30, "z (m) →   x (m) ↑   " + pg.T("forward_note"), 8.5, "muted", QFont.Normal, "mono")


def paint_vertex_inset(canvas, p, rect):
    """Linear magnifier of the innermost 5 cm: primary vertex, pile-up vertices, b secondary vertices."""
    th = canvas.th
    pg = canvas.page
    if not pg.sim or pg.sim.get("forward") or pg.stage < 2:
        return
    p.setPen(QPen(th.c("line"), 1))
    p.setBrush(th.c("panel", 0.94))
    p.drawRoundedRect(rect, 8, 8)
    span = 0.012   # metres shown from the centre to the edge
    cx, cy = rect.center().x(), rect.center().y()
    s = (rect.width() / 2 - 8) / span
    M = lambda x, y: QPointF(cx + x * s, cy - y * s)
    p.save()
    p.setClipRect(rect.adjusted(2, 2, -2, -2))
    p.setPen(QPen(th.c("beampipe", 0.6), 1, Qt.DashLine))
    p.setBrush(Qt.NoBrush)
    for tr_ in pg.sim["tracks"]:
        pts = [pt for pt in tr_["points"] if math.hypot(pt[0], pt[1]) < span * 1.6]
        if len(pts) < 2 and tr_["points"]:
            pts = tr_["points"][:2]
        if len(pts) < 2:
            continue
        k = kind_of(tr_["key"], tr_["tag"])
        # extend the first segment so short pieces stay visible
        (x0, y0, _), (x1, y1, _) = pts[0], pts[-1]
        d = math.hypot(x1 - x0, y1 - y0) or 1.0
        ext = (x0 + (x1 - x0) / d * span * 2, y0 + (y1 - y0) / d * span * 2)
        p.setPen(QPen(th.c(TRACK_COL[k], 0.85 if k != "pu" else 0.45), 1.2))
        p.drawLine(M(x0, y0), M(*ext))
    secondary = set()
    for part in pg.ev.particles:
        x, y, _z = part["vtx"]
        if part["final"] and math.hypot(x, y) > 1e-5:
            secondary.add((round(x, 6), round(y, 6)))
    p.setPen(QPen(th.c("bg"), 1.5))
    p.setBrush(th.c("warn"))
    p.drawEllipse(M(0, 0), 4, 4)
    p.setBrush(th.c("scalar"))
    for x, y in secondary:
        p.drawEllipse(M(x, y), 4, 4)
    p.restore()
    canvas.text(p, rect.left() + 8, rect.top() + 6, up(pg.T("vertex_zoom")) + f" · ±{span * 1000:.0f} mm", 7.5,
                "muted", QFont.DemiBold, "mono")
    if secondary:
        canvas.text(p, rect.left() + 8, rect.bottom() - 18, pg.T("secondary_vtx"), 7.5, "scalar", QFont.Normal, "mono")
    canvas.add_hit(rect, ("concept", "btag"))


class ThreeDCanvas(Canvas):
    """Rotatable 3D view (drag to turn, wheel to zoom) drawn with a simple perspective projection."""

    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page
        self.yaw = 0.6
        self.pitch = 0.35
        self.zoom = 1.0
        self._drag = None

    def mousePressEvent(self, e):
        self._drag = (e.position().x(), e.position().y(), self.yaw, self.pitch)
        super().mousePressEvent(e)

    def mouseMoveEvent(self, e):
        if self._drag and e.buttons() & Qt.LeftButton:
            x0, y0, yaw, pitch = self._drag
            self.yaw = yaw + (e.position().x() - x0) * 0.01
            self.pitch = max(-1.5, min(1.5, pitch + (e.position().y() - y0) * 0.01))
            self.update()
            return
        super().mouseMoveEvent(e)

    def mouseReleaseEvent(self, e):
        self._drag = None

    def wheelEvent(self, e):
        self.zoom = max(0.4, min(4.0, self.zoom * (1.0015 ** e.angleDelta().y())))
        self.update()

    def project(self, w, h, scale):
        cy_, sy_ = math.cos(self.yaw), math.sin(self.yaw)
        cp, sp = math.cos(self.pitch), math.sin(self.pitch)

        def P(x, y, z):
            # z is the beam axis; rotate around the vertical, then tilt
            x1 = x * cy_ + z * sy_
            z1 = -x * sy_ + z * cy_
            y1 = y * cp - z1 * sp
            z2 = y * sp + z1 * cp
            f = 1.0 / (1.0 + z2 * 0.04 / scale)
            return QPointF(w / 2 + x1 * f * scale * self.zoom * 60, h / 2 - y1 * f * scale * self.zoom * 60)
        return P

    def paint(self, p, w, h):
        th = self.th
        pg = self.page
        geo = D.GEOMETRIES[pg.geo]
        fwd = geo.get("forward")
        scale = min(w, h) / (900 if fwd else 520)
        P = self.project(w, h, scale)
        if fwd:
            for st in geo["stations"]:
                x = st["x"]
                for z in (st["z0"], st["z1"]):
                    pts = [P(sx * x, sy * x, z) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]
                    path = QPainterPath(pts[0])
                    for q in pts[1:]:
                        path.lineTo(q)
                    p.setPen(QPen(th.c(STATION_COL[st["key"]], 0.6), 1))
                    p.setBrush(Qt.NoBrush)
                    p.drawPath(path)
        else:
            zl = {"beampipe": 3.0, "pixel": 0.6, "strip": 2.7, "trt": 2.7, "tpc": 2.5, "trd": 3.5, "tof": 3.7,
                  "ecal": 3.2, "hcal": 4.4, "solenoid": 6.3, "muon": 6.6}
            for L in geo["layers"]:
                r = L["r1"]
                zz = zl.get(L["key"], 3.0)
                col = th.c(L["key"] if L["key"] in th.p else "line", 0.45)
                p.setPen(QPen(col, 1))
                p.setBrush(Qt.NoBrush)
                for z in (-zz, zz):
                    path = QPainterPath()
                    for i in range(49):
                        a = 2 * math.pi * i / 48
                        q = P(r * math.cos(a), r * math.sin(a), z)
                        path.moveTo(q) if i == 0 else path.lineTo(q)
                    p.drawPath(path)
                for i in range(8):
                    a = 2 * math.pi * i / 8
                    p.drawLine(P(r * math.cos(a), r * math.sin(a), -zz), P(r * math.cos(a), r * math.sin(a), zz))
        p.setPen(QPen(th.c("muted", 0.6), 1, Qt.DashLine))
        p.drawLine(P(0, 0, -12 if not fwd else -1), P(0, 0, 12 if not fwd else 21))
        if pg.sim and pg.stage >= 2:
            for tr_ in pg.sim["tracks"]:
                pts = tr_["points"]
                if len(pts) < 2:
                    continue
                k = kind_of(tr_["key"], tr_["tag"])
                path = QPainterPath(P(*pts[0]))
                for pt in pts[1::2]:
                    path.lineTo(P(*pt))
                p.setPen(QPen(th.c(TRACK_COL[k], 0.9 if k != "pu" else 0.5), 1.8 if tr_["prompt"] else 0.9))
                p.drawPath(path)
            for part in pg.ev.particles:
                if part["final"] and part["key"] == "gamma" and part["prompt"]:
                    v = part["p4"]
                    pm = kin.pmag(v)
                    end = (v[1] / pm * 3, v[2] / pm * 3, v[3] / pm * 3)
                    p.setPen(QPen(th.c("t_gamma"), 2, Qt.DashLine))
                    p.drawLine(P(0, 0, 0), P(*end))
        self.text(p, 12, 10, up(pg.T("view_3d")) + " · " + pg.T("drag_hint"), 8, "muted", QFont.DemiBold, "mono")


class JetDialog(QDialog):
    def __init__(self, page, jet):
        super().__init__(page)
        lang = page.lang
        self.setWindowTitle(tr(lang, "jet_members"))
        self.setMinimumSize(560, 420)
        lay = QVBoxLayout(self)
        v = jet["p4"]
        head = QLabel(f"{'b-jet' if jet['btag'] else 'jet'} · pT {kin.pt(v):.1f} GeV · η {kin.eta(v):+.2f} · "
                      f"φ {kin.phi(v):+.2f} · m {kin.mass(v):.1f} GeV · {len(jet['members'])} "
                      f"{tr(lang, 'particles_n')}")
        head.setObjectName("StepTitle")
        head.setWordWrap(True)
        lay.addWidget(head)
        cols = [tr(lang, "particle"), "q", "pT (GeV)", "η", "φ", tr(lang, "displacement")]
        tbl = QTableWidget(len(jet["members"]), len(cols))
        tbl.setHorizontalHeaderLabels(cols)
        tbl.verticalHeader().setVisible(False)
        for r, i in enumerate(sorted(jet["members"], key=lambda i: -kin.pt(page.ev.particles[i]["p4"]))):
            part = page.ev.particles[i]
            pv = part["p4"]
            try:
                name = P.get(part["key"])["sym"]
            except KeyError:
                name = part["key"]
            disp = math.hypot(part["vtx"][0], part["vtx"][1]) * 1000
            vals = [name, f"{part['q']:+d}", f"{kin.pt(pv):.2f}", f"{kin.eta(pv):+.2f}", f"{kin.phi(pv):+.2f}",
                    f"{disp:.2f} mm"]
            for c, val in enumerate(vals):
                tbl.setItem(r, c, QTableWidgetItem(val))
        tbl.resizeColumnsToContents()
        lay.addWidget(tbl, 1)
        note = QLabel(tr(lang, "jet_note"))
        note.setObjectName("Muted")
        note.setWordWrap(True)
        lay.addWidget(note)
        b = QPushButton(tr(lang, "close"))
        b.setObjectName("Primary")
        b.clicked.connect(self.accept)
        lay.addWidget(b, 0, Qt.AlignRight)
