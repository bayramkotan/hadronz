"""Dialogs: particle details, settings, about, shortcuts, updates."""
import math
import webbrowser

from PySide6.QtCore import QRectF, Qt, QThread, Signal
from PySide6.QtGui import QFont, QPen
from PySide6.QtWidgets import (QCheckBox, QComboBox, QDialog, QDoubleSpinBox, QFormLayout, QFrame,
                               QHBoxLayout, QLabel, QPushButton, QSlider, QSpinBox, QTabWidget,
                               QVBoxLayout, QWidget)

from .. import __version__
from ..core import concepts, particles as P, updates
from ..core.i18n import LANGS, PAGES, tr, up
from .theme import THEME_ORDER
from .widgets import Canvas, Narration, rich


class DecayBars(Canvas):
    def __init__(self, ctx, part):
        super().__init__(ctx)
        self.part = part
        self.setMinimumHeight(30 + 26 * max(1, len(part.get("decays", []))))
        self.setMinimumWidth(380)

    def paint(self, p, w, h):
        th = self.th
        decs = self.part.get("decays") or []
        y = 4
        for br, prods in decs:
            names = " ".join(self._sym(k) for k in prods)
            self.text(p, 0, y, names, 9.5, "text", QFont.Medium, "ui", w=150)
            bw = (w - 240) * max(0.004, min(1.0, br))
            p.setPen(Qt.NoPen)
            p.setBrush(th.c("line"))
            p.drawRoundedRect(QRectF(160, y + 6, w - 240, 8), 4, 4)
            p.setBrush(th.c("accent"))
            p.drawRoundedRect(QRectF(160, y + 6, bw, 8), 4, 4)
            pct = br * 100
            s = f"{pct:.3g} %" if pct >= 0.01 else f"{pct:.2e} %"
            self.text(p, w - 4, y, s, 9, "muted", QFont.Normal, "mono", Qt.AlignRight)
            y += 26

    @staticmethod
    def _sym(k):
        fixed = {"hadrons": "hadron", "nu": "ν", "anti_nu": "ν̄", "anti_b": "b̄", "anti_c": "c̄",
                 "q": "q", "K0L": "K⁰_L", "Xi0": "Ξ⁰", "Lambda_c+": "Λ_c⁺"}
        if k in fixed:
            return fixed[k]
        try:
            pp = P.get(k)
            sym = pp["sym"]
            if pp.get("anti_of"):
                anti = {"e⁻": "e⁺", "μ⁻": "μ⁺", "τ⁻": "τ⁺", "W⁺": "W⁻", "π⁺": "π⁻", "K⁺": "K⁻",
                        "νₑ": "ν̄ₑ", "ν_μ": "ν̄_μ", "ν_τ": "ν̄_τ", "p": "p̄"}
                return anti.get(sym, sym + "̄")
            return sym
        except KeyError:
            return k


