"""Module 03 — CERN's accelerator complex: one proton's journey from a hydrogen bottle to 6.8 TeV."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QPainterPath, QPen, QRadialGradient
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from ...core import accel, particles as P
from ..widgets import Canvas, Readout, fmt_sci
from ...core.i18n import up
from .base import Page

# schematic layout in box units (x 0..1.6, y 0..1)
LHC_C, LHC_R = (1.10, 0.43), 0.35
SPS_C, SPS_R = (0.52, 0.67), 0.17
PS_C, PS_R = (0.21, 0.60), 0.075
PSB_C, PSB_R = (0.12, 0.84), 0.035
LINAC = [(0.015, 0.985), (0.088, 0.87)]
EXP_ANGLE = {"atlas": 100.0, "alice": 196.0, "cms": 285.0, "lhcb": 48.0}
OTHERS = [("isolde", "m_isolde", (0.05, 0.70)), ("antimatter_factory", "m_ad", (0.32, 0.88)),
          ("ps", "m_ntof", (0.08, 0.52)), ("sps", "m_north", (0.52, 0.95)), ("sps", "m_awake", (0.80, 0.92))]
LINAC3 = [(0.47, 0.33), (0.385, 0.43)]
LEIR_C, LEIR_R = (0.345, 0.47), 0.035
ION_SEGMENTS = [("linac3", 0.0, 0.12), ("leir", 0.12, 0.28), ("ps", 0.28, 0.44), ("sps", 0.44, 0.62),
                ("ti2", 0.62, 0.72), ("lhc", 0.72, 1.0)]
SEGMENTS = [("source", 0.0, 0.02), ("linac4", 0.02, 0.12), ("psb", 0.12, 0.28), ("ps", 0.28, 0.44),
            ("sps", 0.44, 0.62), ("ti2", 0.62, 0.72), ("lhc", 0.72, 1.0)]
TIMELINE = [(1954, "CERN"), (1959, "PS"), (1971, "ISR"), (1976, "SPS"), (1983, "W, Z"), (1989, "LEP · WWW"),
            (2008, "LHC"), (2012, "Higgs"), (2015, "13 TeV"), (2022, "13.6 TeV"), (2026, "LS3"),
            (2030, "HL-LHC")]


def _ring_pt(c, r, ang):
    return (c[0] + r * math.cos(ang), c[1] + r * math.sin(ang))


ALICE_ANG = math.radians(EXP_ANGLE["alice"])
SPS_EXIT = math.radians(200.0)


def path_point(pos, spin):
    """Point (box units) and machine key for a position 0..1 along the proton's journey."""
    for key, a, b in SEGMENTS:
        if pos <= b or key == "lhc":
            f = 0.0 if b == a else max(0.0, min(1.0, (pos - a) / (b - a)))
            if key == "source":
                return LINAC[0], key
            if key == "linac4":
                (x0, y0), (x1, y1) = LINAC
                return (x0 + (x1 - x0) * f, y0 + (y1 - y0) * f), key
            if key == "psb":
                return _ring_pt(PSB_C, PSB_R, -2.2 + f * 4 * math.pi), key
            if key == "ps":
                return _ring_pt(PS_C, PS_R, 1.2 + f * 4 * math.pi), key
            if key == "sps":
                return _ring_pt(SPS_C, SPS_R, math.pi + f * 3 * math.pi), key
            if key == "ti2":
                a0 = _ring_pt(SPS_C, SPS_R, 0.0)
                a1 = _ring_pt(LHC_C, LHC_R, ALICE_ANG)
                return (a0[0] + (a1[0] - a0[0]) * f, a0[1] + (a1[1] - a0[1]) * f), key
            return _ring_pt(LHC_C, LHC_R, ALICE_ANG - spin), key
    return LINAC[0], "source"


def path_point_ion(pos, spin):
    """Point and machine for lead ions: Linac3 -> LEIR -> PS -> SPS -> LHC."""
    for key, a, b in ION_SEGMENTS:
        if pos <= b or key == "lhc":
            f = 0.0 if b == a else max(0.0, min(1.0, (pos - a) / (b - a)))
            if key == "linac3":
                (x0, y0), (x1, y1) = LINAC3
                return (x0 + (x1 - x0) * f, y0 + (y1 - y0) * f), key
            if key == "leir":
                return _ring_pt(LEIR_C, LEIR_R, 0.5 + f * 4 * math.pi), key
            if key in ("ps", "sps", "ti2", "lhc"):
                return path_point(pos, spin)
    return LINAC3[0], "linac3"


class ComplexCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page

    def paint(self, p, w, h):
        th = self.th
        self.grid_bg(p, w, h)
        s = min((w - 40) / 1.62, (h - 30) / 1.04)
        ox = (w - 1.6 * s) / 2
        oy = 12
        M = lambda x, y: QPointF(ox + x * s, oy + y * s)
        focus = self.page.state.get("focus")
        lang = self.ctx.lang

        def ring(c, r, key, label, color, width):
            on = focus in (None, key) or (focus == "others")
            col = th.c(color, 1.0 if on else 0.35)
            p.setBrush(Qt.NoBrush)
            p.setPen(QPen(col, width))
            p.drawEllipse(M(*c), r * s, r * s)
            path = QPainterPath()
            path.addEllipse(M(*c), r * s + 7, r * s + 7)
            inner = QPainterPath()
            inner.addEllipse(M(*c), max(1, r * s - 7), max(1, r * s - 7))
            self.add_hit(path.subtracted(inner), ("concept", key), label)
            return col

        # LHC tunnel: double line (two beams)
        on = focus in (None, "lhc")
        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(th.c("accent", 0.95 if on else 0.35), 3.2))
        p.drawEllipse(M(*LHC_C), LHC_R * s, LHC_R * s)
        p.setPen(QPen(th.c("accent2", 0.7 if on else 0.25), 1.2))
        p.drawEllipse(M(*LHC_C), LHC_R * s - 6, LHC_R * s - 6)
        path = QPainterPath()
        path.addEllipse(M(*LHC_C), LHC_R * s + 9, LHC_R * s + 9)
        inner = QPainterPath()
        inner.addEllipse(M(*LHC_C), LHC_R * s - 12, LHC_R * s - 12)
        self.add_hit(path.subtracted(inner), ("concept", "lhc"), "LHC · 26.7 km")
        self.text(p, M(*LHC_C).x(), M(*LHC_C).y() - 16, "LHC", 26, "accent", QFont.DemiBold, "head",
                  Qt.AlignHCenter | Qt.AlignVCenter)
        self.text(p, M(*LHC_C).x(), M(*LHC_C).y() + 16, "26.7 km · 6.8 TeV", 9.5, "muted", QFont.Normal,
                  "mono", Qt.AlignHCenter | Qt.AlignVCenter)
        # transfer lines TI2 (to Point 2) and TI8 (to Point 8)
        for ang_exp, a_sps in ((ALICE_ANG, 0.0), (math.radians(EXP_ANGLE["lhcb"] + 18), -0.5)):
            a0 = M(*_ring_pt(SPS_C, SPS_R, a_sps))
            a1 = M(*_ring_pt(LHC_C, LHC_R, ang_exp))
            pp = QPainterPath(a0)
            mid = QPointF((a0.x() + a1.x()) / 2, max(a0.y(), a1.y()) + 0.03 * s)
            pp.quadTo(mid, a1)
            p.setPen(QPen(th.c("muted", 0.7), 1.3, Qt.DashLine))
            p.drawPath(pp)
        self.text(p, M(0.74, 0.74).x(), M(0.74, 0.74).y(), "TI 2 · TI 8", 8, "muted", QFont.Normal, "mono")
        ring(SPS_C, SPS_R, "sps", "SPS · 6.9 km · 450 GeV", "accent2", 2.4)
        self.text(p, M(*SPS_C).x(), M(*SPS_C).y(), "SPS", 15, "accent2", QFont.DemiBold, "head",
                  Qt.AlignHCenter | Qt.AlignVCenter)
        ring(PS_C, PS_R, "ps", "PS · 628 m · 26 GeV", "lepton", 2.0)
        self.text(p, M(*PS_C).x(), M(*PS_C).y(), "PS", 11, "lepton", QFont.DemiBold, "head",
                  Qt.AlignHCenter | Qt.AlignVCenter)
        ring(PSB_C, PSB_R, "psb", "PS Booster · 157 m · 2 GeV", "quark", 1.8)
        self.text(p, M(*PSB_C).x() + PSB_R * s + 6, M(*PSB_C).y(), "PSB", 9, "quark", QFont.DemiBold, "mono",
                  Qt.AlignLeft | Qt.AlignVCenter)
        # Linac3 and LEIR (lead ions)
        ions = self.page.ions
        p.setPen(QPen(th.c("scalar", 0.95 if ions else 0.35), 2.6, Qt.SolidLine, Qt.RoundCap))
        p.drawLine(M(*LINAC3[0]), M(*LINAC3[1]))
        self.text(p, M(*LINAC3[0]).x() + 6, M(*LINAC3[0]).y() - 8, "Linac3", 8.5, "scalar", QFont.DemiBold, "mono")
        self.add_hit(QRectF(M(*LINAC3[1]).x() - 6, M(*LINAC3[0]).y() - 6,
                            M(*LINAC3[0]).x() - M(*LINAC3[1]).x() + 12, M(*LINAC3[1]).y() - M(*LINAC3[0]).y() + 12),
                     ("concept", "linac3"), "Linac3")
        p.setPen(QPen(th.c("scalar", 0.95 if ions else 0.35), 1.8))
        p.setBrush(Qt.NoBrush)
        p.drawEllipse(M(*LEIR_C), LEIR_R * s, LEIR_R * s)
        self.text(p, M(*LEIR_C).x() - LEIR_R * s - 6, M(*LEIR_C).y(), "LEIR", 8.5, "scalar", QFont.DemiBold, "mono",
                  Qt.AlignRight | Qt.AlignVCenter)
        self.add_hit(QRectF(M(*LEIR_C).x() - LEIR_R * s - 8, M(*LEIR_C).y() - LEIR_R * s - 8,
                            2 * LEIR_R * s + 16, 2 * LEIR_R * s + 16), ("concept", "leir"), "LEIR")
        # Linac4
        on = focus in (None, "linac4", "source")
        p.setPen(QPen(th.c("good", 1.0 if on else 0.35), 3.0, Qt.SolidLine, Qt.RoundCap))
        p.drawLine(M(*LINAC[0]), M(*LINAC[1]))
        r = QRectF(M(*LINAC[0]).x() - 8, M(*LINAC[1]).y() - 8,
                   M(*LINAC[1]).x() - M(*LINAC[0]).x() + 16, M(*LINAC[0]).y() - M(*LINAC[1]).y() + 16)
        self.add_hit(r, ("concept", "linac4"), "Linac4 · 86 m · 160 MeV")
        self.text(p, M(*LINAC[0]).x() + 6, M(*LINAC[0]).y() - 34, "Linac4", 9, "good", QFont.DemiBold, "mono")
        # hydrogen bottle
        b = M(*LINAC[0])
        p.setPen(QPen(th.c("text", 0.8), 1.2))
        p.setBrush(th.c("panel2"))
        p.drawRoundedRect(QRectF(b.x() - 9, b.y() - 4, 12, 22), 4, 4)
        self.add_hit(QRectF(b.x() - 12, b.y() - 6, 18, 28), ("concept", "proton"), "H₂")
        # experiments
        for key, ang in EXP_ANGLE.items():
            a = math.radians(ang)
            c = M(*_ring_pt(LHC_C, LHC_R, a))
            collide = self.page.state.get("collide")
            pulse = (0.5 + 0.5 * math.sin(self.page.t * 6 + ang)) if collide else 0.0
            rad = 9 + 5 * pulse
            p.setBrush(th.c("scalar", 0.9))
            p.setPen(QPen(th.c("bg"), 2))
            p.drawEllipse(c, rad, rad)
            out = M(*_ring_pt(LHC_C, LHC_R + 0.1, a))
            name = key.upper() if key != "lhcb" else "LHCb"
            pt = {"atlas": 1, "alice": 2, "cms": 5, "lhcb": 8}[key]
            self.text(p, out.x(), out.y(), name, 12, "text", QFont.DemiBold, "head",
                      Qt.AlignHCenter | Qt.AlignVCenter)
            self.text(p, out.x(), out.y() + 15, f"Point {pt}", 7.5, "muted", QFont.Normal, "mono",
                      Qt.AlignHCenter | Qt.AlignVCenter)
            self.add_hit(QRectF(c.x() - 16, c.y() - 16, 32, 32), ("concept", key), name)
            self.add_hit(QRectF(out.x() - 34, out.y() - 12, 68, 32), ("concept", key), name)
        # other facilities
        for ckey, lkey, (x, y) in OTHERS:
            on = focus in (None, "others")
            c = M(x, y)
            p.setPen(QPen(th.c("hadron", 0.9 if on else 0.3), 1))
            p.setBrush(th.c("hadron", 0.15 if on else 0.05))
            r = self.text(p, c.x(), c.y(), self.page.T(lkey), 8.5, th.c("hadron", 1.0 if on else 0.4),
                          QFont.Medium, "mono", Qt.AlignHCenter | Qt.AlignVCenter)
            p.setBrush(Qt.NoBrush)
            p.setPen(QPen(th.c("hadron", 0.6 if on else 0.2), 1))
            p.drawRoundedRect(r.adjusted(-6, -2, 6, 2), 8, 8)
            self.add_hit(r.adjusted(-6, -2, 6, 2), ("concept", ckey), self.page.T(lkey))
        # the proton and its trail
        pos = self.page.pos
        pf = path_point_ion if self.page.ions else path_point
        for k in range(14, -1, -1):
            pp_, _ = pf(max(0.0, pos - k * 0.004), self.page.spin - k * 0.05)
            c = M(*pp_)
            a = 1.0 - k / 15
            p.setPen(Qt.NoPen)
            p.setBrush(th.c("warn", 0.6 * a))
            p.drawEllipse(c, 2 + 3 * a, 2 + 3 * a)
        pp_, _ = pf(pos, self.page.spin)
        c = M(*pp_)
        g = QRadialGradient(c, 18)
        g.setColorAt(0, th.c("warn", 0.9))
        g.setColorAt(1, th.c("warn", 0.0))
        p.setBrush(g)
        p.drawEllipse(c, 18, 18)
        p.setBrush(th.c("text"))
        p.drawEllipse(c, 4, 4)
        # ramp inset
        if self.page.state.get("ramp"):
            self.paint_ramp(p, QRectF(w - 300, h - 170, 280, 150))
        if self.page.state.get("timeline"):
            self.paint_timeline(p, QRectF(30, h - 92, w - 60, 80))

    def paint_ramp(self, p, r):
        th = self.th
        p.setPen(QPen(th.c("line"), 1))
        p.setBrush(th.c("panel", 0.92))
        p.drawRoundedRect(r, 10, 10)
        self.text(p, r.left() + 12, r.top() + 8, up(self.page.T("ramp_time")), 8, "muted",
                  QFont.DemiBold, "mono")
        x0, y0, x1, y1 = r.left() + 14, r.bottom() - 22, r.right() - 14, r.top() + 34
        path = QPainterPath()
        for i in range(101):
            tt = 1200.0 * i / 100
            e = accel.ramp_energy(tt)
            x = x0 + (x1 - x0) * i / 100
            y = y0 - (y0 - y1) * (e - 450) / (6800 - 450)
            path.moveTo(x, y) if i == 0 else path.lineTo(x, y)
        p.setPen(QPen(th.c("accent"), 2))
        p.setBrush(Qt.NoBrush)
        p.drawPath(path)
        tt = self.page.ramp_t
        e = accel.ramp_energy(tt)
        x = x0 + (x1 - x0) * tt / 1200
        y = y0 - (y0 - y1) * (e - 450) / (6800 - 450)
        p.setBrush(th.c("text"))
        p.drawEllipse(QPointF(x, y), 4, 4)
        self.text(p, x0, y0 + 4, "0", 7.5, "muted", QFont.Normal, "mono")
        self.text(p, x1, y0 + 4, "20 min", 7.5, "muted", QFont.Normal, "mono", Qt.AlignRight)
        self.text(p, x1, y1 - 14, f"{e:,.0f} GeV".replace(",", " "), 9, "accent", QFont.DemiBold, "mono",
                  Qt.AlignRight)

    def paint_timeline(self, p, r):
        th = self.th
        p.setPen(QPen(th.c("line"), 1))
        p.setBrush(th.c("panel", 0.94))
        p.drawRoundedRect(r, 10, 10)
        y = r.top() + 30
        x0, x1 = r.left() + 30, r.right() - 30
        X = lambda yr: x0 + (yr - 1954) / (2031 - 1954) * (x1 - x0)
        p.setPen(QPen(th.c("muted"), 1.2))
        p.drawLine(QPointF(x0, y), QPointF(x1, y))
        for i, (yr, lab) in enumerate(TIMELINE):
            x = X(yr)
            col = "accent" if yr == 2026 else ("accent2" if yr > 2026 else "text")
            p.setPen(Qt.NoPen)
            p.setBrush(th.c(col))
            p.drawEllipse(QPointF(x, y), 4, 4)
            dy = -24 if i % 2 == 0 else 10
            self.text(p, x, y + dy, str(yr), 8, "muted", QFont.Normal, "mono", Qt.AlignHCenter)
            self.text(p, x, y + dy + 13 if dy > 0 else y + dy - 13, lab, 8.5, col, QFont.DemiBold, "ui",
                      Qt.AlignHCenter)


