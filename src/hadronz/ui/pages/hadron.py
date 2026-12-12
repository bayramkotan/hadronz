"""Module 02 — the hadron workshop: build hadrons from quarks and see why colour must balance."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QPainterPath, QPen, QRadialGradient
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

from ...core import particles as P
from ..widgets import Canvas, Readout
from .base import Page

QUARKS = ["u", "d", "s", "c", "b", "t"]
QSYM = {"u": "u", "d": "d", "s": "s", "c": "c", "b": "b", "t": "t"}
ASYM = {"u": "ū", "d": "d̄", "s": "s̄", "c": "c̄", "b": "b̄", "t": "t̄"}
COLORS = [QColor("#FF4D5E"), QColor("#3DDC84"), QColor("#4C8DFF")]       # red, green, blue
ANTICOLORS = [QColor("#2EE6E6"), QColor("#E64DE6"), QColor("#FFD23F")]   # cyan, magenta, yellow

# sorted quark content -> (particle key or None, display symbol)
MATCH = {
    ("d", "u", "u"): ("p", "p"), ("d", "d", "u"): ("n", "n"),
    ("anti_d", "u"): ("pi+", "π⁺"), ("anti_u", "d"): (None, "π⁻"),
    ("anti_u", "u"): ("pi0", "π⁰ / η / ρ⁰"), ("anti_d", "d"): ("pi0", "π⁰ / η / ρ⁰"),
    ("anti_s", "u"): ("K+", "K⁺"), ("anti_u", "s"): (None, "K⁻"), ("anti_s", "d"): (None, "K⁰"),
    ("anti_s", "s"): ("phi", "φ"), ("anti_c", "c"): ("Jpsi", "J/ψ"), ("anti_u", "c"): ("D0", "D⁰"),
    ("anti_b", "d"): ("B0", "B⁰"), ("anti_b", "b"): ("Upsilon", "Υ"),
    ("d", "s", "u"): ("Lambda", "Λ⁰ / Σ⁰"), ("u", "u", "u"): ("Delta++", "Δ⁺⁺"),
    ("d", "s", "s"): ("Xi-", "Ξ⁻"), ("s", "s", "s"): ("Omega-", "Ω⁻"), ("b", "d", "u"): ("Lambda_b", "Λ_b⁰"),
    ("anti_d", "anti_u", "anti_u"): (None, "p̄"), ("anti_d", "anti_d", "anti_u"): (None, "n̄"),
    ("anti_c", "c", "d", "u", "u"): (None, "P_c⁺ (pentakuark)"),
    ("anti_c", "anti_u", "c", "u"): (None, "X(3872) (tetrakuark)"),
}


def quantum_numbers(qs):
    q3 = 0
    nb = 0
    S = C = B = 0
    for k in qs:
        anti = k.startswith("anti_")
        base = k[5:] if anti else k
        sgn = -1 if anti else 1
        q3 += sgn * (2 if base in ("u", "c", "t") else -1)
        nb += sgn
        if base == "s":
            S -= sgn
        if base == "c":
            C += sgn
        if base == "b":
            B -= sgn
    return {"q3": q3, "b3": nb, "S": S, "C": C, "B": B}


def colourless(qs):
    n_q = sum(1 for k in qs if not k.startswith("anti_"))
    n_a = len(qs) - n_q
    return len(qs) >= 2 and (n_q - n_a) % 3 == 0


class BagCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page

    def paint(self, p, w, h):
        th = self.th
        self.grid_bg(p, w, h)
        qs = self.page.quarks
        cx, cy = w / 2, h / 2
        R = min(w, h) * 0.34
        ok = colourless(qs)
        t = self.page.t
        # bag
        bag = QRectF(cx - R * 1.15, cy - R * 1.15, R * 2.3, R * 2.3)
        g = QRadialGradient(QPointF(cx, cy), R * 1.2)
        base = th.c("hadron" if ok else "bad")
        c0 = QColor(base)
        c0.setAlphaF(0.16)
        c1 = QColor(base)
        c1.setAlphaF(0.02)
        g.setColorAt(0, c0)
        g.setColorAt(1, c1)
        p.setBrush(g)
        wob = 4 * math.sin(t * 2.0)
        p.setPen(QPen(th.c("hadron" if ok else "bad", 0.6), 1.5, Qt.DashLine))
        p.drawEllipse(bag.adjusted(-wob, wob, wob, -wob))
        if not qs:
            self.text(p, cx, cy, self.page.T("need_more"), 12, "muted", QFont.Normal, "ui",
                      Qt.AlignHCenter | Qt.AlignVCenter)
            return
        n = len(qs)
        pos = []
        for i in range(n):
            a = -math.pi / 2 + 2 * math.pi * i / n + 0.25 * math.sin(t * 0.7)
            rr = R * (0.55 if n > 1 else 0.0) * (1 + 0.06 * math.sin(t * 3 + i))
            pos.append(QPointF(cx + rr * math.cos(a), cy + rr * math.sin(a)))
        # gluon springs between every pair
        for i in range(n):
            for j in range(i + 1, n):
                self.spring(p, pos[i], pos[j], t, th.c("gauge", 0.55))
        # colours rotate (gluon exchange) but the total stays white
        shift = int(t * 0.8) % 3
        qi = ai = 0
        for i, k in enumerate(qs):
            anti = k.startswith("anti_")
            base = k[5:] if anti else k
            if anti:
                col = ANTICOLORS[(ai + shift) % 3] if ok else ANTICOLORS[ai % 3]
                ai += 1
            else:
                col = COLORS[(qi + shift) % 3] if ok else COLORS[qi % 3]
                qi += 1
            r = R * 0.2
            gg = QRadialGradient(pos[i] - QPointF(r * 0.3, r * 0.3), r * 1.3)
            gg.setColorAt(0, col.lighter(140))
            gg.setColorAt(1, col.darker(160))
            p.setBrush(gg)
            p.setPen(QPen(th.c("bg"), 2))
            p.drawEllipse(pos[i], r, r)
            self.sym(p, pos[i].x(), pos[i].y(), ASYM[base] if anti else QSYM[base], r * 0.55, QColor("#0B0B0B"))
            self.add_hit(QRectF(pos[i].x() - r, pos[i].y() - r, 2 * r, 2 * r), ("concept", "color_charge"))
        lab = self.page.T("colour_ok") if ok else (self.page.T("colour_bad") if len(qs) >= 2
                                                     else self.page.T("need_more"))
        self.text(p, cx, bag.bottom() + 18, lab, 11, "good" if ok else "bad", QFont.DemiBold, "ui",
                  Qt.AlignHCenter)

    def spring(self, p, a, b, t, col):
        path = QPainterPath(a)
        dx, dy = b.x() - a.x(), b.y() - a.y()
        L = math.hypot(dx, dy)
        if L < 1:
            return
        nx, ny = -dy / L, dx / L
        steps = 60
        loops = max(4, int(L / 14))
        for i in range(1, steps + 1):
            f = i / steps
            off = 6 * math.sin(f * loops * 2 * math.pi + t * 6)
            path.lineTo(a.x() + dx * f + nx * off, a.y() + dy * f + ny * off)
        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(col, 1.6))
        p.drawPath(path)


class HadronPage(Page):
    key = "hadron"

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        self.quarks = []
        row = QHBoxLayout()
        row.setSpacing(16)
        self.canvas = BagCanvas(self)
        self.canvas.clicked.connect(lambda pl: self.ctx.show_concept(pl[1]))
        row.addWidget(self.canvas, 3)
        side = QVBoxLayout()
        side.setSpacing(8)
        self.r_match = Readout(self.T("match"), "—")
        self.r_charge = Readout(self.T("charge"), "0", "e")
        self.r_b = Readout(self.T("baryon_number"), "0")
        self.r_s = Readout(self.T("strangeness"), "0")
        self.r_m = Readout(self.T("hadron_mass"), "—")
        self.r_q = Readout(self.T("binding_mass"), "—")
        grid = QGridLayout()
        grid.setSpacing(8)
        grid.addWidget(self.r_match, 0, 0, 1, 2)
        grid.addWidget(self.r_charge, 1, 0)
        grid.addWidget(self.r_b, 1, 1)
        grid.addWidget(self.r_s, 2, 0)
        self.r_cb = Readout(self.T("charmness") + " / " + self.T("bottomness"), "0 / 0")
        grid.addWidget(self.r_cb, 2, 1)
        grid.addWidget(self.r_m, 3, 0)
        grid.addWidget(self.r_q, 3, 1)
        side.addLayout(grid)
        self.note = QLabel("")
        self.note.setWordWrap(True)
        self.note.setObjectName("Muted")
        side.addWidget(self.note)
        self.detail = QPushButton("")
        self.detail.clicked.connect(self._detail)
        side.addWidget(self.detail)
        side.addStretch(1)
        wrap = QWidget()
        wrap.setLayout(side)
        wrap.setMaximumWidth(420)
        row.addWidget(wrap, 2)
        self.body.addLayout(row, 1)
        # keyboard of quarks
        kb = QGridLayout()
        kb.setHorizontalSpacing(6)
        kb.setVerticalSpacing(6)
        l1 = QLabel(self.T("add_quark"))
        l1.setObjectName("StepCount")
        l2 = QLabel(self.T("add_antiquark"))
        l2.setObjectName("StepCount")
        kb.addWidget(l1, 0, 0)
        kb.addWidget(l2, 1, 0)
        for i, q in enumerate(QUARKS):
            b = QPushButton(QSYM[q])
            b.setMinimumWidth(52)
            b.setToolTip(P.get(q)["name"][self.lang])
            b.clicked.connect(lambda _=False, k=q: self.add(k))
            kb.addWidget(b, 0, i + 1)
            a = QPushButton(ASYM[q])
            a.setMinimumWidth(52)
            a.clicked.connect(lambda _=False, k="anti_" + q: self.add(k))
            kb.addWidget(a, 1, i + 1)
        u = QPushButton(self.T("undo"))
        u.clicked.connect(self.undo)
        c = QPushButton(self.T("clear"))
        c.clicked.connect(self.clear)
        kb.addWidget(u, 0, 8)
        kb.addWidget(c, 1, 8)
        kb.setColumnStretch(7, 1)
        self.body.addLayout(kb)
        self.refresh()

    def add(self, k):
        if len(self.quarks) < 5:
            self.quarks.append(k)
            self.refresh()

    def undo(self):
        if self.quarks:
            self.quarks.pop()
            self.refresh()

    def clear(self):
        self.quarks = []
        self.refresh()

    def apply_state(self, state, index):
        self.quarks = list(state.get("quarks", []))
        self.refresh()

    def tick(self, dt):
        super().tick(dt)
        self.canvas.update()

    def refresh(self):
        qs = self.quarks
        qn = quantum_numbers(qs)
        self.r_charge.set(P.charge_text(qn["q3"]))
        b3 = qn["b3"]
        self.r_b.set("0" if b3 == 0 else (f"{b3 // 3:+d}" if b3 % 3 == 0 else f"{b3:+d}/3"))
        self.r_s.set(f"{qn['S']:+d}" if qn["S"] else "0")
        self.r_cb.set(f"{qn['C']:+d} / {qn['B']:+d}".replace("+0", "0"))
        msum = sum(P.get(k[5:] if k.startswith("anti_") else k)["mass"] for k in qs)
        self.r_q.set(P.mass_text(msum) if qs else "—")
        key, label = MATCH.get(tuple(sorted(qs)), (None, None))
        self.match_key = key
        if label:
            self.r_match.set(label)
        else:
            self.r_match.set("—")
        if key:
            m = P.get(key)["mass"]
            self.r_m.set(P.mass_text(m))
            frac = max(0.0, 1 - msum / m) * 100
            self.note.setText(f"{frac:.0f}% " + self.T("from_binding") + " (E = mc²)")
            self.detail.setText(P.get(key)["name"][self.lang] + " →")
            self.detail.show()
        else:
            self.r_m.set("—")
            self.detail.hide()
            if len(qs) >= 4 and colourless(qs):
                self.note.setText(self.T("exotic_note"))
            elif len(qs) >= 2 and colourless(qs):
                self.note.setText(self.T("no_match") if not label else "")
            elif len(qs) >= 2:
                self.note.setText(self.T("colour_bad"))
            else:
                self.note.setText(self.T("need_more"))
        self.canvas.update()

    def _detail(self):
        if self.match_key:
            self.ctx.show_particle(self.match_key)
