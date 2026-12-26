"""Module 09 — QCD and the proton: partons, parton densities, the energy that really collides, αs."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QPainterPath, QPen, QRadialGradient
from PySide6.QtWidgets import QHBoxLayout, QLabel, QSlider

from ...core import frontier as F
from ...core.i18n import up
from ...core.rng import Rng
from ..widgets import Canvas, Readout
from .base import Page
from .plotting import Axes, legend, log_ticks

QCOL = [QColor("#FF4D5E"), QColor("#3DDC84"), QColor("#4C8DFF")]


class QCDCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page

    def paint(self, p, w, h):
        self.grid_bg(p, w, h)
        getattr(self, "paint_" + self.page.mode)(p, w, h)

    def paint_proton(self, p, w, h):
        th = self.th
        pg = self.page
        cx, cy = w / 2, h / 2
        R = min(w, h) * 0.38
        g = QRadialGradient(QPointF(cx, cy), R)
        g.setColorAt(0, th.c("hadron", 0.18))
        g.setColorAt(1, th.c("hadron", 0.02))
        p.setPen(QPen(th.c("hadron", 0.6), 1.5, Qt.DashLine))
        p.setBrush(g)
        p.drawEllipse(QPointF(cx, cy), R, R)
        self.add_hit(QRectF(cx - R, cy - R, 2 * R, 2 * R), ("concept", "pdf"))
        t = pg.t
        res = pg.q_res          # 0..1: how finely we look (higher Q -> more partons)
        rng = Rng(int(t * 3) + 1)
        n_g = int(6 + 60 * res)
        n_sea = int(1 + 14 * res)
        for i in range(n_g):
            a = rng.uniform(0, 2 * math.pi)
            r = R * math.sqrt(rng.next()) * 0.92
            q = QPointF(cx + r * math.cos(a + t * 0.2), cy + r * math.sin(a + t * 0.2))
            p.setPen(QPen(th.c("gauge", 0.55), 1.2))
            path = QPainterPath(q)
            for k in range(1, 9):
                path.lineTo(q.x() + k * 2.2, q.y() + 3.5 * math.sin(k * 1.6 + t * 4))
            p.drawPath(path)
        for i in range(n_sea):
            a = rng.uniform(0, 2 * math.pi)
            r = R * math.sqrt(rng.next()) * 0.85
            q = QPointF(cx + r * math.cos(a), cy + r * math.sin(a))
            p.setPen(Qt.NoPen)
            p.setBrush(th.c("quark", 0.75))
            p.drawEllipse(q, 4, 4)
            p.setBrush(th.c("lepton", 0.75))
            p.drawEllipse(QPointF(q.x() + 9, q.y()), 4, 4)
        for i, sym in enumerate(("u", "u", "d")):
            a = -math.pi / 2 + i * 2 * math.pi / 3 + 0.3 * math.sin(t * 0.8 + i)
            q = QPointF(cx + R * 0.45 * math.cos(a), cy + R * 0.45 * math.sin(a))
            col = QCOL[(i + int(t * 0.8)) % 3]
            gg = QRadialGradient(q, 26)
            gg.setColorAt(0, col.lighter(140))
            gg.setColorAt(1, col.darker(150))
            p.setBrush(gg)
            p.setPen(QPen(th.c("bg"), 2))
            p.drawEllipse(q, 22, 22)
            self.sym(p, q.x(), q.y(), sym, 14, QColor("#0B0B0B"))
        self.text(p, 20, h - 30, f"Q ≈ {pg.q_value():.0f} GeV · {pg.T('valence')}: u u d · "
                  f"{pg.T('gluons')} ≈ {n_g} · {pg.T('sea_pairs')} ≈ {n_sea}", 9.5, "muted", QFont.Normal, "mono")

    def paint_pdf(self, p, w, h):
        ax = Axes(self, p, QRectF(80, 40, w - 120, h - 100), 1e-4, 1.0, 0.0, 1.3, xlog=True)
        ax.frame(log_ticks(-4, 0), [(v, f"{v:.1f}") for v in (0.2, 0.4, 0.6, 0.8, 1.0, 1.2)],
                 "x", "x·f(x, Q² ≈ 10 GeV²)")
        xs = [10 ** (-4 + 4 * i / 200) for i in range(200)]
        for kind, col, scale in (("uv", "quark", 1.0), ("dv", "lepton", 1.0), ("g", "gauge", 0.1), ("sea", "hadron", 1.0)):
            ax.curve([(x, F.xf(kind, x) * scale) for x in xs], col, 2.4)
        legend(self, p, w - 230, 56, [("quark", "u_v (valence)"), ("lepton", "d_v (valence)"),
                                     ("gauge", "g × 0.1 (" + self.page.T("gluons") + ")"),
                                     ("hadron", self.page.T("sea_quarks"))])
        fr = F.momentum_fractions()
        self.text(p, 90, h - 40, self.page.T("momentum_share") + f": u_v {fr['uv'] * 100:.0f}% · d_v {fr['dv'] * 100:.0f}%"
                  f" · g {fr['g'] * 100:.0f}% · sea {fr['sea'] * 100:.0f}%", 9.5, "accent", QFont.DemiBold, "mono")
        self.add_hit(QRectF(80, 40, w - 120, h - 100), ("concept", "pdf"))

    def paint_shat(self, p, w, h):
        th = self.th
        pg = self.page
        sample = pg.shat
        lo, hi = 1.0, pg.sqrt_s
        ax = Axes(self, p, QRectF(80, 40, w - 120, h - 110), lo, hi, 0.0, 1.0, xlog=True)
        nb = 50
        edges = [lo * (hi / lo) ** (i / nb) for i in range(nb + 1)]
        counts = [0] * nb
        llo, lhi = math.log(lo), math.log(hi)
        for s in sample:
            if lo <= s < hi:
                counts[int((math.log(s) - llo) / (lhi - llo) * nb)] += 1
        mx = max(counts) or 1
        exps = [e for e in range(0, 6) if 10 ** e <= hi]
        ax.frame([(10.0 ** e, ("1 GeV" if e == 0 else "10 GeV" if e == 1 else "100 GeV" if e == 2 else
                               "1 TeV" if e == 3 else "10 TeV" if e == 4 else "100 TeV")) for e in exps], [],
                 "√ŝ", up(pg.T("parton_collisions")))
        for i, c in enumerate(counts):
            x0, x1 = ax.X(edges[i]), ax.X(edges[i + 1])
            y = ax.Y(c / mx)
            p.setPen(Qt.NoPen)
            p.setBrush(th.c("accent", 0.75))
            p.drawRect(QRectF(x0 + 0.5, y, max(1.0, x1 - x0 - 1), ax.r.bottom() - y))
        for m, lab in ((125.0, "H"), (345.0, "2 m_t"), (1000.0, "1 TeV")):
            if m < hi:
                ax.vline(m, "scalar" if lab == "H" else "accent2", lab)
        ax.vline(hi, "muted", "√s")
        fr = sum(1 for s in sample if s > 125) / len(sample)
        self.text(p, 90, h - 50, pg.T("frac_above", m="125 GeV") + f": {fr * 100:.1f}%   ·   " +
                  pg.T("median_shat") + f": {sorted(sample)[len(sample) // 2]:.0f} GeV   ·   √s = "
                  f"{pg.sqrt_s / 1000:.1f} TeV", 10, "text", QFont.Medium, "mono")
        self.add_hit(ax.r, ("concept", "parton_luminosity"))

    def paint_alphas(self, p, w, h):
        ax = Axes(self, p, QRectF(80, 40, w - 120, h - 100), 1.5, 10000.0, 0.0, 0.45, xlog=True)
        ax.frame([(2, "2"), (10, "10"), (91.19, "M_Z"), (1000, "1 TeV"), (10000, "10 TeV")],
                 [(v, f"{v:.2f}") for v in (0.1, 0.2, 0.3, 0.4)], "Q (GeV)", "αs(Q)")
        qs = [10 ** (math.log10(1.5) + (4 - math.log10(1.5)) * i / 200) for i in range(201)]
        ax.curve([(q, F.alpha_s(q)) for q in qs], "good", 2.6)
        ax.vline(91.19, "accent", "αs = 0.118")
        self.text(p, ax.X(1.7), ax.Y(0.42), self.page.T("confinement_zone"), 9, "bad", QFont.DemiBold, "ui")
        self.text(p, ax.X(800), ax.Y(0.14), self.page.T("asymptotic_freedom"), 9, "good", QFont.DemiBold, "ui")
        self.add_hit(ax.r, ("concept", "alpha_s_running"))

    def paint_lumi(self, p, w, h):
        pg = self.page
        ax = Axes(self, p, QRectF(90, 40, w - 130, h - 110), 50.0, 5000.0, 1e-1, 1e4, xlog=True, ylog=True)
        ax.frame([(50, "50"), (125, "125"), (500, "500"), (1000, "1000"), (5000, "5000")], log_ticks(-1, 4),
                 "M (GeV)", pg.T("lumi_ratio"))
        ms = [10 ** (math.log10(50) + 2 * i / 80) for i in range(81)]
        pts = []
        for m in ms:
            a = F.gg_luminosity((m / 13600.0) ** 2, 160) / 13600.0 ** 2
            b = F.gg_luminosity((m / pg.sqrt_s) ** 2, 160) / pg.sqrt_s ** 2
            pts.append((m, b / a if a > 0 else 1e4))
        ax.curve(pts, "accent", 2.6)
        ax.vline(125.0, "scalar", "H")
        r125 = next(v for m, v in pts if m >= 125)
        self.text(p, 100, h - 50, pg.T("ratio_text", e=f"{pg.sqrt_s / 1000:.0f}") + f": H ×{r125:.1f}  ·  "
                  f"1 TeV ×{next(v for m, v in pts if m >= 1000):.0f}", 10, "text", QFont.Medium, "mono")
        self.add_hit(ax.r, ("concept", "parton_luminosity"))


class QCDPage(Page):
    key = "qcd"

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        self.mode = "proton"
        self.q_res = 0.4
        self.sqrt_s = 13600.0
        self.btn = {}
        for m in ("proton", "pdf", "shat", "lumi", "alphas"):
            b = self.tool_button(self.T("qcd_" + m))
            b.clicked.connect(lambda _=False, mm=m: self.set_mode(mm))
            self.btn[m] = b
        self.canvas = QCDCanvas(self)
        self.canvas.clicked.connect(lambda pl: self.ctx.show_concept(pl[1]))
        self.body.addWidget(self.canvas, 1)
        row = QHBoxLayout()
        self.sl_lab = QLabel("")
        self.sl_lab.setObjectName("StepCount")
        row.addWidget(self.sl_lab)
        self.sl = QSlider(Qt.Horizontal)
        self.sl.setRange(0, 100)
        self.sl.valueChanged.connect(self._slide)
        row.addWidget(self.sl, 1)
        self.r1 = Readout(self.T("alpha_s_label"))
        self.r2 = Readout(self.T("gluon_share"))
        for r in (self.r1, self.r2):
            r.setMinimumWidth(150)
            row.addWidget(r)
        self.body.addLayout(row)
        self.shat = F.shat_sample(self.sqrt_s, 6000)
        self.set_mode("proton")

    def q_value(self):
        return 2.0 * (10000 / 2.0) ** self.q_res

    def set_mode(self, m):
        self.mode = m
        for k, b in self.btn.items():
            b.setChecked(k == m)
        self.sl.blockSignals(True)
        if m in ("shat", "lumi"):
            self.sl_lab.setText(up(self.T("sqrt_s_label")))
            self.sl.setValue(int(100 * (math.log10(self.sqrt_s) - 3) / 2))
        else:
            self.sl_lab.setText(up(self.T("resolution_q")))
            self.sl.setValue(int(self.q_res * 100))
        self.sl.blockSignals(False)
        self.refresh()

    def _slide(self, v):
        if self.mode in ("shat", "lumi"):
            self.sqrt_s = round(10 ** (3 + 2 * v / 100), -2)
            self.shat = F.shat_sample(self.sqrt_s, 6000)
        else:
            self.q_res = v / 100
        self.refresh()

    def refresh(self):
        q = self.q_value()
        self.r1.set(f"{F.alpha_s(max(q, 1.5)):.3f}", f"Q = {q:.0f} GeV")
        self.r2.set(f"{F.momentum_fractions()['g'] * 100:.0f} %")
        self.canvas.update()

    def apply_state(self, state, index):
        if "sqrt_s" in state:
            self.sqrt_s = float(state["sqrt_s"])
            self.shat = F.shat_sample(self.sqrt_s, 6000)
        self.set_mode(state.get("mode", "proton"))

    def tick(self, dt):
        super().tick(dt)
        if self.mode == "proton":
            self.canvas.update()
