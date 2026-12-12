"""Module 01 — the Standard Model table, the mass ladder and antimatter."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QFont, QPainterPath, QPen, QColor
from PySide6.QtWidgets import QPushButton

from ...core import particles as P
from ..widgets import Canvas
from ...core.i18n import up
from .base import Page

KIND_COLOR = {"quark": "quark", "lepton": "lepton", "gauge": "gauge", "scalar": "scalar",
              "meson": "hadron", "baryon": "hadron"}

ANTI_SYM = {"u": "ū", "c": "c̄", "t": "t̄", "d": "d̄", "s": "s̄", "b": "b̄", "e-": "e⁺", "mu-": "μ⁺",
            "tau-": "τ⁺", "nu_e": "ν̄ₑ", "nu_mu": "ν̄_μ", "nu_tau": "ν̄_τ", "W+": "W⁻",
            "g": "g", "gamma": "γ", "Z": "Z⁰", "H": "H"}
STRIP = ["p", "n", "pi+", "pi0", "K+", "K0S", "eta", "rho0", "phi", "Jpsi", "D0", "B0", "Upsilon",
         "Lambda", "Delta++", "Xi-", "Omega-", "Lambda_b"]


def forces(p):
    k = p["kind"]
    out = []
    if k == "quark" or k in ("meson", "baryon") or p["key"] == "g":
        out.append("f_strong")
    if p["q3"] != 0 or p["key"] in ("W+",):
        out.append("f_em")
    if k in ("quark", "lepton", "meson", "baryon") or p["key"] in ("W+", "Z", "H"):
        out.append("f_weak")
    if p["mass"] > 0 and p["key"] not in ("g", "gamma"):
        out.append("f_higgs")
    return out


class SMCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page
        self.hover = None

    def on_hover(self, payload):
        self.hover = payload[1] if payload and payload[0] == "particle" else None
        self.update()

    def paint(self, p, w, h):
        th = self.th
        self.grid_bg(p, w, h)
        st = self.page.state
        if st.get("view") == "ladder":
            self.paint_ladder(p, w, h)
        else:
            self.paint_grid(p, w, h, st)

    # ------------------------------------------------------------------ table
    def paint_grid(self, p, w, h, st):
        th = self.th
        lang = self.ctx.lang
        group = st.get("group")
        anti = st.get("anti", False)
        strip_h = 92
        top = 34
        left = 96
        avail_w = w - left - 30
        avail_h = h - top - strip_h - 30
        gap = 12
        cw = min((avail_w - 4 * gap - 18) / 5, (avail_h - 3 * gap) / 4 * 0.92)
        ch = cw * 1.08
        x0 = left + (avail_w - (5 * cw + 4 * gap + 18)) / 2
        y0 = top + (avail_h - (4 * ch + 3 * gap)) / 2
        t = self.page.anim
        # labels: generations
        for g in range(3):
            cx = x0 + g * (cw + gap) + cw / 2
            hi = group == "generation"
            self.text(p, cx, y0 - 22, self.page.T("gen_label", n=g + 1), 8.5,
                      "accent" if hi else "muted", QFont.DemiBold, "mono", Qt.AlignHCenter)
        bx = x0 + 3 * (cw + gap) + 18
        self.text(p, bx + cw / 2, y0 - 22, self.page.T("bosons"), 8.5, "muted", QFont.DemiBold, "mono",
                  Qt.AlignHCenter)
        # side bands
        for r, (label, kind) in enumerate([("band_quarks", "quark"), ("band_leptons", "lepton")]):
            yy = y0 + r * 2 * (ch + gap)
            hh = 2 * ch + gap
            p.setPen(Qt.NoPen)
            col = th.c(kind, 0.85 if group in (kind, None) else 0.25)
            p.setBrush(col)
            p.drawRoundedRect(QRectF(x0 - 22, yy, 4, hh), 2, 2)
            p.save()
            p.translate(x0 - 34, yy + hh / 2)
            p.rotate(-90)
            self.text(p, 0, 0, self.page.T(label), 8.5, kind, QFont.DemiBold, "mono",
                      Qt.AlignHCenter | Qt.AlignVCenter)
            p.restore()
        # generation highlight
        if group == "generation":
            pulse = 0.5 + 0.5 * math.sin(self.page.t * 3)
            for g in range(3):
                r = QRectF(x0 + g * (cw + gap) - 5, y0 - 5, cw + 10, 4 * ch + 3 * gap + 10)
                p.setBrush(Qt.NoBrush)
                p.setPen(QPen(th.c("accent", 0.35 + 0.35 * pulse), 1.6, Qt.DashLine))
                p.drawRoundedRect(r, 12, 12)
        sm = P.standard_model()
        for i, part in enumerate(sm):
            row, col = divmod(i, 5) if i < 5 else (None, None)
            if i < 5:
                row, col = 0, i
            else:
                j = i - 5
                row, col = 1 + j // 4, j % 4
            x = x0 + col * (cw + gap) + (18 if col >= 3 else 0)
            y = y0 + row * (ch + gap)
            if col == 4:
                x = x0 + 4 * (cw + gap) + 18
            rect = QRectF(x, y, cw, ch)
            kind = part["kind"]
            active = (group is None or group == "generation" or group == kind or
                      (group == "gauge" and kind == "gauge"))
            appear = max(0.0, min(1.0, t * 3 - i * 0.06))
            self.card(p, rect, part, anti, active, appear)
            self.add_hit(rect, ("particle", part["key"]),
                         f"{part['name'][lang]} — {P.mass_text(part['mass'])}")
        # hadron strip
        sy = h - strip_h + 8
        self.text(p, left, sy - 4, up(self.page.T("hadrons_strip")), 8.5, "hadron", QFont.DemiBold,
                  "mono")
        cx = left
        cy = sy + 18
        p.setFont(th.font(10, QFont.Medium, "head"))
        for k in STRIP:
            part = P.get(k)
            label = part["sym"]
            from PySide6.QtGui import QFontMetricsF
            fm = QFontMetricsF(p.font())
            ww = fm.horizontalAdvance(label) + 26
            if cx + ww > w - 20:
                cx = left
                cy += 34
            r = QRectF(cx, cy, ww, 28)
            hov = self.hover == k
            p.setBrush(th.c("hadron", 0.16 if hov else 0.07))
            p.setPen(QPen(th.c("hadron", 0.9 if hov else 0.45), 1))
            p.drawRoundedRect(r, 14, 14)
            self.sym(p, r.center().x(), r.center().y(), label, 10, "text")
            self.add_hit(r, ("particle", k), f"{part['name'][lang]} — {part.get('quarks', '')}")
            cx += ww + 8

    def card(self, p, r, part, anti, active, appear):
        th = self.th
        lang = self.ctx.lang
        kind = part["kind"]
        col = th.c(KIND_COLOR[kind])
        alpha = (1.0 if active else 0.28) * appear
        p.save()
        p.setOpacity(alpha)
        hov = self.hover == part["key"]
        dy = -3 if hov else 0
        r = r.translated(0, dy)
        p.setPen(QPen(col if hov else th.c("line"), 1.2 if hov else 1))
        bg = th.c("panel")
        p.setBrush(bg)
        p.drawRoundedRect(r, 10, 10)
        # colour wash at the top
        wash = QColor(col)
        wash.setAlphaF(0.13 if not hov else 0.22)
        path = QPainterPath()
        path.addRoundedRect(r, 10, 10)
        p.setClipPath(path)
        p.fillRect(QRectF(r.left(), r.top(), r.width(), r.height() * 0.42), wash)
        p.fillRect(QRectF(r.left(), r.top(), r.width(), 3), col)
        p.setClipping(False)
        s = r.width() / 120.0
        # mass (top-left), charge (top-right), spin
        q3 = -part["q3"] if anti else part["q3"]
        m = part["mass"]
        mtxt = P.mass_text(m) if m > 0 else ("< 0.8 eV" if part["kind"] == "lepton" else "0")
        self.text(p, r.left() + 9 * s, r.top() + 8 * s, mtxt, 7.6 * min(1.15, s), "muted",
                  QFont.Medium, "mono")
        self.text(p, r.right() - 9 * s, r.top() + 8 * s, P.charge_text(q3), 8 * min(1.15, s),
                  "text", QFont.DemiBold, "mono", Qt.AlignRight)
        self.text(p, r.right() - 9 * s, r.top() + 23 * s, "s=" + part["spin"], 7.2 * min(1.15, s),
                  "muted", QFont.Normal, "mono", Qt.AlignRight)
        sym = ANTI_SYM.get(part["key"], part["sym"]) if anti else part["sym"]
        self.sym(p, r.center().x(), r.center().y() + 4 * s, sym, 26 * min(1.2, s), "text")
        name = part["name"][lang]
        if anti:
            name = ("karşıt " if lang == "tr" else "anti-") + name if part["key"] not in (
                "g", "gamma", "Z", "H") else name
        self.text(p, r.center().x(), r.bottom() - 18 * s, name, 7.8 * min(1.15, s), "muted",
                  QFont.Normal, "ui", Qt.AlignHCenter | Qt.AlignVCenter, w=r.width() - 8)
        p.restore()

    # ------------------------------------------------------------------ ladder
    def paint_ladder(self, p, w, h):
        th = self.th
        lang = self.ctx.lang
        left, right = 110, w - 50
        axis_y = h * 0.62
        lo, hi = -10.0, 3.0   # log10 GeV
        X = lambda lg: left + (lg - lo) / (hi - lo) * (right - left)
        p.setPen(QPen(th.c("line"), 1.4))
        p.drawLine(QPointF(left, axis_y), QPointF(right, axis_y))
        units = {-9: "1 eV", -6: "1 keV", -3: "1 MeV", 0: "1 GeV", 3: "1 TeV"}
        for e in range(-10, 4):
            x = X(e)
            p.setPen(QPen(th.c("line"), 1))
            p.drawLine(QPointF(x, axis_y - 4), QPointF(x, axis_y + 4))
            lab = units.get(e, f"10{str(e).translate(str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))}")
            self.text(p, x, axis_y + 10, lab, 8, "accent" if e in units else "muted", QFont.Normal,
                      "mono", Qt.AlignHCenter)
        # neutrino zone
        x_nu = X(math.log10(0.8e-9))
        p.setPen(Qt.NoPen)
        p.setBrush(th.c("lepton", 0.12))
        p.drawRect(QRectF(left, axis_y - 160, x_nu - left, 160))
        self.text(p, (left + x_nu) / 2, axis_y - 170, "ν " + self.page.T("nu_mass_note"), 8.5, "lepton",
                  QFont.DemiBold, "mono", Qt.AlignHCenter)
        # massless
        self.text(p, left - 80, axis_y - 70, "γ  g", 18, "gauge", QFont.DemiBold, "head")
        self.text(p, left - 80, axis_y - 42, self.page.T("massless"), 8, "muted")
        items = [q for q in P.standard_model() if q["mass"] > 0]
        items.sort(key=lambda q: q["mass"])
        lanes = [-1e9] * 7
        t = self.page.anim
        for i, part in enumerate(items):
            lg = math.log10(part["mass"])
            x = X(lg)
            lane = 0
            while lane < len(lanes) - 1 and x - lanes[lane] < 78:
                lane += 1
            lanes[lane] = x
            yy = axis_y - 40 - lane * 44
            col = th.c(KIND_COLOR[part["kind"]])
            a = max(0.0, min(1.0, t * 2.5 - i * 0.08))
            p.save()
            p.setOpacity(a)
            p.setPen(QPen(col, 1, Qt.DotLine))
            p.drawLine(QPointF(x, axis_y), QPointF(x, yy + 10))
            p.setPen(Qt.NoPen)
            p.setBrush(col)
            p.drawEllipse(QPointF(x, axis_y), 4.5, 4.5)
            r = self.sym(p, x, yy - 6, part["sym"], 13, col, Qt.AlignHCenter)
            self.text(p, x, yy + 12, P.mass_text(part["mass"]), 7.5, "muted", QFont.Normal, "mono",
                      Qt.AlignHCenter)
            p.restore()
            self.add_hit(r.adjusted(-6, -4, 6, 18), ("particle", part["key"]), part["name"][lang])
        # scale caption
        span = math.log10(172.57 / 0.00051099895)
        self.text(p, left, h - 40,
                  ("elektron → top: " if lang == "tr" else "electron → top: ") +
                  f"×{172.57 / 0.00051099895:,.0f}".replace(",", " ") +
                  (f"  ({span:.1f} mertebe)" if lang == "tr" else f"  ({span:.1f} orders of magnitude)"),
                  10, "muted", QFont.Normal, "mono")


class SMPage(Page):
    key = "sm"

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        self.state = {"group": None, "view": "grid"}
        self.anim = 1.0
        self.btn_grid = self.tool_button(self.T("view_grid"))
        self.btn_ladder = self.tool_button(self.T("view_ladder"))
        self.btn_anti = self.tool_button(self.T("show_anti"))
        self.btn_grid.clicked.connect(lambda: self._view("grid"))
        self.btn_ladder.clicked.connect(lambda: self._view("ladder"))
        self.btn_anti.toggled.connect(self._anti)
        self.canvas = SMCanvas(self)
        self.canvas.clicked.connect(self._click)
        self.body.addWidget(self.canvas, 1)
        self._sync()

    def _view(self, v):
        self.state["view"] = v
        self.anim = 0.0
        self._sync()

    def _anti(self, on):
        self.state["anti"] = on
        self._sync()

    def _sync(self):
        self.btn_grid.setChecked(self.state.get("view") != "ladder")
        self.btn_ladder.setChecked(self.state.get("view") == "ladder")
        self.btn_anti.blockSignals(True)
        self.btn_anti.setChecked(bool(self.state.get("anti")))
        self.btn_anti.blockSignals(False)
        self.canvas.update()

    def apply_state(self, state, index):
        self.state = state
        self.anim = 0.0
        self._sync()

    def tick(self, dt):
        super().tick(dt)
        if self.anim < 1.0 or self.state.get("group") == "generation":
            self.anim = min(1.0, self.anim + dt * 1.2)
            self.canvas.update()

    def _click(self, payload):
        if payload[0] == "particle":
            self.ctx.show_particle(payload[1])