class ComplexPage(Page):
    key = "complex"

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        self.state = {"focus": None, "pos": 0.0}
        self.pos = 0.0
        self.target = 0.0
        self.spin = 0.0
        self.ramp_t = 0.0
        self.ions = False
        self.btn_p = self.tool_button(self.T("beam_protons"))
        self.btn_i = self.tool_button(self.T("beam_ions"))
        self.btn_p.setChecked(True)
        self.btn_p.clicked.connect(lambda: self.set_ions(False))
        self.btn_i.clicked.connect(lambda: self.set_ions(True))
        self.canvas = ComplexCanvas(self)
        self.canvas.clicked.connect(lambda pl: self.ctx.show_concept(pl[1]))
        self.body.addWidget(self.canvas, 1)
        row = QHBoxLayout()
        row.setSpacing(14)
        side = QVBoxLayout()
        side.setSpacing(2)
        self.stage = QLabel("")
        self.stage.setObjectName("StepTitle")
        side.addWidget(self.stage)
        self.stage_sub = QLabel("")
        self.stage_sub.setObjectName("Muted")
        self.stage_sub.setWordWrap(True)
        side.addWidget(self.stage_sub)
        side.addStretch(1)
        wrap = QWidget()
        wrap.setLayout(side)
        wrap.setFixedWidth(int(190 * self.th.scale))
        row.addWidget(wrap)
        g = QGridLayout()
        g.setSpacing(8)
        self.r_ek = Readout(self.T("kinetic"))
        self.r_v = Readout(self.T("speed_c"))
        self.r_g = Readout(self.T("gamma"))
        self.r_p = Readout(self.T("momentum"))
        self.r_def = Readout(self.T("behind_light"), unit="m/s")
        self.r_moon = Readout(self.T("moon_race"))
        self.r_f = Readout(self.T("rev_freq"))
        self.r_b = Readout(self.T("dipole_field"), unit="T")
        for i, r in enumerate([self.r_ek, self.r_v, self.r_g, self.r_p, self.r_def, self.r_moon, self.r_f,
                               self.r_b]):
            g.addWidget(r, i // 4, i % 4)
        row.addLayout(g, 1)
        self.body.addLayout(row)
        self.rows = {r["key"]: r for r in accel.chain_table()}
        self.ion_rows = {r["key"]: r for r in accel.ion_chain_table()}
        self.update_readouts("source")

    def set_ions(self, on):
        self.ions = on
        self.btn_p.setChecked(not on)
        self.btn_i.setChecked(on)
        self.pos = 0.0
        self.canvas.update()

    def apply_state(self, state, index):
        self.state = state
        if bool(state.get("ions")) != self.ions:
            self.set_ions(bool(state.get("ions")))
        self.target = float(state.get("pos", 0.0))
        if index == 0:
            self.pos = 0.0
        self.ramp_t = 0.0

    def tick(self, dt):
        super().tick(dt)
        if self.pos < self.target:
            self.pos = min(self.target, self.pos + dt * max(0.05, (self.target - self.pos) * 1.2))
        elif self.pos > self.target + 1e-9:
            self.pos = self.target
        if self.pos >= 0.72:
            self.spin += dt * 1.6
        if self.state.get("ramp"):
            self.ramp_t = min(1200.0, self.ramp_t + dt * 120.0)
        _, key = (path_point_ion if self.ions else path_point)(self.pos, self.spin)
        if key == "ti2":
            key = "sps"
        if self.ions:
            self.update_ion_readouts(key)
        else:
            self.update_readouts(key)
        self.canvas.update()

    def update_readouts(self, key):
        lang = self.lang
        row = dict(self.rows[key])
        if key == "lhc":
            e = accel.ramp_energy(self.ramp_t) if self.state.get("ramp") else (
                6800.0 if self.state.get("collide") or self.state.get("timeline") or self.state.get("focus") == "others"
                else 450.0)
            ek = e - accel.M_P
            row.update({"ek": ek, "gamma": accel.gamma(ek), "beta": accel.beta(ek), "p": accel.momentum(ek),
                        "deficit": accel.speed_deficit(ek), "moon_lag": accel.moon_race_lag(ek),
                        "frev": accel.revolution_frequency(accel.LHC["circumference"], ek),
                        "field": accel.dipole_field(accel.momentum(ek), accel.LHC["rho"])})
        names = {"source": "m_source", "linac4": "m_linac4", "psb": "m_psb", "ps": "m_ps", "sps": "m_sps",
                 "lhc": "m_lhc"}
        self.stage.setText(self.T(names[key]))
        size = row["size"]
        if size:
            kind = self.T("circumference") if row["shape"] == "ring" else self.T("length")
            sz = f"{size / 1000:.2f} km" if size >= 1000 else f"{size:.0f} m"
            self.stage_sub.setText(f"{sz} {kind} · {self.T('since')} {row['year']}")
        else:
            self.stage_sub.setText("H⁻ · 45 keV")
        self.r_ek.set(_energy(row["ek"]))
        bp = row["beta"] * 100
        self.r_v.set((f"{bp:.9f}".rstrip("0")[:11] if bp > 99.9 else f"{bp:.2f}") + " %")
        self.r_g.set(f"{row['gamma']:,.4g}".replace(",", " "))
        self.r_p.set(_energy(row["p"]) + "/c")
        self.r_def.set(fmt_sci(row["deficit"]))
        lag = row["moon_lag"]
        self.r_moon.set(P.length_text(lag) if lag < 3.9e8 else "∞")
        self.r_f.set(f"{row['frev']:,.0f}".replace(",", " ") if row["frev"] else "—", "Hz" if row["frev"] else "")
        self.r_b.set(f"{row['field']:.3f}" if row["field"] else "—")


def _ion_readouts(page, key):
    row = page.ion_rows[key]
    names = {"linac3": "Linac3", "leir": "LEIR", "ps": "PS", "sps": "SPS", "lhc": "LHC"}
    page.stage.setText(names[key] + " · Pb²⁰⁸")
    page.stage_sub.setText(f"Pb{row['q']}+ · {page.T('since')} {row['year']} · "
                           f"{row['total_tev']:.3g} TeV / {page.T('ion_word')}")
    v, u = _energy(row["ek"]).split(" ")
    page.r_ek.set(v, u + "/u")
    bp = row["beta"] * 100
    page.r_v.set((f"{bp:.9f}".rstrip("0")[:11] if bp > 99.9 else f"{bp:.2f}") + " %")
    page.r_g.set(f"{row['gamma']:,.4g}".replace(",", " "))
    v, u = _energy(row["p"]).split(" ")
    page.r_p.set(v, u + "/c")
    page.r_def.set(fmt_sci(row["deficit"]))
    page.r_moon.set(P.length_text(row["moon_lag"]) if row["moon_lag"] < 3.9e8 else "∞")
    page.r_f.set(f"{row['frev']:,.0f}".replace(",", " ") if row["frev"] else "—", "Hz" if row["frev"] else "")
    page.r_b.set(f"{row['field']:.3f}" if row["field"] else "—")


ComplexPage.update_ion_readouts = lambda self, key: _ion_readouts(self, key)


def _energy(gev):
    if gev >= 1000:
        return f"{gev / 1000:.2f} TeV"
    if gev >= 1:
        return f"{gev:.1f} GeV"
    if gev >= 1e-3:
        return f"{gev * 1000:.0f} MeV"
    return f"{gev * 1e6:.0f} keV"