class ParticleDialog(QDialog):
    def __init__(self, ctx, key, parent=None):
        super().__init__(parent)
        self.ctx = ctx
        lang = ctx.lang
        part = P.get(key)
        self.setWindowTitle(part["name"][lang])
        self.setMinimumWidth(560)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(24, 20, 24, 18)
        lay.setSpacing(10)
        kind = part["kind"]
        eb = QLabel(up(tr(lang, "k_" + kind)) + (up(f" · {tr(lang, 'generation_n', n=part['gen'])}")
                                                     if part.get("gen") else ""))
        eb.setObjectName("Eyebrow")
        lay.addWidget(eb)
        head = QHBoxLayout()
        sym = QLabel(part["sym"])
        sym.setStyleSheet(f"font-family: 'Space Grotesk'; font-size: 40pt; font-weight: 600; "
                          f"color: {ctx.theme.p[{'meson': 'hadron', 'baryon': 'hadron'}.get(kind, kind)]};")
        head.addWidget(sym)
        names = QVBoxLayout()
        t = QLabel(part["name"][lang])
        t.setObjectName("Title")
        names.addWidget(t)
        sub = QLabel(f"PDG {part['pdg']}" + (f" · {tr(lang, 'quark_content')}: {part['quarks']}"
                                              if part.get("quarks") else ""))
        sub.setObjectName("Muted")
        names.addWidget(sub)
        head.addLayout(names, 1)
        lay.addLayout(head)
        grid = QFormLayout()
        grid.setHorizontalSpacing(24)
        grid.setVerticalSpacing(6)
        tau = P.lifetime(part)
        rows = [
            (tr(lang, "mass"), P.mass_text(part["mass"]) if part["mass"] > 0 else
             (tr(lang, "nu_mass_note") if kind == "lepton" else "0")),
            (tr(lang, "charge"), P.charge_text(part["q3"]) + " e"),
            (tr(lang, "spin"), part["spin"]),
            (tr(lang, "lifetime"), tr(lang, "stable") if tau is None else P.time_text(tau)),
        ]
        if tau is not None:
            rows.append((tr(lang, "ctau"), P.length_text(P.ctau_m(part))))
        if part.get("width"):
            rows.append((tr(lang, "width"), P.mass_text(part["width"])))
        rows.append((tr(lang, "forces_felt"), ", ".join(tr(lang, f) for f in _forces(part))))
        d = part.get("disc")
        if d:
            rows.append((tr(lang, "discovered"), f"{d['year']} · {d['where']} · {d['who']}"))
        for a, b in rows:
            la = QLabel(a)
            la.setObjectName("Muted")
            lb = QLabel(b)
            lb.setWordWrap(True)
            lb.setTextInteractionFlags(Qt.TextSelectableByMouse)
            lb.setStyleSheet("font-family: 'JetBrains Mono';" if a != tr(lang, "discovered") else "")
            grid.addRow(la, lb)
        lay.addLayout(grid)
        if part.get("decays"):
            h = QLabel(up(tr(lang, "decays")))
            h.setObjectName("StepCount")
            lay.addWidget(h)
            lay.addWidget(DecayBars(ctx, part))
        # concept link
        ckey = {"quark": "quark", "lepton": "lepton", "gauge": "gauge_boson", "scalar": "higgs_boson",
                "meson": "meson", "baryon": "baryon"}[kind]
        special = {"p": "proton", "n": "neutron", "gamma": "photon", "g": "gluon", "W+": "w_boson",
                   "Z": "z_boson", "H": "higgs_boson", "nu_e": "neutrino", "nu_mu": "neutrino",
                   "nu_tau": "neutrino", "Omega-": "eightfold_way", "K+": "strangeness",
                   "Lambda": "strangeness", "B0": "btag", "Jpsi": "quark", "mu-": "time_dilation"}
        ckey = special.get(key, ckey)
        row = QHBoxLayout()
        b = QPushButton(tr(lang, "learn_more", t=concepts.get(ckey, lang)["title"]))
        b.setObjectName("Chip")
        b.clicked.connect(lambda: ctx.show_concept(ckey))
        row.addWidget(b)
        row.addStretch(1)
        close = QPushButton(tr(lang, "close"))
        close.setObjectName("Primary")
        close.clicked.connect(self.accept)
        row.addWidget(close)
        lay.addLayout(row)


def _forces(p):
    from .pages.sm import forces
    return forces(p)


