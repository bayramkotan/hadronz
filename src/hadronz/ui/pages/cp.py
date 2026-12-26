"""Module 10 — matter and antimatter: CP violation, B-meson oscillations, sin 2β and the CKM triangle."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QFont, QPainterPath, QPen, QRadialGradient
from PySide6.QtWidgets import QHBoxLayout, QLabel, QSlider

from ...core import frontier as F
from ...core.i18n import up
from ...core.rng import Rng
from ..widgets import Canvas, Readout
from .base import Page
from .plotting import Axes, legend

# CKM unitarity triangle angles (degrees): beta from sin 2β, gamma measured, alpha from closure
BETA = math.degrees(math.asin(F.SIN2BETA)) / 2.0
GAMMA = 65.9
ALPHA = 180.0 - BETA - GAMMA


class CPCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page

    def paint(self, p, w, h):
        self.grid_bg(p, w, h)
        getattr(self, "paint_" + self.page.mode)(p, w, h)

    def paint_universe(self, p, w, h):
        th = self.th
        pg = self.page
        cx = w / 2
        t = pg.t
        # Big Bang: equal amounts; today: matter only (one extra quark per billion pairs)
        for side, (title, n_m, n_a) in enumerate(((pg.T("early_universe"), 30, 30), (pg.T("today"), 1, 0))):
            x0 = w * (0.08 + 0.5 * side)
            ww = w * 0.36
            r = QRectF(x0, 70, ww, h - 190)
            p.setPen(QPen(th.c("line"), 1))
            p.setBrush(th.c("panel", 0.6))
            p.drawRoundedRect(r, 12, 12)
            self.text(p, r.center().x(), 44, title, 12, "text", QFont.DemiBold, "head", Qt.AlignHCenter)
            rng = Rng(5 + side)
            for i in range(n_m + n_a):
                x = r.left() + 20 + (r.width() - 40) * rng.next()
                y = r.top() + 20 + (r.height() - 40) * rng.next()
                x += 6 * math.sin(t * 2 + i)
                anti = i >= n_m
                p.setPen(Qt.NoPen)
                p.setBrush(th.c("lepton" if not anti else "scalar", 0.85))
                rad = 7 if side == 0 else 26
                p.drawEllipse(QPointF(x if side == 0 else r.center().x(), y if side == 0 else r.center().y()), rad, rad)
            if side == 1:
                self.text(p, r.center().x(), r.center().y() + 46, pg.T("matter_left"), 10, "lepton", QFont.DemiBold,
                          "ui", Qt.AlignHCenter)
        self.text(p, cx, h - 100, pg.T("asym_ratio"), 13, "accent", QFont.DemiBold, "mono", Qt.AlignHCenter)
        legend(self, p, 30, h - 70, [("lepton", pg.T("matter")), ("scalar", pg.T("antimatter_word"))])
        self.add_hit(QRectF(0, 0, w, h), ("concept", "sakharov"))

    def paint_mixing(self, p, w, h):
        th = self.th
        pg = self.page
        m = pg.meson
        # flipping particle
        cx, cy = w * 0.18, h * 0.4
        tt = (pg.t * pg.time_speed) % 8.0
        un, mx = F.mixing(m, tt)
        prob_b = un / (un + mx) if un + mx > 0 else 0.5
        g = QRadialGradient(QPointF(cx, cy), 60)
        col = th.c("lepton") if prob_b > 0.5 else th.c("scalar")
        g.setColorAt(0, col.lighter(140))
        g.setColorAt(1, col.darker(170))
        p.setPen(Qt.NoPen)
        p.setBrush(g)
        p.drawEllipse(QPointF(cx, cy), 52, 52)
        self.text(p, cx, cy, "B" if prob_b > 0.5 else "B̄", 26, "bg", QFont.Bold, "head", Qt.AlignHCenter | Qt.AlignVCenter)
        self.text(p, cx, cy + 74, f"t = {tt:.2f} ps", 11, "text", QFont.Medium, "mono", Qt.AlignHCenter)
        self.text(p, cx, cy + 94, f"P(B) = {prob_b * 100:.0f}%", 11, "lepton", QFont.Medium, "mono", Qt.AlignHCenter)
        ax = Axes(self, p, QRectF(w * 0.38, 50, w * 0.58, h - 130), 0.0, 8.0, 0.0, 1.0)
        ax.frame([(v, f"{v:.0f}") for v in range(0, 9)], [(v, f"{v:.2f}") for v in (0.25, 0.5, 0.75, 1.0)],
                 "t (ps)", F.B_MESONS[m]["label"])
        ts = [8.0 * i / 600 for i in range(601)]
        ax.curve([(t, F.mixing(m, t)[0]) for t in ts], "lepton", 2.4)
        ax.curve([(t, F.mixing(m, t)[1]) for t in ts], "scalar", 2.4)
        ax.vline(tt, "accent")
        legend(self, p, ax.r.right() - 200, ax.r.top() + 10, [("lepton", pg.T("unmixed")), ("scalar", pg.T("mixed"))])
        dm = F.B_MESONS[m]["dm"]
        self.text(p, ax.r.left(), h - 50, f"Δm = {dm} ps⁻¹  ·  {pg.T('osc_period')} = {2 * math.pi / dm:.2f} ps  ·  "
                  f"τ = {F.B_MESONS[m]['tau_ps']} ps", 10, "text", QFont.Medium, "mono")
        self.add_hit(ax.r, ("concept", "b_mixing"))

    def paint_asym(self, p, w, h):
        pg = self.page
        ax = Axes(self, p, QRectF(90, 50, w - 130, h - 130), 0.0, 12.0, -1.0, 1.0)
        ax.frame([(v, f"{v:.0f}") for v in range(0, 13, 2)], [(v, f"{v:+.1f}") for v in (-1, -0.5, 0, 0.5, 1)],
                 "Δt (ps)", "A_CP(Δt)")
        ts = [12.0 * i / 400 for i in range(401)]
        ax.curve([(t, F.cp_asymmetry(t)) for t in ts], "accent", 2.6)
        ax.curve([(t, 0.0) for t in (0, 12)], "muted", 1, Qt.DashLine)
        # pseudo-data points with errors
        rng = Rng(77)
        th = self.th
        for i in range(24):
            t = 0.25 + i * 0.5
            a = F.cp_asymmetry(t) + rng.gauss(0, 0.07)
            p.setPen(QPen(th.c("text"), 1.2))
            p.drawLine(QPointF(ax.X(t), ax.Y(a - 0.08)), QPointF(ax.X(t), ax.Y(a + 0.08)))
            p.setPen(Qt.NoPen)
            p.setBrush(th.c("text"))
            p.drawEllipse(QPointF(ax.X(t), ax.Y(a)), 3, 3)
        self.text(p, 100, h - 50, f"sin 2β = {F.SIN2BETA}  ·  β ≈ {BETA:.1f}°  ·  B⁰ → J/ψ K⁰ₛ", 11, "text",
                  QFont.Medium, "mono")
        self.add_hit(ax.r, ("concept", "cp_violation"))

    def paint_ckm(self, p, w, h):
        th = self.th
        pg = self.page
        base = min(w * 0.6, (h - 120) * 1.6)
        x0, y0 = (w - base) / 2, h - 90
        A = QPointF(x0, y0)
        B = QPointF(x0 + base, y0)
        b = math.radians(BETA)
        g = math.radians(GAMMA)
        # apex: from A at angle gamma, from B at angle beta
        L = base * math.sin(b) / math.sin(math.pi - b - g)
        C = QPointF(A.x() + L * math.cos(g), A.y() - L * math.sin(g))
        path = QPainterPath(A)
        path.lineTo(B)
        path.lineTo(C)
        path.closeSubpath()
        p.setPen(QPen(th.c("accent"), 2.4))
        p.setBrush(th.c("accent", 0.08))
        p.drawPath(path)
        self.text(p, A.x() + 40, A.y() - 26, f"γ ≈ {GAMMA:.1f}°", 12, "accent2", QFont.DemiBold, "mono")
        self.text(p, B.x() - 40, B.y() - 26, f"β ≈ {BETA:.1f}°", 12, "accent2", QFont.DemiBold, "mono", Qt.AlignRight)
        self.text(p, C.x(), C.y() + 30, f"α ≈ {ALPHA:.1f}°", 12, "accent2", QFont.DemiBold, "mono", Qt.AlignHCenter)
        self.text(p, (A.x() + B.x()) / 2, A.y() + 12, "(0, 0) — (1, 0)", 9, "muted", QFont.Normal, "mono", Qt.AlignHCenter)
        self.text(p, C.x(), C.y() - 26, "(ρ̄, η̄)", 11, "text", QFont.DemiBold, "mono", Qt.AlignHCenter)
        self.text(p, 30, 30, pg.T("ckm_caption"), 11, "text", QFont.Medium, "ui", w=w - 60)
        self.add_hit(QRectF(0, 0, w, h), ("concept", "ckm"))


class CPPage(Page):
    key = "cp"

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        self.mode = "universe"
        self.meson = "B0"
        self.time_speed = 1.0
        self.btn = {}
        for m in ("universe", "mixing", "asym", "ckm"):
            b = self.tool_button(self.T("cp_" + m))
            b.clicked.connect(lambda _=False, mm=m: self.set_mode(mm))
            self.btn[m] = b
        self.btn_b0 = self.tool_button("B⁰")
        self.btn_bs = self.tool_button("B⁰ₛ")
        self.btn_b0.clicked.connect(lambda: self.set_meson("B0"))
        self.btn_bs.clicked.connect(lambda: self.set_meson("Bs"))
        self.canvas = CPCanvas(self)
        self.canvas.clicked.connect(lambda pl: self.ctx.show_concept(pl[1]))
        self.body.addWidget(self.canvas, 1)
        row = QHBoxLayout()
        lab = QLabel(up(self.T("time_speed")))
        lab.setObjectName("StepCount")
        row.addWidget(lab)
        self.sl = QSlider(Qt.Horizontal)
        self.sl.setRange(5, 200)
        self.sl.setValue(100)
        self.sl.valueChanged.connect(lambda v: setattr(self, "time_speed", v / 100))
        row.addWidget(self.sl, 1)
        self.r1 = Readout("sin 2β", f"{F.SIN2BETA}")
        self.r2 = Readout("Δm_d", "0.507", "ps⁻¹")
        self.r3 = Readout("Δm_s", "17.77", "ps⁻¹")
        for r in (self.r1, self.r2, self.r3):
            r.setMinimumWidth(130)
            row.addWidget(r)
        self.body.addLayout(row)
        self.set_meson("B0")
        self.set_mode("universe")

    def set_mode(self, m):
        self.mode = m
        for k, b in self.btn.items():
            b.setChecked(k == m)
        self.canvas.update()

    def set_meson(self, m):
        self.meson = m
        self.btn_b0.setChecked(m == "B0")
        self.btn_bs.setChecked(m == "Bs")
        self.canvas.update()

    def apply_state(self, state, index):
        self.set_meson(state.get("meson", "B0"))
        self.set_mode(state.get("mode", "universe"))

    def tick(self, dt):
        super().tick(dt)
        self.canvas.update()
