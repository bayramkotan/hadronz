"""Module 08 — decay and time: the decay law, cosmic muons, decay lengths, lifetimes and chains."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QFont, QPainterPath, QPen
from PySide6.QtWidgets import QComboBox, QHBoxLayout, QLabel, QPushButton, QSlider

from ...core import particles as P
from ...core.rng import Rng
from ..widgets import Canvas, Readout
from ...core.i18n import up
from .base import Page

UNSTABLE = ["mu-", "tau-", "pi+", "pi0", "K+", "K0S", "Lambda", "Xi-", "Omega-", "D0", "B0", "Lambda_b", "n",
            "eta", "Jpsi", "Upsilon", "rho0", "Delta++", "Z", "W+", "H", "t"]
FORCE = {"rho0": "strong", "Delta++": "strong", "phi": "strong", "Jpsi": "strong", "Upsilon": "strong",
         "pi0": "em", "eta": "em", "Z": "weak", "W+": "weak", "H": "weak", "t": "weak"}
N_DOTS = 400


class DecayCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page

    def paint(self, p, w, h):
        self.grid_bg(p, w, h)
        getattr(self, "paint_" + self.page.mode)(p, w, h)

    # ------------------------------------------------------------ decay law
    def paint_curve(self, p, w, h):
        th = self.th
        pg = self.page
        T = pg.sim_t                     # in units of tau
        n = int(math.sqrt(N_DOTS))
        size = min(w * 0.42, h - 80)
        cell = size / n
        x0, y0 = 40, (h - size) / 2
        alive = 0
        for i, td in enumerate(pg.decay_times):
            r, c = divmod(i, n)
            q = QPointF(x0 + (c + 0.5) * cell, y0 + (r + 0.5) * cell)
            if td > T:
                alive += 1
                p.setPen(Qt.NoPen)
                p.setBrush(th.c("lepton"))
                p.drawEllipse(q, cell * 0.32, cell * 0.32)
            else:
                age = T - td
                if age < 0.15:
                    p.setPen(Qt.NoPen)
                    p.setBrush(th.c("warn", 1 - age / 0.15))
                    p.drawEllipse(q, cell * 0.6, cell * 0.6)
                p.setPen(QPen(th.c("faint", 0.5), 1))
                p.setBrush(Qt.NoBrush)
                p.drawEllipse(q, cell * 0.2, cell * 0.2)
        self.add_hit(QRectF(x0, y0, size, size), ("concept", "lifetime"))
        # plot
        L, R, Tp, B = w * 0.52, w - 30, y0, y0 + size
        p.setPen(QPen(th.c("line"), 1))
        p.drawRect(QRectF(L, Tp, R - L, B - Tp))
        tmax = 5.0
        X = lambda t: L + t / tmax * (R - L)
        Y = lambda f: B - f * (B - Tp)
        for k in range(0, 6):
            self.text(p, X(k), B + 6, f"{k}τ", 8.5, "muted", QFont.Normal, "mono", Qt.AlignHCenter)
        for f in (0.25, 0.5, 0.75, 1.0):
            self.text(p, L - 6, Y(f), f"{f:.2f}", 8, "muted", QFont.Normal, "mono", Qt.AlignRight | Qt.AlignVCenter)
        path = QPainterPath()
        for i in range(201):
            t = tmax * i / 200
            pt = QPointF(X(t), Y(math.exp(-t)))
            path.moveTo(pt) if i == 0 else path.lineTo(pt)
        p.setPen(QPen(th.c("accent"), 2))
        p.drawPath(path)
        # half-life marker
        hl = math.log(2)
        p.setPen(QPen(th.c("accent2", 0.7), 1, Qt.DashLine))
        p.drawLine(QPointF(X(hl), Y(0)), QPointF(X(hl), Y(0.5)))
        p.drawLine(QPointF(L, Y(0.5)), QPointF(X(hl), Y(0.5)))
        self.text(p, X(hl) + 4, Y(0.5) - 18, "t½ = τ·ln2", 8.5, "accent2", QFont.Normal, "mono")
        # MC history
        p.setPen(Qt.NoPen)
        p.setBrush(th.c("lepton"))
        for t, f in pg.history:
            if t <= tmax:
                p.drawEllipse(QPointF(X(t), Y(f)), 2.4, 2.4)
        self.text(p, L, Tp - 22, f"{self.page.T('survivors')}: {alive}/{N_DOTS}   ·   "
                  f"{self.page.T('expected')}: {N_DOTS * math.exp(-min(T, 50)):.0f}", 10, "text", QFont.Medium, "mono")

    # ------------------------------------------------------------ cosmic muons
    def paint_cosmic(self, p, w, h):
        th = self.th
        pg = self.page
        E = pg.energy
        m = P.mass("mu-")
        g = max(1.0, E / m)
        b = math.sqrt(max(0.0, 1 - 1 / g ** 2))
        ctau = P.ctau_m(P.get("mu-"))
        H_km = 15.0
        surv_rel = math.exp(-H_km * 1000 / (g * b * ctau))
        surv_cls = math.exp(-H_km * 1000 / (b * ctau))
        top, bot = 50, h - 50
        for col_i, (title, surv, colr) in enumerate(((self.page.T("without_rel"), surv_cls, "bad"),
                                                     (self.page.T("with_rel"), surv_rel, "good"))):
            cx = w * (0.28 + 0.44 * col_i)
            p.setPen(QPen(th.c("line"), 1))
            p.drawLine(QPointF(cx - 120, bot), QPointF(cx + 120, bot))
            self.text(p, cx, top - 34, title, 11, "text", QFont.DemiBold, "ui", Qt.AlignHCenter)
            self.text(p, cx, bot + 8, f"{surv * 100:.3g} %" if surv > 1e-6 else f"{surv:.1e}", 16, colr,
                      QFont.DemiBold, "mono", Qt.AlignHCenter)
            rng = Rng(11 + col_i)
            lam = (g * b * ctau) if col_i else (b * ctau)
            for k in range(36):
                x = cx - 100 + 200 * rng.next()
                d_decay = rng.expo(lam)
                speed = 0.18
                yfrac = ((pg.t * speed + k / 36.0) % 1.0)
                depth = yfrac * H_km * 1000
                y = top + (bot - top) * yfrac
                if depth < d_decay:
                    p.setPen(Qt.NoPen)
                    p.setBrush(th.c("t_mu"))
                    p.drawEllipse(QPointF(x, y), 3, 3)
                    p.setPen(QPen(th.c("t_mu", 0.3), 1))
                    p.drawLine(QPointF(x, y), QPointF(x, max(top, y - 18)))
                else:
                    yd = top + (bot - top) * d_decay / (H_km * 1000)
                    if yd < y:
                        p.setPen(QPen(th.c("t_e", 0.6), 1))
                        p.drawLine(QPointF(x, yd), QPointF(x + 12, yd + 10))
                        p.setPen(QPen(th.c("t_nu", 0.5), 1, Qt.DotLine))
                        p.drawLine(QPointF(x, yd), QPointF(x - 10, yd + 12))
        for km in (0, 5, 10, 15):
            y = bot - (bot - top) * km / H_km
            self.text(p, 14, y, f"{km} km", 8.5, "muted", QFont.Normal, "mono", Qt.AlignLeft | Qt.AlignVCenter)
        self.text(p, w / 2, top - 34, f"γ = {g:.1f}", 13, "accent", QFont.DemiBold, "mono", Qt.AlignHCenter)
        self.add_hit(QRectF(0, 0, w, h), ("concept", "time_dilation"))

    # ------------------------------------------------------------ decay length
    def paint_length(self, p, w, h):
        th = self.th
        pg = self.page
        L0, R0 = 60, w - 40
        lo, hi = -15.0, 5.0
        X = lambda lg: L0 + (lg - lo) / (hi - lo) * (R0 - L0)
        y = h * 0.42
        p.setPen(QPen(th.c("line"), 1.4))
        p.drawLine(QPointF(L0, y), QPointF(R0, y))
        labels = {-15: "1 fm", -12: "1 pm", -9: "1 nm", -6: "1 μm", -3: "1 mm", 0: "1 m", 3: "1 km"}
        for e in range(-15, 6):
            x = X(e)
            p.drawLine(QPointF(x, y - 4), QPointF(x, y + 4))
            if e in labels:
                self.text(p, x, y + 8, labels[e], 8.5, "muted", QFont.Normal, "mono", Qt.AlignHCenter)
        # detector scale
        for i, (name, r) in enumerate((("beampipe", 0.022), ("pixel", 0.03), ("strip", 1.08), ("ecal", 1.29),
                                       ("muon", 7.4))):
            x = X(math.log10(r))
            top = y - 60 - 22 * i
            p.setPen(QPen(th.c(name, 0.9), 2))
            p.drawLine(QPointF(x, top), QPointF(x, y))
            self.text(p, x + 4, top - 8, self.page.T("layer_" + name), 8, name, QFont.Normal, "mono", Qt.AlignLeft)
        self.text(p, L0, y - 130, up(self.page.T("scale_hint")), 8, "muted", QFont.DemiBold, "mono")
        # particles at the chosen momentum
        pmom = pg.momentum
        rows = []
        for k in UNSTABLE:
            part = P.get(k)
            ct = P.ctau_m(part)
            if ct is None:
                continue
            L = pmom / part["mass"] * ct
            rows.append((L, k, part))
        rows.sort()
        lanes = [-1e9] * 6
        for L, k, part in rows:
            lg = math.log10(max(L, 1e-18))
            if lg < lo or lg > hi:
                continue
            x = X(lg)
            lane = 0
            while lane < 5 and x - lanes[lane] < 46:
                lane += 1
            lanes[lane] = x
            yy = y + 40 + lane * 34
            sel = k == pg.particle
            col = "accent" if sel else "text"
            p.setPen(QPen(th.c(col, 0.6), 1, Qt.DotLine))
            p.drawLine(QPointF(x, y), QPointF(x, yy))
            p.setPen(Qt.NoPen)
            p.setBrush(th.c(col))
            p.drawEllipse(QPointF(x, y), 4 if not sel else 6, 4 if not sel else 6)
            r = self.sym(p, x, yy + 8, part["sym"], 12 if not sel else 15, col)
            self.add_hit(r.adjusted(-4, -4, 4, 4), ("particle", k), f"{part['name'][self.ctx.lang]}: "
                         f"{P.length_text(L)}")
        self.text(p, L0, h - 34, f"p = {pmom:g} GeV   ·   L = γβcτ = (p/m)·cτ", 11, "muted", QFont.Normal, "mono")

    # ------------------------------------------------------------ lifetime ladder
    def paint_ladder(self, p, w, h):
        th = self.th
        L0, R0 = 70, w - 40
        lo, hi = -26.0, 4.0
        X = lambda lg: L0 + (lg - lo) / (hi - lo) * (R0 - L0)
        y = h * 0.55
        p.setPen(QPen(th.c("line"), 1.4))
        p.drawLine(QPointF(L0, y), QPointF(R0, y))
        for e in range(-26, 5, 2):
            x = X(e)
            p.drawLine(QPointF(x, y - 4), QPointF(x, y + 4))
            sup = str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
            self.text(p, x, y + 8, f"10{sup} s", 8, "muted", QFont.Normal, "mono", Qt.AlignHCenter)
        items = []
        for k in UNSTABLE + ["phi"]:
            part = P.get(k)
            t = P.lifetime(part)
            if t:
                items.append((t, k, part))
        items.sort()
        lanes = [-1e9] * 7
        for t, k, part in items:
            x = X(math.log10(t))
            lane = 0
            while lane < 6 and x - lanes[lane] < 40:
                lane += 1
            lanes[lane] = x
            force = FORCE.get(k, "weak")
            col = {"strong": "good", "em": "warn", "weak": "lepton"}[force]
            yy = y - 40 - lane * 36
            p.setPen(QPen(th.c(col, 0.5), 1, Qt.DotLine))
            p.drawLine(QPointF(x, y), QPointF(x, yy + 10))
            p.setPen(Qt.NoPen)
            p.setBrush(th.c(col))
            p.drawEllipse(QPointF(x, y), 4, 4)
            r = self.sym(p, x, yy, part["sym"], 12, col)
            self.add_hit(r.adjusted(-4, -4, 4, 4), ("particle", k), P.time_text(t))
        lx = L0
        for force, col, lab in (("strong", "good", "f_strong"), ("em", "warn", "f_em"), ("weak", "lepton", "f_weak")):
            p.setPen(Qt.NoPen)
            p.setBrush(th.c(col))
            p.drawEllipse(QPointF(lx + 6, h - 36), 5, 5)
            r = self.text(p, lx + 16, h - 36, self.page.T(lab), 10, col, QFont.Medium, "ui", Qt.AlignLeft | Qt.AlignVCenter)
            lx = r.right() + 24
        self.text(p, R0, h - 44, "p: > 10³⁴ yıl" if self.ctx.lang == "tr" else "p: > 10³⁴ years", 10, "hadron",
                  QFont.DemiBold, "mono", Qt.AlignRight)

    # ------------------------------------------------------------ decay chain
    def paint_chain(self, p, w, h):
        th = self.th
        nodes = {"B0": (0.12, 0.5), "Jpsi": (0.45, 0.28), "K0S": (0.45, 0.72), "mu+": (0.82, 0.14),
                 "mu-": (0.82, 0.40), "pi+": (0.82, 0.60), "pi-": (0.82, 0.86)}
        edges = [("B0", "Jpsi", None), ("B0", "K0S", 0.000891), ("Jpsi", "mu+", None), ("Jpsi", "mu-", 0.05961),
                 ("K0S", "pi+", None), ("K0S", "pi-", 0.6920)]
        Q = lambda k: QPointF(60 + nodes[k][0] * (w - 120), 30 + nodes[k][1] * (h - 60))
        frac = self.page.chain_frac
        for i, (a, b, br) in enumerate(edges):
            f = max(0.0, min(1.0, frac * 3 - (i // 2)))
            if f <= 0:
                continue
            A, B = Q(a), Q(b)
            Bf = QPointF(A.x() + (B.x() - A.x()) * f, A.y() + (B.y() - A.y()) * f)
            p.setPen(QPen(th.c("accent", 0.8), 2))
            p.drawLine(A, Bf)
            if br and f >= 1:
                mid = QPointF((A.x() + B.x()) / 2, (A.y() + B.y()) / 2 + (20 if B.y() > A.y() else -20))
                self.text(p, mid.x(), (A.y() + 2 * B.y()) / 3 + 16 if B.y() > A.y() else mid.y(), f"BR = {br * 100:.3g} %", 9,
                          "muted", QFont.Normal, "mono", Qt.AlignHCenter)
        syms = {"B0": "B⁰", "Jpsi": "J/ψ", "K0S": "K⁰ₛ", "mu+": "μ⁺", "mu-": "μ⁻", "pi+": "π⁺", "pi-": "π⁻"}
        keys = {"mu+": "mu-", "pi-": "pi+"}
        for k, _ in nodes.items():
            q = Q(k)
            p.setPen(QPen(th.c("line"), 1.2))
            p.setBrush(th.c("panel"))
            p.drawRoundedRect(QRectF(q.x() - 42, q.y() - 24, 84, 48), 12, 12)
            self.sym(p, q.x(), q.y(), syms[k], 17, "text")
            self.add_hit(QRectF(q.x() - 42, q.y() - 24, 84, 48), ("particle", keys.get(k, k)))
        total = 0.000891 * 0.05961 * 0.6920
        self.text(p, w / 2, h - 26, f"{self.page.T('chain_total')}: {total:.2e}  ≈ 1 / {1 / total:,.0f}".replace(",", " "),
                  11, "accent", QFont.DemiBold, "mono", Qt.AlignHCenter)


class DecayPage(Page):
    key = "decay"

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        self.mode = "curve"
        self.particle = "mu-"
        self.energy = 4.0
        self.momentum = 50.0
        self.chain_frac = 1.0
        self.btn = {}
        for m in ("curve", "cosmic", "length", "ladder", "chain"):
            b = self.tool_button(self.T("mode_" + m))
            b.clicked.connect(lambda _=False, mm=m: self.set_mode(mm))
            self.btn[m] = b
        self.canvas = DecayCanvas(self)
        self.canvas.clicked.connect(self._click)
        self.body.addWidget(self.canvas, 1)
        row = QHBoxLayout()
        row.setSpacing(10)
        self.cb = QComboBox()
        for k in UNSTABLE:
            part = P.get(k)
            self.cb.addItem(f"{part['sym']}  {part['name'][self.lang]}", k)
        self.cb.currentIndexChanged.connect(self._particle)
        row.addWidget(QLabel(self.T("particle")))
        row.addWidget(self.cb)
        self.sl_label = QLabel("")
        self.sl_label.setObjectName("StepCount")
        row.addWidget(self.sl_label)
        self.sl = QSlider(Qt.Horizontal)
        self.sl.setRange(0, 100)
        self.sl.valueChanged.connect(self._slide)
        self.sl.setMinimumWidth(int(200 * self.th.scale))
        row.addWidget(self.sl, 2)
        self.r_tau = Readout(self.T("lifetime"))
        self.r_half = Readout(self.T("half_life"))
        self.r_len = Readout(self.T("decay_len"))
        self.r_lab = Readout(self.T("lab_lifetime"))
        for r in (self.r_tau, self.r_half, self.r_len, self.r_lab):
            r.setMinimumWidth(int(130 * self.th.scale))
            row.addWidget(r, 1)
        self.body.addLayout(row)
        self.restart_mc()
        self.set_mode("curve")

    def restart_mc(self):
        rng = Rng(2024)
        self.decay_times = [rng.expo(1.0) for _ in range(N_DOTS)]
        self.sim_t = 0.0
        self.history = []

    def set_mode(self, m):
        self.mode = m
        for k, b in self.btn.items():
            b.setChecked(k == m)
        self.sl.blockSignals(True)
        if m == "cosmic":
            self.sl_label.setText(up(self.T("energy_cosmic")))
            self.sl.setValue(int(100 * math.log10(self.energy / 0.2) / math.log10(1000 / 0.2)))
        else:
            self.sl_label.setText(up(self.T("momentum_gev")))
            self.sl.setValue(int(100 * math.log10(self.momentum / 0.5) / math.log10(5000 / 0.5)))
        self.sl.blockSignals(False)
        if m == "curve":
            self.restart_mc()
        if m == "chain":
            self.chain_frac = 0.0
        self.refresh()

    def _slide(self, v):
        if self.mode == "cosmic":
            self.energy = 0.2 * (1000 / 0.2) ** (v / 100)
        else:
            self.momentum = round(0.5 * (5000 / 0.5) ** (v / 100), 1)
        self.refresh()

    def _particle(self, _i):
        self.particle = self.cb.currentData()
        self.refresh()

    def _click(self, pl):
        if pl[0] == "particle":
            self.ctx.show_particle(pl[1])
        else:
            self.ctx.show_concept(pl[1])

    def apply_state(self, state, index):
        k = state.get("particle", self.particle)
        i = self.cb.findData(k)
        if i >= 0:
            self.cb.setCurrentIndex(i)
        self.set_mode(state.get("mode", "curve"))

    def refresh(self):
        part = P.get(self.particle if self.mode != "cosmic" else "mu-")
        tau = P.lifetime(part)
        self.r_tau.set(P.time_text(tau))
        self.r_half.set(P.time_text(tau * math.log(2)) if tau else "∞")
        if self.mode == "cosmic":
            g = max(1.0, self.energy / part["mass"])
            b = math.sqrt(max(0.0, 1 - 1 / g ** 2))
            self.r_len.set(P.length_text(g * b * P.ctau_m(part)))
            self.r_lab.set(P.time_text(g * tau))
            self.sl_label.setText(up(self.T("energy_cosmic")) + f"  {self.energy:.1f}")
        else:
            L = self.momentum / part["mass"] * P.ctau_m(part) if tau else None
            self.r_len.set(P.length_text(L))
            self.sl_label.setText(up(self.T("momentum_gev")) + f"  {self.momentum:g}")
            E = math.hypot(self.momentum, part["mass"])
            self.r_lab.set(P.time_text(E / part["mass"] * tau) if tau else "∞")
        self.canvas.update()

    def tick(self, dt):
        super().tick(dt)
        if self.mode == "curve":
            self.sim_t += dt * 0.35
            if self.sim_t > 5.5:
                self.restart_mc()
            alive = sum(1 for t in self.decay_times if t > self.sim_t)
            if not self.history or self.sim_t - self.history[-1][0] > 0.1:
                self.history.append((self.sim_t, alive / N_DOTS))
        if self.mode == "chain" and self.chain_frac < 1:
            self.chain_frac = min(1.0, self.chain_frac + dt * 0.5)
        self.canvas.update()
