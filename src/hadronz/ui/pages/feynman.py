"""Module 07 — Feynman diagrams drawn line by line, with particles flowing along them."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QFont, QPainterPath, QPen
from PySide6.QtWidgets import QHBoxLayout, QListWidget, QListWidgetItem, QVBoxLayout, QWidget, QLabel

from ...core import feynman as F
from ..widgets import Canvas
from .base import Page

LINE_COL = {"f": "lepton", "af": "lepton", "photon": "warn", "gluon": "good", "w": "gauge", "z": "gauge",
            "higgs": "scalar"}
LINE_CONCEPT = {"f": "feynman_diagram", "af": "antimatter", "photon": "photon", "gluon": "gluon",
                "w": "w_boson", "z": "z_boson", "higgs": "higgs_boson"}


class DiagramCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page

    def paint(self, p, w, h):
        th = self.th
        self.grid_bg(p, w, h)
        d = F.get(self.page.diagram)
        pad_x, pad_y = 110, 70
        W, Hh = w - 2 * pad_x, h - 2 * pad_y - 60
        P = {k: QPointF(pad_x + x * W, pad_y + y * Hh) for k, (x, y) in d["points"].items()}
        t = self.page.t
        draw = self.page.draw_frac
        lines = d["lines"]
        for i, (a, b, kind, label) in enumerate(lines):
            frac = max(0.0, min(1.0, draw * len(lines) - i))
            if frac <= 0:
                continue
            A, B = P[a], P[b]
            Bf = QPointF(A.x() + (B.x() - A.x()) * frac, A.y() + (B.y() - A.y()) * frac)
            path = self.line_path(A, Bf, kind)
            col = th.c(LINE_COL[kind])
            width = 2.6 if kind in ("w", "z") else 2.0
            style = Qt.DashLine if kind == "higgs" else Qt.SolidLine
            p.setBrush(Qt.NoBrush)
            p.setPen(QPen(col, width, style, Qt.RoundCap))
            p.drawPath(path)
            from PySide6.QtGui import QPainterPathStroker
            st = QPainterPathStroker()
            st.setWidth(14)
            self.add_hit(st.createStroke(path), ("concept", LINE_CONCEPT[kind]), label)
            if frac >= 1.0:
                mid = QPointF((A.x() + B.x()) / 2, (A.y() + B.y()) / 2)
                dx, dy = B.x() - A.x(), B.y() - A.y()
                L = math.hypot(dx, dy) or 1
                if kind in ("f", "af"):
                    ux, uy = dx / L, dy / L
                    if kind == "af":
                        ux, uy = -ux, -uy
                    tip = QPointF(mid.x() + ux * 8, mid.y() + uy * 8)
                    p.setPen(Qt.NoPen)
                    p.setBrush(col)
                    arr = QPainterPath(tip)
                    arr.lineTo(mid.x() - ux * 8 - uy * 7, mid.y() - uy * 8 + ux * 7)
                    arr.lineTo(mid.x() - ux * 8 + uy * 7, mid.y() - uy * 8 - ux * 7)
                    arr.closeSubpath()
                    p.drawPath(arr)
                nx, ny = -dy / L, dx / L
                if ny > 0 or (abs(ny) < 1e-6 and nx < 0):
                    nx, ny = -nx, -ny
                lp = QPointF(mid.x() + nx * 24, mid.y() + ny * 24)
                self.sym(p, lp.x(), lp.y(), label, 15, LINE_COL[kind])
                # flowing particle
                if self.page.flow:
                    s = (t * 0.45 + i * 0.13) % 1.0
                    q = path.pointAtPercent(s) if path.length() > 0 else A
                    p.setPen(Qt.NoPen)
                    p.setBrush(th.c("text", 0.9))
                    p.drawEllipse(q, 3.5, 3.5)
        # vertices
        if draw >= 1.0:
            for v in F.vertices(d):
                p.setPen(QPen(th.c("bg"), 2))
                p.setBrush(th.c("text"))
                p.drawEllipse(P[v], 6, 6)
                self.add_hit(QRectF(P[v].x() - 10, P[v].y() - 10, 20, 20), ("concept", "vertex"))
        # time arrow
        y = h - 40
        p.setPen(QPen(th.c("muted"), 1.4))
        p.drawLine(QPointF(pad_x, y), QPointF(w - pad_x, y))
        p.drawLine(QPointF(w - pad_x, y), QPointF(w - pad_x - 10, y - 5))
        p.drawLine(QPointF(w - pad_x, y), QPointF(w - pad_x - 10, y + 5))
        self.text(p, w - pad_x, y + 6, self.page.T("time_arrow"), 9, "muted", QFont.Normal, "mono", Qt.AlignRight)
        self.text(p, pad_x, 20, d["title"], 20, "text", QFont.DemiBold, "head")

    def line_path(self, A, B, kind):
        path = QPainterPath(A)
        dx, dy = B.x() - A.x(), B.y() - A.y()
        L = math.hypot(dx, dy)
        if L < 1:
            return path
        ux, uy = dx / L, dy / L
        nx, ny = -uy, ux
        if kind in ("f", "af", "higgs"):
            path.lineTo(B)
            return path
        if kind == "gluon":
            n = max(3, int(L / 16))
            steps = n * 24
            for i in range(1, steps + 1):
                s = i / steps
                ph = 2 * math.pi * n * s
                along = s * L + 7 * math.sin(ph) * 0.9
                off = 8 * (1 - math.cos(ph)) * 0.6
                path.lineTo(A.x() + ux * along + nx * off, A.y() + uy * along + ny * off)
            return path
        amp = 7 if kind == "photon" else 6
        wl = 16 if kind == "photon" else 22
        n = max(2, int(L / wl))
        steps = n * 16
        for i in range(1, steps + 1):
            s = i / steps
            off = amp * math.sin(2 * math.pi * n * s)
            path.lineTo(A.x() + ux * s * L + nx * off, A.y() + uy * s * L + ny * off)
        return path


class FeynmanPage(Page):
    key = "feynman"

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        self.diagram = "ee_mumu"
        self.draw_frac = 1.0
        self.flow = True
        row = QHBoxLayout()
        row.setSpacing(14)
        self.list = QListWidget()
        for d in F.DIAGRAMS:
            it = QListWidgetItem(d["title"])
            it.setData(Qt.UserRole, d["key"])
            self.list.addItem(it)
        self.list.currentItemChanged.connect(self._pick)
        self.list.setFixedWidth(int(270 * self.th.scale))
        left = QVBoxLayout()
        left.addWidget(self.list, 1)
        self.meta = QLabel("")
        self.meta.setObjectName("Muted")
        self.meta.setWordWrap(True)
        self.meta.setStyleSheet("font-family: 'JetBrains Mono';")
        left.addWidget(self.meta)
        lg = QLabel(self._legend())
        lg.setTextFormat(Qt.RichText)
        left.addWidget(lg)
        wrap = QWidget()
        wrap.setLayout(left)
        row.addWidget(wrap)
        self.canvas = DiagramCanvas(self)
        self.canvas.clicked.connect(lambda pl: self.ctx.show_concept(pl[1]))
        row.addWidget(self.canvas, 1)
        self.body.addLayout(row, 1)

    def _legend(self):
        th = self.th
        items = [("lepton", "━━ ➝", "line_fermion"), ("warn", "∿∿∿", "line_photon"), ("good", "ℓℓℓ", "line_gluon"),
                 ("gauge", "∿∿∿", "line_wz"), ("scalar", "- - -", "line_higgs")]
        return "<br>".join(f"<span style='color:{th.p[c]}; font-family: JetBrains Mono'>{s}</span>&nbsp; "
                           f"{self.T(k)}" for c, s, k in items)

    def _pick(self, cur, _prev):
        if cur is None:
            return
        self.diagram = cur.data(Qt.UserRole)
        self.draw_frac = 0.0
        d = F.get(self.diagram)
        self.meta.setText(f"{self.T('force')}: {d['force']}\n{self.T('vertices')}: {len(F.vertices(d))}\n"
                          f"{self.T('order')}: {d['order']}")
        self.canvas.update()

    def apply_state(self, state, index):
        key = state.get("diagram", "ee_mumu")
        for i in range(self.list.count()):
            if self.list.item(i).data(Qt.UserRole) == key:
                self.list.setCurrentRow(i)
        self.draw_frac = 0.0

    def tick(self, dt):
        super().tick(dt)
        if self.draw_frac < 1.0:
            self.draw_frac = min(1.0, self.draw_frac + dt * 0.7)
        self.canvas.update()
