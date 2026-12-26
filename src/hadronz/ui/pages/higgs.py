"""Module 06 — the Higgs discovery: mass spectra fill up as luminosity grows; p0 scan and 5σ."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QFont, QPainterPath, QPen
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QSlider, QVBoxLayout, QWidget

from ...core import higgs as H, particles as P
from ..widgets import Canvas, Readout
from ...core.i18n import up
from .base import Page

LMAX = H.LMAX
NSTEP = H.NSTEP


class SpectrumCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page

    def paint(self, p, w, h):
        th = self.th
        pg = self.page
        self.grid_bg(p, w, h)
        if pg.show == "br":
            self.paint_br(p, w, h)
            return
        ch = pg.channel
        counts = pg.counts(ch)
        L = pg.lumi
        xs = H.centers(ch)
        c = H.CHANNELS[ch]
        bg = H.background_curve(ch, counts, L) if L > 0 else [0.0] * len(xs)
        sig = [H.expected_sig(ch, m) * L for m in xs]
        left, right, top = 70, w - 24, 34
        main_b = h * 0.70
        res_t, res_b = main_b + 18, h - 34
        ymax = max([n + 2 * math.sqrt(max(n, 1)) for n in counts] + [b + s for b, s in zip(bg, sig)] + [4.0]) * 1.12
        X = lambda m: left + (m - c["lo"]) / (c["hi"] - c["lo"]) * (right - left)
        Y = lambda v: main_b - v / ymax * (main_b - top)
        # axes
        p.setPen(QPen(th.c("line"), 1))
        p.drawRect(QRectF(left, top, right - left, main_b - top))
        p.drawRect(QRectF(left, res_t, right - left, res_b - res_t))
        step = 10 if (c["hi"] - c["lo"]) <= 60 else 20
        m = c["lo"]
        while m <= c["hi"] + 1e-9:
            x = X(m)
            p.setPen(QPen(th.c("line"), 1))
            p.drawLine(QPointF(x, res_b), QPointF(x, res_b + 4))
            self.text(p, x, res_b + 6, f"{m:.0f}", 8.5, "muted", QFont.Normal, "mono", Qt.AlignHCenter)
            m += step
        self.text(p, right, res_b + 18, self.page.T("axis_" + ch), 8.5, "muted", QFont.Normal, "mono",
                  Qt.AlignRight)
        nt = 5
        for i in range(nt + 1):
            v = ymax * i / nt
            y = Y(v)
            self.text(p, left - 6, y, f"{v:.0f}", 8, "muted", QFont.Normal, "mono", Qt.AlignRight | Qt.AlignVCenter)
        self.text(p, left, top - 22, self.page.T("events_per_bin", w=f"{c['width']:.0f}"), 8.5, "muted",
                  QFont.DemiBold, "mono")
        # 125 GeV marker
        x125 = X(H.M_H)
        p.setPen(QPen(th.c("scalar", 0.35), 1, Qt.DashLine))
        p.drawLine(QPointF(x125, top), QPointF(x125, res_b))
        if L <= 0:
            return
        # background and signal+background curves
        for vals, col, style, wd in ((bg, "accent2", Qt.DashLine, 1.8),
                                     ([b + s for b, s in zip(bg, sig)], "scalar", Qt.SolidLine, 2.2)):
            path = QPainterPath()
            for i, (m, v) in enumerate(zip(xs, vals)):
                pt = QPointF(X(m), Y(v))
                path.moveTo(pt) if i == 0 else path.lineTo(pt)
            p.setPen(QPen(th.c(col), wd, style))
            p.setBrush(Qt.NoBrush)
            if col == "scalar" and not pg.show_signal:
                continue
            p.drawPath(path)
        # data points with Poisson error bars
        for m, n in zip(xs, counts):
            x, y = X(m), Y(n)
            e = math.sqrt(n)
            p.setPen(QPen(th.c("text"), 1.2))
            p.drawLine(QPointF(x, Y(max(0, n - e))), QPointF(x, Y(n + e)))
            p.setPen(Qt.NoPen)
            p.setBrush(th.c("text"))
            p.drawEllipse(QPointF(x, y), 2.6, 2.6)
        # residuals: data - background
        rmax = max([abs(n - b) + math.sqrt(max(n, 1)) for n, b in zip(counts, bg)] + [3.0])
        RY = lambda v: (res_t + res_b) / 2 - v / rmax * (res_b - res_t) / 2 * 0.9
        p.setPen(QPen(th.c("accent2", 0.6), 1, Qt.DashLine))
        p.drawLine(QPointF(left, RY(0)), QPointF(right, RY(0)))
        if pg.show_signal:
            path = QPainterPath()
            for i, (m, s) in enumerate(zip(xs, sig)):
                pt = QPointF(X(m), RY(s))
                path.moveTo(pt) if i == 0 else path.lineTo(pt)
            p.setPen(QPen(th.c("scalar"), 1.8))
            p.drawPath(path)
        for m, n, b in zip(xs, counts, bg):
            x = X(m)
            e = math.sqrt(max(n, 1))
            p.setPen(QPen(th.c("text", 0.8), 1))
            p.drawLine(QPointF(x, RY(n - b - e)), QPointF(x, RY(n - b + e)))
            p.setPen(Qt.NoPen)
            p.setBrush(th.c("text"))
            p.drawEllipse(QPointF(x, RY(n - b)), 2.0, 2.0)
        self.text(p, left + 8, res_t + 4, self.page.T("excess") + " = data − bg", 8, "muted", QFont.Normal, "mono")
        # legend
        lx, ly = right - 210, top + 10
        for i, (col, lab, style) in enumerate((("text", self.page.T("data"), None),
                                               ("accent2", self.page.T("bg_fit" if c["fit"] == "sideband" else "bg_pred"),
                                                Qt.DashLine),
                                               ("scalar", self.page.T("signal_model"), Qt.SolidLine))):
            y = ly + 18 * i
            if style is None:
                p.setPen(Qt.NoPen)
                p.setBrush(th.c(col))
                p.drawEllipse(QPointF(lx + 10, y + 7), 3, 3)
            else:
                p.setPen(QPen(th.c(col), 2, style))
                p.drawLine(QPointF(lx, y + 7), QPointF(lx + 20, y + 7))
            self.text(p, lx + 28, y, lab, 9, "text", QFont.Normal, "ui")
        self.text(p, left + 10, top + 8, f"∫L dt = {L:.1f} fb⁻¹", 12, "accent", QFont.DemiBold, "mono")
        self.text(p, left + 10, top + 30, self.page.T("ch_" + ch), 10, "text", QFont.Medium, "ui")
        self.add_hit(QRectF(left, top, right - left, main_b - top), ("concept", "invariant_mass"))
        self.add_hit(QRectF(left, res_t, right - left, res_b - res_t), ("concept", "background"))

    def paint_br(self, p, w, h):
        th = self.th
        part = P.get("H")
        names = {"b": "b b̄", "W+": "W W*", "g": "g g", "tau-": "τ τ", "c": "c c̄", "Z": "Z Z*",
                 "gamma": "γ γ", "mu-": "μ μ"}
        self.text(p, 40, 20, up(self.page.T("br_title")), 9, "muted", QFont.DemiBold, "mono")
        left, right, top = 140, w - 120, 60
        rowh = min(46, (h - 100) / 9)
        lo, hi = -4.0, 0.0
        for i, (br, prods) in enumerate(part["decays"]):
            k = prods[0] if prods[0] != "Z" or prods[1] != "gamma" else "Zg"
            name = "Z γ" if k == "Zg" else names.get(prods[0], prods[0])
            y = top + i * rowh
            highlight = name in ("γ γ", "Z Z*")
            self.text(p, left - 16, y + rowh / 2, name, 13, "scalar" if highlight else "text", QFont.DemiBold,
                      "head", Qt.AlignRight | Qt.AlignVCenter)
            bw = (math.log10(br) - lo) / (hi - lo) * (right - left)
            p.setPen(Qt.NoPen)
            p.setBrush(th.c("line"))
            p.drawRoundedRect(QRectF(left, y + rowh * 0.3, right - left, rowh * 0.4), 4, 4)
            p.setBrush(th.c("scalar" if highlight else "accent"))
            p.drawRoundedRect(QRectF(left, y + rowh * 0.3, bw * self.page.anim, rowh * 0.4), 4, 4)
            self.text(p, right + 10, y + rowh / 2, f"{br * 100:.3g} %", 10, "muted", QFont.Normal, "mono",
                      Qt.AlignLeft | Qt.AlignVCenter)
        self.add_hit(QRectF(0, 0, w, h), ("concept", "branching_ratio"))


class P0Canvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page

    def paint(self, p, w, h):
        th = self.th
        pg = self.page
        p.setPen(QPen(th.c("line"), 1))
        p.setBrush(th.c("panel"))
        p.drawRoundedRect(QRectF(0, 0, w, h), 8, 8)
        self.text(p, 12, 8, up(self.page.T("p0_title")), 8, "muted", QFont.DemiBold, "mono")
        left, right, top, bot = 54, w - 14, 30, h - 28
        lo_m, hi_m = 110.0, 150.0
        X = lambda m: left + (m - lo_m) / (hi_m - lo_m) * (right - left)
        zmax = 7.0
        Y = lambda z: top + z / zmax * (bot - top)
        for z in range(0, 8):
            y = Y(z)
            p.setPen(QPen(th.c("line" if z not in (3, 5) else ("warn" if z == 3 else "bad"), 0.8), 1, Qt.DashLine))
            p.drawLine(QPointF(left, y), QPointF(right, y))
            if z in (1, 2, 3, 4, 5, 6):
                pv = H.p0(z)
                self.text(p, left - 4, y, f"{z}σ", 7.5, "muted", QFont.Normal, "mono", Qt.AlignRight | Qt.AlignVCenter)
                self.text(p, right - 2, y - 12, f"{pv:.0e}", 7, "faint", QFont.Normal, "mono", Qt.AlignRight)
        for m in (110, 120, 130, 140, 150):
            self.text(p, X(m), bot + 4, str(m), 7.5, "muted", QFont.Normal, "mono", Qt.AlignHCenter)
        if pg.lumi <= 0:
            return
        for ch, col in (("gg", "accent2"), ("4l", "good")):
            scan = H.mass_scan(ch, pg.counts(ch), pg.lumi)
            path = QPainterPath()
            for i, (m, z, _p) in enumerate(scan):
                pt = QPointF(X(m), Y(min(zmax, z)))
                path.moveTo(pt) if i == 0 else path.lineTo(pt)
            p.setPen(QPen(th.c(col), 1.8))
            p.setBrush(Qt.NoBrush)
            p.drawPath(path)
        # combined
        sg = {m: z for m, z, _ in H.mass_scan("gg", pg.counts("gg"), pg.lumi)}
        s4 = {m: z for m, z, _ in H.mass_scan("4l", pg.counts("4l"), pg.lumi)}
        path = QPainterPath()
        for i, m in enumerate(sorted(sg)):
            z = H.combined(sg[m], s4.get(m, 0.0))
            pt = QPointF(X(m), Y(min(zmax, z)))
            path.moveTo(pt) if i == 0 else path.lineTo(pt)
        p.setPen(QPen(th.c("text"), 2.4))
        p.drawPath(path)
        self.text(p, left + 6, bot - 44, "— γγ", 8.5, "accent2", QFont.DemiBold, "mono")
        self.text(p, left + 6, bot - 30, "— 4ℓ", 8.5, "good", QFont.DemiBold, "mono")
        self.text(p, left + 6, bot - 16, "— γγ + 4ℓ", 8.5, "text", QFont.DemiBold, "mono")
        self.add_hit(QRectF(0, 0, w, h), ("concept", "significance"))


class HiggsPage(Page):
    key = "higgs"

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        self.channel = "gg"
        self.show = "hist"
        self.show_signal = True
        self.lumi = 0.0
        self.target = 0.0
        self.anim = 1.0
        self.data = {ch: H.history(ch) for ch in H.ORDER}
        self._mass_cache = None
        self.btn = {}
        from PySide6.QtWidgets import QComboBox
        self.cb_ch = QComboBox()
        for ch in H.ORDER:
            self.cb_ch.addItem(self.T("ch_" + ch), ch)
        self.cb_ch.currentIndexChanged.connect(lambda _i: self.set_channel(self.cb_ch.currentData()))
        self.toolbar.addWidget(QLabel(self.T("channel")))
        self.toolbar.addWidget(self.cb_ch)
        self.btn_br = self.tool_button(self.T("br_title").split("(")[0].strip())
        self.btn_br.toggled.connect(self._br)
        row = QHBoxLayout()
        row.setSpacing(14)
        self.spec = SpectrumCanvas(self)
        self.spec.clicked.connect(lambda pl: self.ctx.show_concept(pl[1]))
        row.addWidget(self.spec, 3)
        side = QVBoxLayout()
        side.setSpacing(8)
        self.p0 = P0Canvas(self)
        self.p0.clicked.connect(lambda pl: self.ctx.show_concept(pl[1]))
        side.addWidget(self.p0, 1)
        self.r_gg = Readout(self.T("local_sig") + " γγ", "0.0", "σ")
        self.r_4l = Readout(self.T("local_sig") + " 4ℓ", "0.0", "σ")
        self.r_c = Readout(self.T("combined_sig"), "0.0", "σ")
        self.r_all = Readout(self.T("all_channels"), "0.0", "σ")
        self.r_m = Readout(self.T("mass_fit"), "—", "GeV")
        from PySide6.QtWidgets import QGridLayout
        g = QGridLayout()
        g.setSpacing(8)
        for i, r in enumerate((self.r_gg, self.r_4l, self.r_c, self.r_all)):
            g.addWidget(r, i // 2, i % 2)
        g.addWidget(self.r_m, 2, 0, 1, 2)
        side.addLayout(g)
        self.badge = QLabel("")
        self.badge.setAlignment(Qt.AlignCenter)
        side.addWidget(self.badge)
        note = QLabel(self.T("toy_note"))
        note.setWordWrap(True)
        note.setObjectName("Small")
        side.addWidget(note)
        wrap = QWidget()
        wrap.setLayout(side)
        wrap.setFixedWidth(int(360 * self.th.scale))
        row.addWidget(wrap)
        self.body.addLayout(row, 1)
        bottom = QHBoxLayout()
        lab = QLabel(up(self.T("int_lumi")))
        lab.setObjectName("StepCount")
        bottom.addWidget(lab)
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, NSTEP)
        self.slider.valueChanged.connect(self._slide)
        bottom.addWidget(self.slider, 1)
        for ms in H.MILESTONES[:3]:
            b = QPushButton(self.T("milestone_" + ms["key"]) + f" · {ms['lumi']:g} fb⁻¹")
            b.clicked.connect(lambda _=False, L=ms["lumi"]: self.set_lumi(L))
            bottom.addWidget(b)
        self.body.addLayout(bottom)
        self.set_channel("gg")

    def counts(self, ch):
        return H.counts_at(self.data[ch], ch, self.lumi)

    def set_channel(self, ch):
        self.channel = ch
        i = self.cb_ch.findData(ch)
        if i >= 0 and self.cb_ch.currentIndex() != i:
            self.cb_ch.blockSignals(True)
            self.cb_ch.setCurrentIndex(i)
            self.cb_ch.blockSignals(False)
        self.update_all()

    def _br(self, on):
        self.show = "br" if on else "hist"
        self.anim = 0.0
        self.update_all()

    def _slide(self, v):
        self.lumi = LMAX * v / NSTEP
        self.target = self.lumi
        self.refresh()

    def set_lumi(self, L):
        self.target = L
        self.lumi = L
        self.slider.blockSignals(True)
        self.slider.setValue(int(round(L / LMAX * NSTEP)))
        self.slider.blockSignals(False)
        self.refresh()

    def apply_state(self, state, index):
        self.set_channel(state.get("channel", self.channel))
        self.btn_br.blockSignals(True)
        self.btn_br.setChecked(state.get("show") == "br")
        self.btn_br.blockSignals(False)
        self.show = "br" if state.get("show") == "br" else "hist"
        self.anim = 0.0
        self.target = float(state.get("lumi", 0.0))
        if self.target < self.lumi or index == 0:
            self.lumi = 0.0 if index == 0 else self.target
        self.refresh()

    def tick(self, dt):
        super().tick(dt)
        if self.anim < 1:
            self.anim = min(1.0, self.anim + dt * 1.5)
            self.spec.update()
        if self.lumi < self.target - 1e-9:
            rate = max(0.6, (self.target - self.lumi) * 0.8)
            self.lumi = min(self.target, self.lumi + dt * rate)
            self.slider.blockSignals(True)
            self.slider.setValue(int(round(self.lumi / LMAX * NSTEP)))
            self.slider.blockSignals(False)
            self.refresh()
        elif self.playing and self.step == len(self.steps()) - 1 and self.lumi < LMAX:
            self.target = LMAX

    def refresh(self):
        L = self.lumi
        zg = H.significance("gg", self.counts("gg"), L) if L > 0 else 0.0
        z4 = H.significance("4l", self.counts("4l"), L) if L > 0 else 0.0
        zc = H.combined(zg, z4)
        zall = H.combined_all([H.significance(ch, self.counts(ch), L) for ch in H.ORDER]) if L > 0 else 0.0
        self.r_gg.set(f"{zg:.1f}" if zg < 9.95 else f"{zg:.0f}")
        self.r_4l.set(f"{z4:.1f}" if z4 < 9.95 else f"{z4:.0f}")
        self.r_c.set(f"{zc:.1f}" if zc < 9.95 else f"{zc:.0f}")
        self.r_all.set(f"{zall:.1f}" if zall < 9.95 else f"{zall:.0f}")
        key = int(round(L / LMAX * NSTEP))
        if key != self._mass_cache:
            self._mass_cache = key
            if L >= 3.0:
                fg = H.fit_mass("gg", self.counts("gg"), L, step=0.1)
                f4 = H.fit_mass("4l", self.counts("4l"), L, step=0.1)
                curve = [(a[0], a[1] + b[1]) for a, b in zip(fg[4], f4[4])]
                best = min(curve, key=lambda r: r[1])
                i0 = curve.index(best)
                lo = next((curve[i][0] for i in range(i0, -1, -1) if curve[i][1] > best[1] + 1), curve[0][0])
                hi = next((curve[i][0] for i in range(i0, len(curve)) if curve[i][1] > best[1] + 1), curve[-1][0])
                err = (hi - lo) / 2
                self.r_m.set(f"{best[0]:.2f} ± {err:.2f}", "GeV  (γγ + 4ℓ)")
            else:
                self.r_m.set("—", "GeV")
        th = self.th
        if zc >= 5:
            self.badge.setText(f"{self.T('discovery')} · p₀ = {H.p0(zc):.1e}")
            self.badge.setStyleSheet(f"background: {th.p['good']}; color: {th.p['bg']}; border-radius: 8px; "
                                     "padding: 8px; font-family: 'JetBrains Mono'; font-weight: 700;")
        elif zc >= 3:
            self.badge.setText(f"{self.T('evidence')} · p₀ = {H.p0(zc):.1e}")
            self.badge.setStyleSheet(f"background: {th.p['warn']}; color: {th.p['bg']}; border-radius: 8px; "
                                     "padding: 8px; font-family: 'JetBrains Mono'; font-weight: 700;")
        else:
            self.badge.setText("")
            self.badge.setStyleSheet("")
        self.update_all()
