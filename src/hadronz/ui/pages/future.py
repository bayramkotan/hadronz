"""Module 12 — the next colliders: HL-LHC and FCC, compared with the same calculators."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QFont, QPen
from PySide6.QtWidgets import QHBoxLayout, QLabel, QSlider

from ...core import accel, frontier as F
from ...core.i18n import up
from ..widgets import Canvas, Readout, fmt_sci
from .base import Page
from .plotting import Axes, legend

COL = {"lhc": "accent", "hllhc": "warn", "fccee": "accent2", "fcchh": "scalar"}


class FutureCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page

    def paint(self, p, w, h):
        self.grid_bg(p, w, h)
        getattr(self, "paint_" + self.page.mode)(p, w, h)

    def paint_rings(self, p, w, h):
        th = self.th
        pg = self.page
        cx, cy = w * 0.5, h * 0.5 - 10
        s = min(w / 44.0, (h - 70) / 34.0)   # pixels per km
        # Lake Geneva, very schematically
        p.setPen(Qt.NoPen)
        p.setBrush(th.c("accent2", 0.12))
        p.drawEllipse(QRectF(cx - 2 * s, cy - 21 * s, 26 * s, 9 * s))
        self.text(p, cx + 11 * s, cy - 16.5 * s, pg.T("lake_geneva"), 8.5, "accent2", QFont.Normal, "mono",
                  Qt.AlignHCenter | Qt.AlignVCenter)
        grow = min(1.0, pg.t / 3.0 + 0.2)
        for key, circ, dx, dy in (("fcchh", 90.7, 0.0, 0.0), ("lhc", 26.7, -7.0, 6.0)):
            r = circ / (2 * math.pi) * s * (grow if key == "fcchh" else 1.0)
            p.setBrush(Qt.NoBrush)
            p.setPen(QPen(th.c(COL[key]), 3 if key == "lhc" else 2.4))
            p.drawEllipse(QPointF(cx + dx * s, cy + dy * s), r, r)
            lab = "LHC · 26.7 km" if key == "lhc" else "FCC · 90.7 km"
            ly = cy + dy * s + (r + 6 if key == "fcchh" else -r - 22)
            self.text(p, cx + dx * s, ly, lab, 11, COL[key], QFont.DemiBold, "head", Qt.AlignHCenter)
        self.text(p, 20, h - 30, pg.T("rings_note"), 9.5, "muted", QFont.Normal, "ui", w=w - 40)
        self.add_hit(QRectF(0, 0, w, h), ("concept", "fcc"))

    def paint_compare(self, p, w, h):
        th = self.th
        pg = self.page
        rows = [("sqrt_s_tev", pg.T("cmp_energy"), "TeV", True), ("lumi", pg.T("cmp_lumi"), "cm⁻²s⁻¹", True),
                ("higgs_per_year", pg.T("cmp_higgs"), "", True), ("pileup", pg.T("cmp_pileup"), "", False),
                ("field_t", pg.T("cmp_field"), "T", False)]
        cols = F.COLLIDERS
        top, left = 40, 210
        rowh = (h - top - 30) / len(rows)
        bw_total = w - left - 40
        for i, (k, label, unit, log) in enumerate(rows):
            y = top + i * rowh
            self.text(p, left - 14, y + rowh / 2 - 8, label, 10, "text", QFont.DemiBold, "ui", Qt.AlignRight | Qt.AlignVCenter)
            vals = [c[k] for c in cols]
            vmax = max(vals) or 1
            vmin = min(v for v in vals if v > 0) if log else 0
            for j, c in enumerate(cols):
                v = c[k]
                if log and v > 0:
                    f = (math.log10(v) - math.log10(vmin) + 0.3) / (math.log10(vmax) - math.log10(vmin) + 0.3)
                else:
                    f = v / vmax
                bh = (rowh - 18) / len(cols)
                yy = y + 4 + j * bh
                p.setPen(Qt.NoPen)
                p.setBrush(th.c(COL[c["key"]], 0.85))
                p.drawRoundedRect(QRectF(left, yy, max(2.0, bw_total * 0.8 * f * min(1.0, pg.t + 0.3)), bh - 2), 3, 3)
                txt = fmt_sci(v, 2) if v >= 1e5 else (f"{v:g}" if v else "—")
                self.text(p, left + bw_total * 0.8 * f + 6, yy + (bh - 2) / 2, f"{txt} {unit}", 8.5, "muted",
                          QFont.Normal, "mono", Qt.AlignLeft | Qt.AlignVCenter)
        legend(self, p, w - 190, h - 100, [(COL[c["key"]], pg.T("col_" + c["key"])) for c in cols])

    def paint_fccee(self, p, w, h):
        pg = self.page
        ax = Axes(self, p, QRectF(90, 40, w - 130, h - 110), 20.0, 200.0, 0.0, 12.0)
        ax.frame([(v, f"{v}") for v in (20, 45.6, 80, 120, 182.5)], [(v, f"{v:.0f}") for v in (2, 4, 6, 8, 10, 12)],
                 pg.T("beam_energy_gev"), pg.T("loss_per_turn_gev"))
        es = [20 + 180 * i / 200 for i in range(201)]
        ax.curve([(e, F.fcc_ee_loss_gev(e)) for e in es], "accent2", 2.6)
        for name, sqrt_s in F.FCC_EE_STAGES:
            e = sqrt_s / 2
            ax.vline(e, "accent", f"{name} · {sqrt_s:g} GeV")
        e = pg.beam_e
        ax.vline(e, "scalar")
        self.text(p, 100, h - 50, f"E = {e:.1f} GeV → U₀ = {F.fcc_ee_loss_gev(e):.3g} GeV / {pg.T('turn')}  ·  "
                  f"LEP 104.5 GeV: {accel.synchrotron_loss_ev(104.5, 3026.0, accel.M_E, accel.R_E) / 1e9:.2f} GeV",
                  10, "text", QFont.Medium, "mono")
        self.add_hit(ax.r, ("concept", "fcc_ee"))

    def paint_magnets(self, p, w, h):
        pg = self.page
        ax = Axes(self, p, QRectF(90, 40, w - 130, h - 110), 0.0, 120.0, 0.0, 24.0)
        ax.frame([(v, f"{v}") for v in (0, 14, 28, 50, 85, 100)], [(v, f"{v}") for v in (4, 8, 12, 16, 20)],
                 "√s (TeV)", pg.T("dipole_field_t"))
        es = [120 * i / 200 for i in range(201)]
        ax.curve([(e, F.field_for(e, accel.LHC["rho"])) for e in es], "accent", 2.4)
        ax.curve([(e, F.field_for(e, F.FCC_RHO_M)) for e in es], "scalar", 2.4)
        th = self.th
        for b, lab, col in ((8.3, "NbTi 8.3 T (LHC)", "accent"), (14.0, "Nb₃Sn ~14 T (FCC-hh)", "scalar"),
                            (20.0, "HTS ~20 T", "good")):
            y = ax.Y(b)
            p.setPen(QPen(th.c(col, 0.7), 1, Qt.DashLine))
            p.drawLine(QPointF(ax.r.left(), y), QPointF(ax.r.right(), y))
            self.text(p, ax.r.right() - 4, y - 16, lab, 8.5, col, QFont.DemiBold, "mono", Qt.AlignRight)
        legend(self, p, ax.r.left() + 10, ax.r.top() + 10, [("accent", "LHC ρ = 2.8 km"), ("scalar", "FCC ρ = 10.8 km")])
        self.add_hit(ax.r, ("concept", "nb3sn"))


class FuturePage(Page):
    key = "future"

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        self.mode = "rings"
        self.beam_e = 120.0
        self.btn = {}
        for m in ("rings", "compare", "fccee", "magnets"):
            b = self.tool_button(self.T("fut_" + m))
            b.clicked.connect(lambda _=False, mm=m: self.set_mode(mm))
            self.btn[m] = b
        self.canvas = FutureCanvas(self)
        self.canvas.clicked.connect(lambda pl: self.ctx.show_concept(pl[1]))
        self.body.addWidget(self.canvas, 1)
        row = QHBoxLayout()
        lab = QLabel(up(self.T("beam_energy_gev")))
        lab.setObjectName("StepCount")
        row.addWidget(lab)
        self.sl = QSlider(Qt.Horizontal)
        self.sl.setRange(20, 190)
        self.sl.setValue(120)
        self.sl.valueChanged.connect(self._slide)
        row.addWidget(self.sl, 1)
        self.r1 = Readout("HL-LHC", "3000", "fb⁻¹")
        self.r2 = Readout("FCC-hh", "≈ 85", "TeV")
        self.r3 = Readout(self.T("fcc_decision"), "2028")
        for r in (self.r1, self.r2, self.r3):
            r.setMinimumWidth(130)
            row.addWidget(r)
        self.body.addLayout(row)
        self.set_mode("rings")

    def _slide(self, v):
        self.beam_e = float(v)
        self.canvas.update()

    def set_mode(self, m):
        self.mode = m
        for k, b in self.btn.items():
            b.setChecked(k == m)
        self.t = 0.0
        self.canvas.update()

    def apply_state(self, state, index):
        self.set_mode(state.get("mode", "rings"))

    def tick(self, dt):
        super().tick(dt)
        if self.t < 4:
            self.canvas.update()
