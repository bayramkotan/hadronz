"""Module 04 — the LHC ring: magnets, bunches, luminosity and synchrotron radiation."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QFont, QPainterPath, QPen, QRadialGradient
from PySide6.QtWidgets import (QFormLayout, QGridLayout, QHBoxLayout, QLabel, QPushButton, QSlider,
                               QVBoxLayout, QWidget)

from ...core import accel, events
from ..widgets import Canvas, Readout, fmt_sci
from ...core.i18n import up
from .base import Page

OCTANTS = {1: "ATLAS", 2: "ALICE · inj.", 3: "cleaning", 4: "RF", 5: "CMS", 6: "dump", 7: "cleaning",
           8: "LHCb · inj."}


class RingCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page

    def paint(self, p, w, h):
        self.grid_bg(p, w, h)
        v = self.page.view
        if v == "dipole":
            self.paint_dipole(p, w, h)
        elif v == "lumi":
            self.paint_lumi(p, w, h)
        elif v == "sync":
            self.paint_sync(p, w, h)
        else:
            self.paint_ring(p, w, h)

    # ---------------------------------------------------------------- ring
    def paint_ring(self, p, w, h):
        th = self.th
        cx, cy = w / 2, h / 2
        R = min(w, h) * 0.38
        # octagon-ish ring: 8 arcs with straight sections
        path = QPainterPath()
        n = 400
        for i in range(n + 1):
            a = 2 * math.pi * i / n
            # flatten near the 8 points (straight sections)
            k = math.cos(8 * a)
            r = R * (1 - 0.018 * max(0.0, k) ** 6)
            pt = QPointF(cx + r * math.cos(a), cy + r * math.sin(a))
            path.moveTo(pt) if i == 0 else path.lineTo(pt)
        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(th.c("line"), 16, Qt.SolidLine, Qt.RoundCap))
        p.drawPath(path)
        p.setPen(QPen(th.c("accent", 0.9), 2))
        p.drawEllipse(QPointF(cx, cy), R - 3, R - 3)
        p.setPen(QPen(th.c("accent2", 0.9), 2))
        p.drawEllipse(QPointF(cx, cy), R + 3, R + 3)
        self.add_hit(QRectF(cx - R - 12, cy - R - 12, 2 * R + 24, 2 * R + 24), ("concept", "lhc"))
        # octant points (Point 1 at the bottom, clockwise as seen from above)
        for k in range(1, 9):
            a = math.pi / 2 + (k - 1) * math.pi / 4
            pt = QPointF(cx + R * math.cos(a), cy + R * math.sin(a))
            off = 46 + 30 * abs(math.cos(a))
            out = QPointF(cx + (R + off) * math.cos(a), cy + (R + off) * math.sin(a))
            label = OCTANTS[k]
            key = {"ATLAS": "atlas", "ALICE · inj.": "alice", "CMS": "cms", "LHCb · inj.": "lhcb", "RF": "rf_cavity",
                   "dump": "beam_dump", "cleaning": "lhc"}[label]
            if label == "cleaning":
                label = self.page.T("cleaning")
            elif label == "dump":
                label = self.page.T("dump_label")
            elif label == "RF":
                label = self.page.T("rf_label")
            p.setPen(Qt.NoPen)
            p.setBrush(th.c("scalar" if key in ("atlas", "cms", "alice", "lhcb") else "muted"))
            p.drawEllipse(pt, 6, 6)
            self.text(p, out.x(), out.y() - 7, label, 10, "text", QFont.DemiBold, "head",
                      Qt.AlignHCenter | Qt.AlignVCenter)
            self.text(p, out.x(), out.y() + 9, f"P{k}", 8, "muted", QFont.Normal, "mono",
                      Qt.AlignHCenter | Qt.AlignVCenter)
            self.add_hit(QRectF(out.x() - 50, out.y() - 18, 100, 36), ("concept", key), label)
        # bunches
        show = self.page.state.get("show_bunches", True)
        nb = 48
        ph = self.page.phase
        for i in range(nb):
            if i % 12 == 11:
                continue          # gaps in the train (abort gap and injection gaps)
            a1 = ph + 2 * math.pi * i / nb
            a2 = -ph + 2 * math.pi * i / nb + 0.03
            for a, rr, col in ((a1, R - 3, "accent"), (a2, R + 3, "accent2")):
                pt = QPointF(cx + rr * math.cos(a), cy + rr * math.sin(a))
                p.setPen(Qt.NoPen)
                p.setBrush(th.c(col, 0.95 if show else 0.4))
                p.drawEllipse(pt, 3.2, 3.2)
        # legend in the centre
        self.text(p, cx, cy - 46, "26 659 m", 24, "text", QFont.DemiBold, "head", Qt.AlignHCenter)
        self.text(p, cx, cy - 8, "ρ = 2804 m · 1232 dipol · 392 kuadrupol" if self.ctx.lang == "tr"
                  else "ρ = 2804 m · 1232 dipoles · 392 quadrupoles", 9.5, "muted", QFont.Normal, "mono",
                  Qt.AlignHCenter)
        self.text(p, cx, cy + 16, "● " + self.page.T("beam1"), 9.5, "accent", QFont.Medium, "ui", Qt.AlignHCenter)
        self.text(p, cx, cy + 36, "● " + self.page.T("beam2"), 9.5, "accent2", QFont.Medium, "ui",
                  Qt.AlignHCenter)

    # ---------------------------------------------------------------- dipole cross-section
    def paint_dipole(self, p, w, h):
        th = self.th
        cx, cy = w / 2, h / 2 - 10
        R = min(w * 0.42, h * 0.42)
        # cryostat and iron yoke
        p.setPen(QPen(th.c("line"), 2))
        p.setBrush(th.c("panel2"))
        p.drawEllipse(QPointF(cx, cy), R, R)
        p.setBrush(th.c("solenoid", 0.55))
        p.drawEllipse(QPointF(cx, cy), R * 0.62, R * 0.62)
        self.add_hit(QRectF(cx - R, cy - R, 2 * R, 2 * R), ("concept", "dipole"), self.page.T("yoke"))
        self.text(p, cx, cy - R * 0.80, self.page.T("helium"), 9, "accent2", QFont.Medium, "mono",
                  Qt.AlignHCenter)
        self.text(p, cx, cy + R * 0.52, self.page.T("yoke"), 9, "muted", QFont.Medium, "mono", Qt.AlignHCenter)
        sep = R * 0.27
        B = accel.dipole_field(accel.momentum(self.page.energy - accel.M_P), accel.LHC["rho"])
        frac = B / 8.33
        for k, sgn in ((-1, 1), (1, -1)):
            ax = cx + k * sep
            # coil (cos-theta shells)
            p.setPen(Qt.NoPen)
            for side in (-1, 1):
                path = QPainterPath()
                r0, r1 = R * 0.09, R * 0.17
                a0, a1 = math.radians(-60), math.radians(60)
                base = 0 if side > 0 else math.pi
                for i in range(31):
                    a = base + a0 + (a1 - a0) * i / 30
                    pt = QPointF(ax + r1 * math.cos(a), cy + r1 * math.sin(a))
                    path.moveTo(pt) if i == 0 else path.lineTo(pt)
                for i in range(30, -1, -1):
                    a = base + a0 + (a1 - a0) * i / 30
                    path.lineTo(ax + r0 * math.cos(a), cy + r0 * math.sin(a))
                path.closeSubpath()
                p.setBrush(th.c("quark", 0.35 + 0.6 * frac))
                p.drawPath(path)
            # beam pipe
            p.setBrush(th.c("bg"))
            p.setPen(QPen(th.c("beampipe"), 1.5))
            p.drawEllipse(QPointF(ax, cy), R * 0.085, R * 0.085)
            # beam
            p.setPen(Qt.NoPen)
            p.setBrush(th.c("accent" if k < 0 else "accent2"))
            p.drawEllipse(QPointF(ax, cy), 5, 5)
            # field arrows (vertical, opposite in the two apertures)
            p.setPen(QPen(th.c("good", 0.3 + 0.7 * frac), 2))
            for dx in (-0.045, 0.0, 0.045):
                x = ax + dx * R
                y0, y1 = cy + sgn * R * 0.07, cy - sgn * R * 0.07
                p.drawLine(QPointF(x, y0 + sgn * 18), QPointF(x, y1 - sgn * 18))
                tip = QPointF(x, y1 - sgn * 18)
                p.drawLine(tip, QPointF(x - 4, tip.y() + sgn * 7))
                p.drawLine(tip, QPointF(x + 4, tip.y() + sgn * 7))
            self.text(p, ax, cy + R * 0.22, "⊙" if k < 0 else "⊗", 14, "accent" if k < 0 else "accent2",
                      QFont.Normal, "ui", Qt.AlignHCenter)
            self.add_hit(QRectF(ax - R * 0.18, cy - R * 0.18, R * 0.36, R * 0.36), ("concept", "superconductivity"),
                         self.page.T("coil"))
        self.text(p, cx, cy + R + 14, f"B = {B:.2f} T   ·   {self.page.T('coil')}   ·   194 mm",
                  10, "text", QFont.Medium, "mono", Qt.AlignHCenter)

    # ---------------------------------------------------------------- luminosity
    def paint_lumi(self, p, w, h):
        th = self.th
        pg = self.page
        cx, cy = w / 2, h * 0.45
        # two bunches approaching each other at a crossing angle
        sx = min(w, h) * 0.3
        t = (pg.phase * 0.6) % 2.0 - 1.0
        for sgn, col in ((1, "accent"), (-1, "accent2")):
            x = cx - sgn * sx * t
            y = cy - sgn * 6 * t
            g = QRadialGradient(QPointF(0, 0), 46)
            g.setColorAt(0, th.c(col, 0.85))
            g.setColorAt(1, th.c(col, 0.0))
            p.setPen(Qt.NoPen)
            p.setBrush(g)
            p.save()
            p.translate(x, y)
            p.scale(1.8, 0.35 + 0.65 * min(1.0, pg.beta_star / 0.6))
            p.drawEllipse(QPointF(0, 0), 46, 46)
            p.restore()
        if abs(t) < 0.12:
            for k in range(int(min(60, pg.mu))):
                a = 2 * math.pi * k / max(1, pg.mu) + pg.phase
                r = 30 + 40 * ((k * 37) % 11) / 11
                p.setPen(QPen(th.c("warn", 0.6), 1))
                p.drawLine(QPointF(cx, cy), QPointF(cx + r * math.cos(a), cy + r * math.sin(a)))
        self.text(p, cx, h * 0.78, f"L = {fmt_sci(pg.lumi)} cm⁻²s⁻¹", 18, "accent", QFont.DemiBold, "mono",
                  Qt.AlignHCenter)
        self.text(p, cx, h * 0.78 + 34, f"μ ≈ {pg.mu:.0f}   ·   σ* ≈ {pg.sigma_um:.1f} μm", 12, "text",
                  QFont.Normal, "mono", Qt.AlignHCenter)
        r = self.text(p, cx, h * 0.10, "L = N²·n_b·f·γ·F / (4π·εₙ·β*)", 13, "muted", QFont.Normal, "mono",
                      Qt.AlignHCenter)
        self.add_hit(r, ("concept", "luminosity"))

    # ---------------------------------------------------------------- synchrotron radiation
    def paint_sync(self, p, w, h):
        th = self.th
        L, Rr, T, B = 90, w - 40, 30, h - 60
        lo_e, hi_e = 1.0, 4.0            # log10 GeV: 10 GeV .. 10 TeV
        lo_u, hi_u = -3.0, 11.0          # log10 eV
        X = lambda e: L + (math.log10(e) - lo_e) / (hi_e - lo_e) * (Rr - L)
        Y = lambda u: B - (math.log10(max(u, 1e-9)) - lo_u) / (hi_u - lo_u) * (B - T)
        p.setPen(QPen(th.c("line"), 1))
        for e in range(1, 5):
            x = L + (e - lo_e) / (hi_e - lo_e) * (Rr - L)
            p.drawLine(QPointF(x, T), QPointF(x, B))
            self.text(p, x, B + 6, {1: "10 GeV", 2: "100 GeV", 3: "1 TeV", 4: "10 TeV"}[e], 8.5, "muted",
                      QFont.Normal, "mono", Qt.AlignHCenter)
        for u in range(-3, 12, 2):
            y = B - (u - lo_u) / (hi_u - lo_u) * (B - T)
            p.drawLine(QPointF(L, y), QPointF(Rr, y))
            lab = {-3: "1 meV", -1: "0.1 eV", 1: "10 eV", 3: "1 keV", 5: "100 keV", 7: "10 MeV", 9: "1 GeV",
                   11: "100 GeV"}[u]
            self.text(p, L - 8, y, lab, 8.5, "muted", QFont.Normal, "mono", Qt.AlignRight | Qt.AlignVCenter)
        for m, rc, col, name in ((accel.M_P, accel.R_P, "accent", self.page.T("proton")),
                                 (accel.M_E, accel.R_E, "accent2", self.page.T("electron"))):
            path = QPainterPath()
            for i in range(121):
                e = 10 ** (lo_e + (hi_e - lo_e) * i / 120)
                u = accel.synchrotron_loss_ev(e, accel.LHC["rho"], m, rc)
                pt = QPointF(X(e), Y(u))
                path.moveTo(pt) if i == 0 else path.lineTo(pt)
            p.setPen(QPen(th.c(col), 2.5))
            p.setBrush(Qt.NoBrush)
            p.save()
            p.setClipRect(QRectF(L, T, Rr - L, B - T))
            p.drawPath(path)
            p.restore()
            self.text(p, Rr - 6, Y(accel.synchrotron_loss_ev(10 ** (hi_e - 0.35), accel.LHC["rho"], m, rc)) - 20,
                      name, 11, col, QFont.DemiBold, "head", Qt.AlignRight)
        # markers
        for e, m, rc, col, key in ((104.5, accel.M_E, accel.R_E, "accent2", "lep_note"),
                                   (6800.0, accel.M_P, accel.R_P, "accent", "lhc_note")):
            u = accel.synchrotron_loss_ev(e, 3026.0 if m == accel.M_E else accel.LHC["rho"], m, rc)
            pt = QPointF(X(e), Y(u))
            p.setPen(QPen(th.c("bg"), 2))
            p.setBrush(th.c(col))
            p.drawEllipse(pt, 6, 6)
            self.text(p, pt.x() + 10, pt.y() - 22, f"{self.page.T(key)}: {_ev(u)}", 10, "text", QFont.Medium,
                      "ui")
        self.add_hit(QRectF(L, T, Rr - L, B - T), ("concept", "synchrotron_radiation"))
        self.text(p, L, T - 24, self.page.T("loss_ev"), 9, "muted", QFont.DemiBold, "mono")


def _ev(u):
    for s, n in ((1e9, "GeV"), (1e6, "MeV"), (1e3, "keV")):
        if u >= s:
            return f"{u / s:.3g} {n}"
    return f"{u:.3g} eV"


class RingPage(Page):
    key = "ring"

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        self.view = "ring"
        self.state = {}
        self.energy = 6800.0
        self.phase = 0.0
        self.N = 1.2e11
        self.nb = 2464
        self.beta_star = 0.30
        self.eps = 2.5
        self.theta = 320.0
        self.btns = {}
        for v in ("ring", "dipole", "lumi", "sync"):
            b = self.tool_button(self.T("view_" + v))
            b.clicked.connect(lambda _=False, vv=v: self.set_view(vv))
            self.btns[v] = b
        row = QHBoxLayout()
        row.setSpacing(14)
        self.canvas = RingCanvas(self)
        self.canvas.clicked.connect(lambda pl: self.ctx.show_concept(pl[1]))
        row.addWidget(self.canvas, 1)
        # luminosity controls
        self.lpanel = QWidget()
        lf = QFormLayout(self.lpanel)
        lf.setVerticalSpacing(10)
        self.sl = {}
        for key, lo, hi, val, scale in (("protons_bunch", 50, 250, 120, 1e9), ("n_bunches", 1, 2808, 2464, 1),
                                        ("beta_star", 10, 200, 30, 0.01), ("emittance", 10, 50, 25, 0.1),
                                        ("crossing_angle", 0, 500, 320, 1)):
            s = QSlider(Qt.Horizontal)
            s.setRange(lo, hi)
            s.setValue(val)
            lab = QLabel("")
            lab.setStyleSheet("font-family: 'JetBrains Mono';")
            s.valueChanged.connect(self.recalc)
            box = QVBoxLayout()
            box.addWidget(s)
            box.addWidget(lab)
            lf.addRow(self.T(key), box)
            self.sl[key] = (s, lab, scale)
        self.rates = QLabel("")
        self.rates.setWordWrap(True)
        self.rates.setStyleSheet("font-family: 'JetBrains Mono';")
        rl = QLabel(up(self.T("rates")))
        rl.setObjectName("StepCount")
        lf.addRow(rl)
        lf.addRow(self.rates)
        self.lpanel.setFixedWidth(int(330 * self.th.scale))
        row.addWidget(self.lpanel)
        self.body.addLayout(row, 1)
        # energy + readouts
        bottom = QHBoxLayout()
        bottom.setSpacing(10)
        ev = QVBoxLayout()
        l = QLabel(up(self.T("beam_energy")))
        l.setObjectName("StepCount")
        ev.addWidget(l)
        self.e_slider = QSlider(Qt.Horizontal)
        self.e_slider.setRange(450, 7000)
        self.e_slider.setValue(6800)
        self.e_slider.valueChanged.connect(self.set_energy)
        ev.addWidget(self.e_slider)
        wrap = QWidget()
        wrap.setLayout(ev)
        wrap.setFixedWidth(int(220 * self.th.scale))
        bottom.addWidget(wrap)
        self.r_e = Readout(self.T("beam_energy"))
        self.r_b = Readout(self.T("dipole_field"), unit="T")
        self.r_i = Readout(self.T("dipole_current"), unit="kA")
        self.r_f = Readout(self.T("rev_per_s"), unit="Hz")
        self.r_st = Readout(self.T("stored_energy"), unit="MJ")
        self.r_sy = Readout(self.T("sync_loss"))
        for r in (self.r_e, self.r_b, self.r_i, self.r_f, self.r_st, self.r_sy):
            bottom.addWidget(r, 1)
        self.body.addLayout(bottom)
        self.set_view("ring")
        self.recalc()
        self.set_energy(6800)

    def set_view(self, v):
        self.view = v
        for k, b in self.btns.items():
            b.setChecked(k == v)
        self.lpanel.setVisible(v == "lumi")
        self.canvas.update()

    def apply_state(self, state, index):
        self.state = state
        self.set_view(state.get("view", "ring"))
        if "energy" in state:
            self.e_slider.setValue(int(state["energy"]))

    def set_energy(self, e):
        self.energy = float(e)
        ek = self.energy - accel.M_P
        pp = accel.momentum(ek)
        B = accel.dipole_field(pp, accel.LHC["rho"])
        self.r_e.set(f"{self.energy / 1000:.2f}", "TeV")
        self.r_b.set(f"{B:.2f}")
        self.r_i.set(f"{accel.dipole_current_ka(B):.2f}")
        self.r_f.set(f"{accel.revolution_frequency(accel.LHC['circumference'], ek):,.0f}".replace(",", " "))
        self.r_st.set(f"{accel.stored_energy_mj(self.N, self.nb, self.energy):.0f}")
        self.r_sy.set(_ev(accel.synchrotron_loss_ev(self.energy, accel.LHC['rho'])))
        self.recalc()

    def recalc(self, *_):
        s = self.sl
        self.N = s["protons_bunch"][0].value() * 1e9
        self.nb = s["n_bunches"][0].value()
        self.beta_star = s["beta_star"][0].value() * 0.01
        self.eps = s["emittance"][0].value() * 0.1
        self.theta = s["crossing_angle"][0].value()
        s["protons_bunch"][1].setText(f"{self.N:.2e}")
        s["n_bunches"][1].setText(f"{self.nb}")
        s["beta_star"][1].setText(f"{self.beta_star * 100:.0f} cm")
        s["emittance"][1].setText(f"{self.eps:.1f} μm")
        s["crossing_angle"][1].setText(f"{self.theta:.0f} μrad")
        self.lumi = accel.luminosity(self.N, self.nb, self.energy, self.eps, self.beta_star, self.theta)
        self.mu = accel.pileup(self.lumi, self.nb)
        self.sigma_um = accel.beam_size_m(self.eps, self.beta_star, self.energy) * 1e6
        lines = []
        for proc, name in (("z_mumu", "Z → μμ"), ("ttbar", "t t̄"), ("h_gg", "H (all)")):
            xs = 55.0 if name == "H (all)" else events.PROCESSES[proc]["xs"]
            r = accel.events_per_second(self.lumi, xs)
            lines.append(f"{name:8s}{r:9.3g} /s")
        self.rates.setText("\n".join(lines))
        if hasattr(self, "r_st"):
            self.r_st.set(f"{accel.stored_energy_mj(self.N, self.nb, self.energy):.0f}")
        self.canvas.update()

    def tick(self, dt):
        super().tick(dt)
        self.phase += dt * 0.35
        self.canvas.update()