class SettingsDialog(QDialog):
    def __init__(self, ctx, parent=None):
        super().__init__(parent)
        self.ctx = ctx
        s = ctx.settings
        lang = ctx.lang
        self.setWindowTitle(tr(lang, "settings"))
        self.setMinimumWidth(560)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(18, 16, 18, 14)
        tabs = QTabWidget()
        lay.addWidget(tabs)

        def form():
            w = QWidget()
            f = QFormLayout(w)
            f.setContentsMargins(16, 16, 16, 16)
            f.setVerticalSpacing(10)
            f.setHorizontalSpacing(18)
            return w, f

        w, f = form()
        self.lang = QComboBox()
        for k, v in LANGS.items():
            self.lang.addItem(v, k)
        self.lang.setCurrentIndex(list(LANGS).index(s["lang"]) if s["lang"] in LANGS else 0)
        f.addRow(tr(lang, "s_language"), self.lang)
        note = QLabel(tr(lang, "lang_note"))
        note.setObjectName("Muted")
        note.setWordWrap(True)
        f.addRow("", note)
        self.start = QComboBox()
        for k in PAGES:
            self.start.addItem(tr(lang, "page_" + k), k)
        self.start.setCurrentIndex(PAGES.index(s["start_page"]) if s["start_page"] in PAGES else 0)
        f.addRow(tr(lang, "s_start_page"), self.start)
        self.restore = QCheckBox(tr(lang, "s_restore"))
        self.restore.setChecked(bool(s["restore_page"]))
        f.addRow("", self.restore)
        tabs.addTab(w, tr(lang, "s_general"))

        w, f = form()
        self.theme = QComboBox()
        for k in THEME_ORDER:
            self.theme.addItem(tr(lang, "theme_" + k), k)
        self.theme.setCurrentIndex(THEME_ORDER.index(s["theme"]) if s["theme"] in THEME_ORDER else 0)
        f.addRow(tr(lang, "s_theme"), self.theme)
        self.scale = QSlider(Qt.Horizontal)
        self.scale.setRange(80, 150)
        self.scale.setValue(int(round(s["scale"] * 100)))
        self.scale_lbl = QLabel(f"{self.scale.value()} %")
        self.scale.valueChanged.connect(lambda v: self.scale_lbl.setText(f"{v} %"))
        r = QHBoxLayout()
        r.addWidget(self.scale, 1)
        r.addWidget(self.scale_lbl)
        f.addRow(tr(lang, "s_text_size"), r)
        self.font = QComboBox()
        self.font.addItem(tr(lang, "s_font_bundled"), "bundled")
        self.font.addItem(tr(lang, "s_font_system"), "system")
        self.font.setCurrentIndex(0 if s["ui_font"] == "bundled" else 1)
        f.addRow(tr(lang, "s_ui_font"), self.font)
        self.anim = QDoubleSpinBox()
        self.anim.setRange(0.25, 3.0)
        self.anim.setSingleStep(0.25)
        self.anim.setSuffix(" ×")
        self.anim.setValue(float(s["anim"]))
        f.addRow(tr(lang, "s_anim"), self.anim)
        tabs.addTab(w, tr(lang, "s_appearance"))

        w, f = form()
        self.det = QComboBox()
        self.det.addItem(tr(lang, "geo_cms"), "cms")
        self.det.addItem(tr(lang, "geo_atlas"), "atlas")
        self.det.setCurrentIndex(0 if s["detector"] == "cms" else 1)
        f.addRow(tr(lang, "s_detector"), self.det)
        self.pu = QSpinBox()
        self.pu.setRange(0, 80)
        self.pu.setValue(int(s["pileup"]))
        f.addRow(tr(lang, "s_pileup"), self.pu)
        self.bs = QDoubleSpinBox()
        self.bs.setRange(0.0, 2.0)
        self.bs.setSingleStep(0.1)
        self.bs.setValue(float(s["b_scale"]))
        f.addRow(tr(lang, "s_bfield"), self.bs)
        self.fish = QCheckBox(tr(lang, "s_fisheye"))
        self.fish.setChecked(bool(s["fisheye"]))
        f.addRow("", self.fish)
        tabs.addTab(w, tr(lang, "s_simulation"))

        w, f = form()
        self.simple = QCheckBox(tr(lang, "s_simple_first"))
        self.simple.setChecked(bool(s["simple_first"]))
        f.addRow("", self.simple)
        self.auto = QCheckBox(tr(lang, "s_auto"))
        self.auto.setChecked(bool(s["auto_advance"]))
        f.addRow("", self.auto)
        self.secs = QDoubleSpinBox()
        self.secs.setRange(3.0, 40.0)
        self.secs.setValue(float(s["step_secs"]))
        f.addRow(tr(lang, "s_step_secs"), self.secs)
        tabs.addTab(w, tr(lang, "s_learning"))

        w, f = form()
        self.chk = QCheckBox(tr(lang, "s_check_start"))
        self.chk.setChecked(bool(s["check_updates"]))
        f.addRow("", self.chk)
        tabs.addTab(w, tr(lang, "s_updates"))

        row = QHBoxLayout()
        rd = QPushButton(tr(lang, "reset_defaults"))
        rd.clicked.connect(self._reset)
        row.addWidget(rd)
        row.addStretch(1)
        c = QPushButton(tr(lang, "cancel"))
        c.clicked.connect(self.reject)
        o = QPushButton(tr(lang, "ok"))
        o.setObjectName("Primary")
        o.clicked.connect(self._ok)
        row.addWidget(c)
        row.addWidget(o)
        lay.addLayout(row)

    def _reset(self):
        self.ctx.settings.reset()
        self.ctx.settings.save()
        self.done(2)

    def _ok(self):
        s = self.ctx.settings
        s["lang"] = self.lang.currentData()
        s["start_page"] = self.start.currentData()
        s["restore_page"] = self.restore.isChecked()
        s["theme"] = self.theme.currentData()
        s["scale"] = self.scale.value() / 100.0
        s["ui_font"] = self.font.currentData()
        s["anim"] = self.anim.value()
        s["detector"] = self.det.currentData()
        s["pileup"] = self.pu.value()
        s["b_scale"] = self.bs.value()
        s["fisheye"] = self.fish.isChecked()
        s["simple_first"] = self.simple.isChecked()
        s["auto_advance"] = self.auto.isChecked()
        s["step_secs"] = self.secs.value()
        s["check_updates"] = self.chk.isChecked()
        s.save()
        self.accept()


