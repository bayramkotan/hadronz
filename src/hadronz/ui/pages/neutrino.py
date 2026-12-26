"""Module 11 — neutrino oscillations: three flavours, PMNS mixing, baselines of real experiments, mass ordering."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QFont, QPen
from PySide6.QtWidgets import QComboBox, QHBoxLayout, QLabel, QSlider

from ...core import frontier as F
from ...core.i18n import up
from ..widgets import Canvas, Readout
from .base import Page
from .plotting import Axes, legend, log_ticks

FLAV_COL = {"e": "accent", "mu": "lepton", "tau": "scalar"}
FLAV_SYM = {"e": "νₑ", "mu": "ν_μ", "tau": "ν_τ"}


class NuCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page

    def paint(self, p, w, h):
        self.grid_bg(p, w, h)
        getattr(self, "paint_" + self.page.mode)(p, w, h)

    def paint_osc(self, p, w, h):
        pg = self.page
        src = pg.source
        E = pg.energy
        lmax = 15000.0
        ax = Axes(self, p, QRectF(80, 40, w - 120, h - 110), 1.0, lmax, 0.0, 1.0, xlog=True)
        ax.frame([(1, "1 km"), (10, "10"), (100, "100"), (1000, "1000"), (10000, "10 000 km")],
                 [(v, f"{v:.2f}") for v in (0.25, 0.5, 0.75, 1.0)], "L", f"P({FLAV_SYM[src]} → ν_x) · E = {E:g} GeV")
        # one point per pixel, each averaged over the baselines that pixel covers: oscillations faster
        # than the screen can show blur into their mean, as a detector with finite resolution sees them
        n = max(200, int(ax.r.width()))
        hi = math.log10(lmax)
        for b in ("e", "mu", "tau"):
            pts = []
            for i in range(n + 1):
                L = 10 ** (hi * i / n)
                L1, L2 = 10 ** (hi * (i - 0.5) / n), 10 ** (hi * (i + 0.5) / n)
                pts.append((L, F.oscillation_avg(src, b, L1, L2, E, pg.anti)))
            ax.curve(pts, FLAV_COL[b], 2.2)
        th = self.th
        for ex in F.EXPERIMENTS:
            x = ax.X(ex["L"])
            p.setPen(QPen(th.c("muted", 0.7), 1, Qt.DotLine))
            p.drawLine(QPointF(x, ax.r.top()), QPointF(x, ax.r.bottom()))
            r = self.text(p, x + 3, ax.r.top() + 4 + 16 * (F.EXPERIMENTS.index(ex) % 3), pg.T("exp_" + ex["key"]), 8.5,
                          "text", QFont.DemiBold, "mono")
            self.add_hit(r, ("exp", ex["key"]), f"L = {ex['L']:g} km · E ≈ {ex['E']:g} GeV")
        legend(self, p, w - 160, h - 150, [(FLAV_COL[b], FLAV_SYM[b]) for b in ("e", "mu", "tau")])
        self.add_hit(ax.r, ("concept", "neutrino_oscillation"))

    def paint_order(self, p, w, h):
        th = self.th
        pg = self.page
        U = F.pmns()
        for k, (title, inverted) in enumerate(((pg.T("normal_order"), False), (pg.T("inverted_order"), True))):
            x0 = w * (0.1 + 0.45 * k)
            bw = w * 0.3
            levels = [0.0, 0.25, 1.0] if not inverted else [0.75, 0.78, 0.0]
            self.text(p, x0 + bw / 2, 30, title, 12, "text", QFont.DemiBold, "head", Qt.AlignHCenter)
            for i in range(3):
                y = h - 80 - levels[i] * (h - 160)
                xx = x0
                for b in ("e", "mu", "tau"):
                    frac = abs(U[F.FLAV[b]][i]) ** 2
                    p.setPen(Qt.NoPen)
                    p.setBrush(th.c(FLAV_COL[b], 0.9))
                    p.drawRect(QRectF(xx, y - 10, bw * frac, 20))
                    xx += bw * frac
                self.text(p, x0 - 10, y, f"ν{i + 1}", 11, "text", QFont.DemiBold, "mono", Qt.AlignRight | Qt.AlignVCenter)
        legend(self, p, 30, h - 60, [(FLAV_COL[b], FLAV_SYM[b]) for b in ("e", "mu", "tau")])
        self.text(p, w / 2, h - 40, f"Δm²₂₁ = {F.NU['dm21']:.2e} eV²  ·  |Δm²₃₁| = {F.NU['dm31']:.3e} eV²", 10, "muted",
                  QFont.Normal, "mono", Qt.AlignHCenter)
        self.add_hit(QRectF(0, 0, w, h), ("concept", "mass_ordering"))

    def paint_solar(self, p, w, h):
        th = self.th
        pg = self.page
        bars = [("Homestake (Cl)", 0.34, "bad"), ("Super-K (νe)", 0.46, "warn"), ("SNO CC (νe)", 0.34, "warn"),
                ("SNO NC (νe+νμ+ντ)", 1.0, "good")]
        L, T, B = 220, 70, h - 70
        bw = (w - L - 80)
        for i, (name, frac, col) in enumerate(bars):
            y = T + i * (B - T) / 4 + 10
            self.text(p, L - 12, y + 14, name, 10, "text", QFont.Medium, "ui", Qt.AlignRight | Qt.AlignVCenter)
            p.setPen(Qt.NoPen)
            p.setBrush(th.c("line"))
            p.drawRoundedRect(QRectF(L, y, bw, 28), 6, 6)
            p.setBrush(th.c(col))
            p.drawRoundedRect(QRectF(L, y, bw * frac * min(1.0, pg.t / 2.0 + 0.2), 28), 6, 6)
            self.text(p, L + bw * frac + 8, y + 14, f"{frac * 100:.0f}%", 10, "muted", QFont.Normal, "mono",
                      Qt.AlignLeft | Qt.AlignVCenter)
        self.text(p, L, 30, pg.T("solar_caption"), 11, "text", QFont.DemiBold, "ui", w=w - L - 30)
        self.add_hit(QRectF(0, 0, w, h), ("concept", "neutrino_oscillation"))


class NeutrinoPage(Page):
    key = "neutrino"

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        self.mode = "osc"
        self.source = "mu"
        self.energy = 1.0
        self.anti = False
        self.btn = {}
        for m in ("solar", "osc", "order"):
            b = self.tool_button(self.T("nu_" + m))
            b.clicked.connect(lambda _=False, mm=m: self.set_mode(mm))
            self.btn[m] = b
        self.cb = QComboBox()
        for k, lab in (("mu", "ν_μ"), ("e", "νₑ")):
            self.cb.addItem(lab, k)
        self.cb.currentIndexChanged.connect(lambda _i: self._src())
        self.toolbar.addWidget(self.cb)
        self.btn_anti = self.tool_button(self.T("antineutrino"))
        self.btn_anti.toggled.connect(self._anti)
        self.canvas = NuCanvas(self)
        self.canvas.clicked.connect(self._click)
        self.body.addWidget(self.canvas, 1)
        row = QHBoxLayout()
        self.sl_lab = QLabel("")
        self.sl_lab.setObjectName("StepCount")
        row.addWidget(self.sl_lab)
        self.sl = QSlider(Qt.Horizontal)
        self.sl.setRange(0, 100)
        self.sl.setValue(int(100 * (math.log10(self.energy) + 3) / 4))
        self.sl.valueChanged.connect(self._slide)
        row.addWidget(self.sl, 1)
        self.r1 = Readout("θ₁₂ / θ₂₃ / θ₁₃", f"{F.NU['th12']:.1f}° / {F.NU['th23']:.1f}° / {F.NU['th13']:.2f}°")
        self.r2 = Readout(self.T("first_max"), "—", "km")
        for r in (self.r1, self.r2):
            r.setMinimumWidth(170)
            row.addWidget(r)
        self.body.addLayout(row)
        self.set_mode("osc")
        self._slide(self.sl.value())

    def _src(self):
        self.source = self.cb.currentData()
        self.canvas.update()

    def _anti(self, on):
        self.anti = on
        self.canvas.update()

    def _slide(self, v):
        self.energy = round(10 ** (-3 + 4 * v / 100), 4 if v < 25 else 2)
        self.sl_lab.setText(up(self.T("nu_energy")) + f"  {self.energy:g} GeV")
        # first atmospheric oscillation maximum: 1.267 Δm²31 L / E = π/2
        self.r2.set(f"{math.pi / 2 / (1.267 * F.NU['dm31']) * self.energy:,.0f}".replace(",", " "))
        self.canvas.update()

    def _click(self, pl):
        if pl[0] == "exp":
            ex = next(e for e in F.EXPERIMENTS if e["key"] == pl[1])
            self.source = ex["flavour"][0]
            self.cb.setCurrentIndex(0 if self.source == "mu" else 1)
            self.btn_anti.setChecked(ex["anti"])
            self.sl.setValue(int(100 * (math.log10(ex["E"]) + 3) / 4))
            self.ctx.show_concept("neutrino_oscillation")
        else:
            self.ctx.show_concept(pl[1])

    def set_mode(self, m):
        self.mode = m
        for k, b in self.btn.items():
            b.setChecked(k == m)
        self.canvas.update()

    def apply_state(self, state, index):
        if "energy" in state:
            self.sl.setValue(int(100 * (math.log10(state["energy"]) + 3) / 4))
        src = state.get("source", "mu")
        self.cb.setCurrentIndex(0 if src == "mu" else 1)
        self.source = src
        self.btn_anti.setChecked(bool(state.get("anti", False)))
        self.set_mode(state.get("mode", "osc"))

    def tick(self, dt):
        super().tick(dt)
        if self.mode == "solar" and self.t < 3:
            self.canvas.update()