class AboutDialog(QDialog):
    def __init__(self, ctx, parent=None):
        super().__init__(parent)
        lang = ctx.lang
        self.setWindowTitle(tr(lang, "a_about"))
        self.setMinimumWidth(500)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(26, 22, 26, 18)
        lay.setSpacing(8)
        b = QLabel("hadronz")
        b.setObjectName("Brand")
        b.setStyleSheet("font-size: 30pt;")
        lay.addWidget(b)
        v = QLabel(f"v{__version__}")
        v.setObjectName("Eyebrow")
        lay.addWidget(v)
        for key in ("about_text", "about_data", "about_fonts"):
            l = QLabel(tr(lang, key))
            l.setWordWrap(True)
            l.setObjectName("Muted" if key != "about_text" else "")
            lay.addWidget(l)
        l = QLabel("© 2026 Bayram Kotan · MIT · github.com/bayramkotan/hadronz")
        l.setObjectName("Small")
        lay.addWidget(l)
        row = QHBoxLayout()
        web = QPushButton(tr(lang, "a_website"))
        web.clicked.connect(lambda: webbrowser.open(updates.REPO_URL))
        row.addWidget(web)
        row.addStretch(1)
        c = QPushButton(tr(lang, "close"))
        c.setObjectName("Primary")
        c.clicked.connect(self.accept)
        row.addWidget(c)
        lay.addLayout(row)


class ShortcutsDialog(QDialog):
    def __init__(self, ctx, parent=None):
        super().__init__(parent)
        lang = ctx.lang
        self.setWindowTitle(tr(lang, "shortcuts"))
        lay = QVBoxLayout(self)
        lay.setContentsMargins(22, 18, 22, 16)
        f = QFormLayout()
        f.setHorizontalSpacing(28)
        f.setVerticalSpacing(8)
        for keys, k in [("Space", "sc_play"), ("← / →", "sc_steps"), ("Home / End", "sc_ends"),
                        ("Ctrl+1 … Ctrl+8", "sc_modules"), ("N", "sc_new_event"),
                        ("Ctrl+G", "sc_glossary"), ("Ctrl+= / Ctrl+-", "sc_size"), ("F11", "sc_full")]:
            a = QLabel(keys)
            a.setStyleSheet("font-family: 'JetBrains Mono';")
            f.addRow(a, QLabel(tr(lang, k)))
        lay.addLayout(f)
        c = QPushButton(tr(lang, "close"))
        c.setObjectName("Primary")
        c.clicked.connect(self.accept)
        lay.addWidget(c, 0, Qt.AlignRight)


class _Fetch(QThread):
    done = Signal(object, object)

    def run(self):
        try:
            self.done.emit(updates.latest(), None)
        except Exception as e:
            self.done.emit(None, e)


class _Upgrade(QThread):
    done = Signal(bool, str)

    def run(self):
        ok, out = updates.upgrade()
        self.done.emit(ok, out)


class UpdateDialog(QDialog):
    def __init__(self, ctx, parent=None, silent_if_latest=False):
        super().__init__(parent)
        self.ctx = ctx
        self.silent = silent_if_latest
        lang = ctx.lang
        self.setWindowTitle(tr(lang, "upd_title"))
        self.setMinimumWidth(460)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(22, 18, 22, 16)
        self.msg = QLabel(tr(lang, "upd_checking"))
        self.msg.setWordWrap(True)
        lay.addWidget(self.msg)
        self.cmd = QLabel("")
        self.cmd.setObjectName("Small")
        self.cmd.setWordWrap(True)
        self.cmd.setTextInteractionFlags(Qt.TextSelectableByMouse)
        lay.addWidget(self.cmd)
        row = QHBoxLayout()
        row.addStretch(1)
        self.install = QPushButton(tr(lang, "upd_install"))
        self.install.setObjectName("Primary")
        self.install.hide()
        self.install.clicked.connect(self._install)
        row.addWidget(self.install)
        c = QPushButton(tr(lang, "close"))
        c.clicked.connect(self.accept)
        row.addWidget(c)
        lay.addLayout(row)
        self.th = _Fetch()
        self.th.done.connect(self._got)
        self.th.start()

    def _got(self, v, err):
        lang = self.ctx.lang
        if err is not None:
            self.msg.setText(tr(lang, "upd_fail", e=err))
            return
        if updates.is_newer(v):
            self.msg.setText(tr(lang, "upd_new", new=v, cur=__version__))
            if updates.frozen():
                self.cmd.setText(tr(lang, "upd_frozen"))
            else:
                self.cmd.setText(tr(lang, "upd_cmd", cmd="pip install --upgrade hadronz"))
                self.install.show()
            if self.silent:
                self.show()
        else:
            self.msg.setText(tr(lang, "upd_latest", v=__version__))
            if self.silent:
                self.deleteLater()

    def _install(self):
        self.install.setEnabled(False)
        self.msg.setText("pip install --upgrade hadronz …")
        self.up = _Upgrade()
        self.up.done.connect(self._installed)
        self.up.start()

    def _installed(self, ok, out):
        lang = self.ctx.lang
        self.msg.setText(tr(lang, "upd_done") if ok else tr(lang, "upd_fail", e=out[-300:]))
