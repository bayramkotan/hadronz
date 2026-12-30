"""The main window: navigation rail, module pages, guide panel and playback bar."""
import json
import sys
import time
import webbrowser

from PySide6.QtCore import QByteArray, QSize, Qt, QTimer
from PySide6.QtGui import QAction, QActionGroup, QCursor, QFont, QIcon, QKeySequence, QPixmap
from PySide6.QtWidgets import (QApplication, QButtonGroup, QComboBox, QFileDialog, QFrame,
                               QHBoxLayout, QLabel, QMainWindow, QPushButton, QScrollArea, QSlider,
                               QStackedWidget, QVBoxLayout, QWidget)

from .. import __version__
from ..core import concepts, lessons, updates
from ..core.i18n import LANGS, PAGES, tr, up
from ..core.settings import Settings
from . import theme as T
from .dialogs import (AboutDialog, ParticleDialog, SettingsDialog, ShortcutsDialog, UpdateDialog)
from .widgets import ConceptPopup, Narration, hair, rich

NAV_ICONS = {"sm": "◆", "hadron": "◎", "complex": "⌁", "ring": "◯", "detector": "✳", "higgs": "⌇",
             "feynman": "∿", "decay": "⧗", "qcd": "⊛", "cp": "⇄", "neutrino": "ν", "future": "⊕", "lab": "∑",
             "glossary": "¶", "quiz": "?"}


class Ctx:
    """What every page needs: settings, language, theme and a few services."""

    def __init__(self, win, settings):
        self.win = win
        self.settings = settings
        self.theme = None
        self.rebuild_theme()

    @property
    def lang(self):
        return self.settings.get("lang", "tr")

    def rebuild_theme(self):
        fam = None if self.settings.get("ui_font") == "bundled" else QApplication.font().family()
        self.theme = T.Theme(self.settings.get("theme"), float(self.settings.get("scale", 1.0)), fam)

    def show_concept(self, key, at=None):
        self.win.show_concept(key, at)

    def show_particle(self, key):
        ParticleDialog(self, key, self.win).exec()

    def status(self, msg):
        self.win.statusBar().showMessage(msg, 6000)


class Player(QWidget):
    def __init__(self, win):
        super().__init__()
        self.win = win
        self.setObjectName("Player")
        lay = QHBoxLayout(self)
        lay.setContentsMargins(18, 8, 18, 8)
        lay.setSpacing(8)
        self.first = self._btn("⏮", win.first_step)
        self.prev = self._btn("◀", win.prev_step)
        self.play = QPushButton("▶")
        self.play.setObjectName("Play")
        self.play.clicked.connect(win.toggle_play)
        self.next = self._btn("▶", win.next_step)
        self.next.setText("▷")
        self.prev.setText("◁")
        self.last = self._btn("⏭", win.last_step)
        for b in (self.first, self.prev):
            lay.addWidget(b)
        lay.addWidget(self.play)
        for b in (self.next, self.last):
            lay.addWidget(b)
        lay.addSpacing(10)
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, 0)
        self.slider.valueChanged.connect(win.goto_step)
        lay.addWidget(self.slider, 1)
        self.count = QLabel("")
        self.count.setObjectName("StepCount")
        self.count.setMinimumWidth(90)
        lay.addWidget(self.count)
        self.speed = QComboBox()
        for s in (0.5, 1.0, 1.5, 2.0, 4.0):
            self.speed.addItem(f"{s:g}×", s)
        self.speed.setCurrentIndex(1)
        lay.addWidget(self.speed)

    def _btn(self, text, fn):
        b = QPushButton(text)
        b.setObjectName("Icon")
        b.clicked.connect(fn)
        return b

    def retranslate(self, lang):
        self.first.setToolTip(tr(lang, "first_step") + " (Home)")
        self.prev.setToolTip(tr(lang, "prev_step") + " (←)")
        self.next.setToolTip(tr(lang, "next_step") + " (→)")
        self.last.setToolTip(tr(lang, "last_step") + " (End)")
        self.play.setToolTip(tr(lang, "play") + " (Space)")
        self.speed.setToolTip(tr(lang, "speed"))


class MainWindow(QMainWindow):
    def __init__(self, settings=None):
        super().__init__()
        self.settings = settings or Settings()
        self.ctx = Ctx(self, self.settings)
        self.playing = False
        self.pages = {}
        self.current = None
        self.popup = None
        self.setWindowTitle(f"hadronz {__version__}")
        self.setMinimumSize(1180, 760)
        self._last = time.monotonic()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._tick)
        self.timer.start(30)
        self.build()
        geo = self.settings.get("geometry")
        if geo:
            try:
                self.restoreGeometry(QByteArray.fromBase64(geo.encode()))
            except Exception:
                pass
        else:
            self.resize(1500, 920)
        if self.settings.get("check_updates") and not updates.frozen():
            if time.time() - float(self.settings.get("last_update_check", 0)) > 86400:
                self.settings["last_update_check"] = time.time()
                self.settings.save()
                QTimer.singleShot(4000, lambda: UpdateDialog(self.ctx, self, silent_if_latest=True))

    # ------------------------------------------------------------------ building
    def build(self, keep=None):
        lang = self.ctx.lang
        from ..core import i18n
        i18n.CURRENT["lang"] = lang
        app = QApplication.instance()
        app.setLayoutDirection(Qt.RightToLeft if lang in i18n.RTL else Qt.LeftToRight)
        app.setStyleSheet(self.ctx.theme.qss())
        old = self.centralWidget()
        root = QWidget()
        h = QHBoxLayout(root)
        h.setContentsMargins(0, 0, 0, 0)
        h.setSpacing(0)
        # rail
        rail = QWidget()
        rail.setObjectName("Rail")
        rail.setFixedWidth(int(236 * self.ctx.theme.scale))
        rv = QVBoxLayout(rail)
        rv.setContentsMargins(14, 18, 14, 14)
        rv.setSpacing(3)
        brand = QLabel("hadronz")
        brand.setObjectName("Brand")
        rv.addWidget(brand)
        sub = QLabel(tr(lang, "app_tagline"))
        sub.setObjectName("BrandSub")
        rv.addWidget(sub)
        rv.addSpacing(18)
        self.nav = QButtonGroup(self)
        self.nav.setExclusive(True)
        self.nav_buttons = {}
        for i, key in enumerate(PAGES + ["glossary", "quiz"]):
            if key == "glossary":
                rv.addSpacing(10)
                rv.addWidget(hair())
                rv.addSpacing(10)
            num = f"{i + 1:02d}" if key in PAGES else "  "
            b = QPushButton(f"{num}   {NAV_ICONS[key]}   " + tr(lang, "page_" + key).replace("&", "&&"))
            b.setObjectName("Nav")
            b.setCheckable(True)
            b.clicked.connect(lambda _=False, k=key: self.show_page(k))
            self.nav.addButton(b)
            self.nav_buttons[key] = b
            rv.addWidget(b)
        rv.addStretch(1)
        ver = QLabel(f"v{__version__} · PDG 2024")
        ver.setObjectName("Small")
        rv.addWidget(ver)
        h.addWidget(rail)
        # centre
        centre = QWidget()
        cv = QVBoxLayout(centre)
        cv.setContentsMargins(0, 0, 0, 0)
        cv.setSpacing(0)
        self.stack = QStackedWidget()
        cv.addWidget(self.stack, 1)
        self.player = Player(self)
        self.player.retranslate(lang)
        cv.addWidget(self.player)
        h.addWidget(centre, 1)
        # guide
        self.guide = QWidget()
        self.guide.setObjectName("Guide")
        self.guide.setFixedWidth(int(350 * self.ctx.theme.scale))
        gv = QVBoxLayout(self.guide)
        gv.setContentsMargins(20, 20, 20, 16)
        gv.setSpacing(8)
        gl = QLabel(tr(lang, "guide"))
        gl.setObjectName("Eyebrow")
        gv.addWidget(gl)
        self.g_count = QLabel("")
        self.g_count.setObjectName("StepCount")
        gv.addWidget(self.g_count)
        self.g_dots = QLabel("")
        self.g_dots.setObjectName("Small")
        gv.addWidget(self.g_dots)
        self.g_title = QLabel("")
        self.g_title.setObjectName("StepTitle")
        self.g_title.setWordWrap(True)
        gv.addWidget(self.g_title)
        self.g_body = Narration()
        self.g_body.concept.connect(lambda k: self.show_concept(k))
        gv.addWidget(self.g_body, 1)
        gv.addWidget(hair())
        cl = QLabel(up(tr(lang, "concepts_here")))
        cl.setObjectName("StepCount")
        gv.addWidget(cl)
        self.g_chips = QVBoxLayout()
        self.g_chips.setSpacing(5)
        gv.addLayout(self.g_chips)
        h.addWidget(self.guide)
        self.guide.setVisible(bool(self.settings.get("guide_visible", True)))
        self.setCentralWidget(root)
        if old is not None:
            old.deleteLater()
        self.pages = {}
        self.build_menus()
        self.statusBar().showMessage(tr(lang, "status_ready"))
        start = keep or (self.settings.get("last_page") if self.settings.get("restore_page")
                         else self.settings.get("start_page")) or "sm"
        self.show_page(start if start in PAGES + ["glossary", "quiz"] else "sm")

    def make_page(self, key):
        from .pages import (complex as complex_, cp, decay, detector, feynman, future, glossary, hadron,
                            higgs, lab, neutrino, qcd, quiz, ring, sm)
        cls = {"sm": sm.SMPage, "hadron": hadron.HadronPage, "complex": complex_.ComplexPage,
               "ring": ring.RingPage, "detector": detector.DetectorPage, "higgs": higgs.HiggsPage,
               "feynman": feynman.FeynmanPage, "decay": decay.DecayPage,
               "qcd": qcd.QCDPage, "cp": cp.CPPage, "neutrino": neutrino.NeutrinoPage,
               "future": future.FuturePage, "lab": lab.LabPage, "glossary": glossary.GlossaryPage, "quiz": quiz.QuizPage}[key]
        page = cls(self.ctx)
        self.stack.addWidget(page)
        self.pages[key] = page
        page.set_step(0)
        return page

    def build_menus(self):
        lang = self.ctx.lang
        mb = self.menuBar()
        mb.clear()
        m = mb.addMenu(tr(lang, "m_file"))
        self._act(m, "a_open_session", self.open_session, "Ctrl+O")
        self._act(m, "a_save_session", self.save_session, "Ctrl+S")
        m.addSeparator()
        self._act(m, "a_pdf_report", self.pdf_report, "Ctrl+P")
        self._act(m, "a_export_png", self.export_png, "Ctrl+Shift+S")
        self._act(m, "a_export_event", self.export_event, "Ctrl+E")
        m.addSeparator()
        self._act(m, "a_settings", self.open_settings, "Ctrl+,")
        m.addSeparator()
        self._act(m, "a_quit", self.close, "Ctrl+Q")
        m = mb.addMenu(tr(lang, "m_view"))
        tm = m.addMenu(tr(lang, "a_theme"))
        g = QActionGroup(self)
        for k in T.THEME_ORDER:
            a = QAction(tr(lang, "theme_" + k), self, checkable=True)
            a.setChecked(self.settings["theme"] == k)
            a.triggered.connect(lambda _=False, kk=k: self.set_theme(kk))
            g.addAction(a)
            tm.addAction(a)
        lm = m.addMenu(tr(lang, "a_language"))
        g = QActionGroup(self)
        for k, name in LANGS.items():
            a = QAction(name, self, checkable=True)
            a.setChecked(lang == k)
            a.triggered.connect(lambda _=False, kk=k: self.set_lang(kk))
            g.addAction(a)
            lm.addAction(a)
        m.addSeparator()
        self._act(m, "a_bigger", lambda: self.set_scale(self.ctx.theme.scale + 0.1), "Ctrl+=")
        self._act(m, "a_smaller", lambda: self.set_scale(self.ctx.theme.scale - 0.1), "Ctrl+-")
        self._act(m, "a_reset_size", lambda: self.set_scale(1.0), "Ctrl+0")
        m.addSeparator()
        a = self._act(m, "a_guide_panel", self.toggle_guide, "Ctrl+B")
        a.setCheckable(True)
        a.setChecked(self.guide.isVisible())
        self._act(m, "a_fullscreen", self.toggle_full, "F11")
        m = mb.addMenu(tr(lang, "m_play"))
        self._act(m, "play", self.toggle_play, "Space")
        self._act(m, "prev_step", self.prev_step, "Left")
        self._act(m, "next_step", self.next_step, "Right")
        self._act(m, "first_step", self.first_step, "Home")
        self._act(m, "last_step", self.last_step, "End")
        m.addSeparator()
        a = self._act(m, "auto_advance", self.toggle_auto)
        a.setCheckable(True)
        a.setChecked(bool(self.settings["auto_advance"]))
        m = mb.addMenu(tr(lang, "m_modules"))
        for i, k in enumerate(PAGES):
            a = QAction(f"{i + 1:02d}  " + tr(lang, "page_" + k).replace("&", "&&"), self)
            if i < 9:
                a.setShortcut(QKeySequence(f"Ctrl+{i + 1}"))
            a.triggered.connect(lambda _=False, kk=k: self.show_page(kk))
            m.addAction(a)
        m = mb.addMenu(tr(lang, "m_learn"))
        self._act(m, "a_glossary", lambda: self.show_page("glossary"), "Ctrl+G")
        self._act(m, "a_quiz", lambda: self.show_page("quiz"), "Ctrl+K")
        a = self._act(m, "a_simple_first", self.toggle_simple)
        a.setCheckable(True)
        a.setChecked(bool(self.settings["simple_first"]))
        m = mb.addMenu(tr(lang, "m_help"))
        self._act(m, "a_shortcuts", lambda: ShortcutsDialog(self.ctx, self).exec(), "F1")
        self._act(m, "a_check_updates", lambda: UpdateDialog(self.ctx, self).exec())
        self._act(m, "a_release_notes", lambda: webbrowser.open(updates.REPO_URL + "/releases"))
        self._act(m, "a_report", lambda: webbrowser.open(updates.REPO_URL + "/issues"))
        self._act(m, "a_web", lambda: webbrowser.open(updates.WEB_URL))
        self._act(m, "a_sources", lambda: webbrowser.open("https://pdg.lbl.gov/"))
        m.addSeparator()
        self._act(m, "a_about", lambda: AboutDialog(self.ctx, self).exec())

    def _act(self, menu, key, fn, shortcut=None):
        a = QAction(tr(self.ctx.lang, key), self)
        if shortcut:
            a.setShortcut(QKeySequence(shortcut))
            a.setShortcutContext(Qt.WindowShortcut)
        a.triggered.connect(fn)
        menu.addAction(a)
        return a

    # ------------------------------------------------------------------ pages and steps
    def show_page(self, key):
        page = self.pages.get(key) or self.make_page(key)
        self.stack.setCurrentWidget(page)
        self.current = page
        if key in self.nav_buttons:
            self.nav_buttons[key].setChecked(True)
        self.settings["last_page"] = key
        self.set_playing(False)
        st = page.steps()
        self.player.setVisible(bool(st))
        self.player.slider.blockSignals(True)
        self.player.slider.setRange(0, max(0, len(st) - 1))
        self.player.slider.setValue(page.step)
        self.player.slider.blockSignals(False)
        self.refresh_guide()

    def refresh_guide(self):
        page = self.current
        lang = self.ctx.lang
        st = page.steps() if page else []
        self._clear_layout(self.g_chips)
        if not st:
            self.g_count.setText("")
            self.g_dots.setText("")
            self.g_title.setText(tr(lang, "page_" + page.key))
            self.g_body.setHtml(rich(tr(lang, "sub_" + page.key), self.ctx.theme))
            self.player.count.setText("")
            return
        i = page.step
        s = st[i]
        title, body = lessons.text(s, lang)
        self.g_count.setText(tr(lang, "step_of", i=i + 1, n=len(st)))
        self.g_dots.setText(" ".join("●" if j == i else ("○" if j > i else "•") for j in range(len(st))))
        self.g_title.setText(title)
        self.g_body.setHtml(rich(body, self.ctx.theme))
        self.player.count.setText(f"{i + 1:02d} / {len(st):02d}")
        row = None
        for n, k in enumerate(s["concepts"]):
            c = concepts.get(k, lang)
            if not c:
                continue
            if row is None or len(c["title"]) > 20 or getattr(row, "_n", 0) >= 2 or getattr(row, "_long", False):
                if row is not None:
                    row.addStretch(1)
                row = QHBoxLayout()
                row._n = 0
                row._long = len(c["title"]) > 20
                row.setSpacing(6)
                self.g_chips.addLayout(row)
            b = QPushButton(c["title"])
            b.setObjectName("Chip")
            b.clicked.connect(lambda _=False, kk=k: self.show_concept(kk))
            row.addWidget(b)
            row._n += 1
        if row is not None:
            row.addStretch(1)

    def _clear_layout(self, lay):
        while lay.count():
            it = lay.takeAt(0)
            if it.widget():
                it.widget().hide()
                it.widget().deleteLater()
            elif it.layout():
                self._clear_layout(it.layout())

    def goto_step(self, i):
        if not self.current:
            return
        self.current.set_step(i)
        self.player.slider.blockSignals(True)
        self.player.slider.setValue(self.current.step)
        self.player.slider.blockSignals(False)
        self.refresh_guide()

    def next_step(self):
        if self.current and self.current.steps():
            n = len(self.current.steps())
            if self.current.step < n - 1:
                self.goto_step(self.current.step + 1)
            else:
                self.set_playing(False)

    def prev_step(self):
        if self.current and self.current.step > 0:
            self.goto_step(self.current.step - 1)

    def first_step(self):
        self.goto_step(0)

    def last_step(self):
        if self.current:
            self.goto_step(len(self.current.steps()) - 1)

    def toggle_play(self):
        self.set_playing(not self.playing)

    def set_playing(self, on):
        if on and self.current and not self.current.steps():
            on = False
        self.playing = on
        self.player.play.setText("❚❚" if on else "▶")
        self.player.play.setToolTip(tr(self.ctx.lang, "pause" if on else "play"))
        if self.current:
            self.current.on_play(on)

    def _tick(self):
        now = time.monotonic()
        dt = min(0.1, now - self._last)
        self._last = now
        page = self.current
        if page is None or not self.isVisible():
            return
        speed = float(self.player.speed.currentData() or 1.0) * float(self.settings.get("anim", 1.0))
        page.tick(dt * speed if self.playing else dt * float(self.settings.get("anim", 1.0)))
        if self.playing and self.settings.get("auto_advance") and page.steps():
            if page.t >= page.step_duration():
                if page.step < len(page.steps()) - 1:
                    self.next_step()
                else:
                    self.set_playing(False)

    # ------------------------------------------------------------------ popups and dialogs
    def show_concept(self, key, at=None):
        if self.popup is None:
            self.popup = ConceptPopup(self.ctx, self)
            self.popup.open_glossary.connect(self.open_glossary)
        self.popup.show_key(key, at or QCursor.pos())

    def open_glossary(self, key):
        self.show_page("glossary")
        self.pages["glossary"].select(key)

    def open_settings(self):
        old = (self.settings["lang"], self.settings["theme"], self.settings["scale"], self.settings["ui_font"])
        r = SettingsDialog(self.ctx, self).exec()
        new = (self.settings["lang"], self.settings["theme"], self.settings["scale"], self.settings["ui_font"])
        if r and (old != new or r == 2):
            self.rebuild()

    def rebuild(self):
        key = self.current.key if self.current else None
        step = self.current.step if self.current else 0
        self.ctx.rebuild_theme()
        if self.popup:
            self.popup.deleteLater()
            self.popup = None
        self.build(keep=key)
        if key:
            self.goto_step(step)

    def set_theme(self, k):
        self.settings["theme"] = k
        self.settings.save()
        self.rebuild()

    def set_lang(self, k):
        self.settings["lang"] = k
        self.settings.save()
        self.rebuild()

    def set_scale(self, s):
        self.settings["scale"] = round(max(0.8, min(1.5, s)), 2)
        self.settings.save()
        self.rebuild()

    def toggle_guide(self):
        self.guide.setVisible(not self.guide.isVisible())
        self.settings["guide_visible"] = self.guide.isVisible()

    def toggle_full(self):
        self.showNormal() if self.isFullScreen() else self.showFullScreen()

    def toggle_auto(self):
        self.settings["auto_advance"] = not self.settings["auto_advance"]

    def toggle_simple(self):
        self.settings["simple_first"] = not self.settings["simple_first"]

    def export_png(self):
        if not self.current:
            return
        path, _ = QFileDialog.getSaveFileName(self, tr(self.ctx.lang, "a_export_png"),
                                              f"hadronz-{self.current.key}.png", "PNG (*.png)")
        if path:
            self.current.export_widget().grab().save(path, "PNG")
            self.ctx.status(tr(self.ctx.lang, "saved_to", p=path))

    def export_event(self):
        page = self.pages.get("detector")
        data = page.export_event() if page else None
        if data is None:
            self.show_page("detector")
            page = self.pages["detector"]
            data = page.export_event()
        path, _ = QFileDialog.getSaveFileName(self, tr(self.ctx.lang, "a_export_event"),
                                              "hadronz-event.json", "JSON (*.json)")
        if path:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=1)
            self.ctx.status(tr(self.ctx.lang, "saved_to", p=path))

    # ------------------------------------------------------------------ sessions and reports
    def session_data(self):
        from . import session
        return session.collect(self)

    def save_session(self):
        from . import session
        path, _ = QFileDialog.getSaveFileName(self, tr(self.ctx.lang, "a_save_session"),
                                              "lesson.hadronz", "hadronz (*.hadronz)")
        if path:
            if not path.endswith(".hadronz"):
                path += ".hadronz"
            session.save(self, path)
            self.ctx.status(tr(self.ctx.lang, "saved_to", p=path))

    def open_session(self, path=None):
        from . import session
        if not path:
            path, _ = QFileDialog.getOpenFileName(self, tr(self.ctx.lang, "a_open_session"), "",
                                                  "hadronz (*.hadronz)")
        if path:
            session.load(self, path)
            self.ctx.status(tr(self.ctx.lang, "session_loaded", p=path))

    def pdf_report(self, path=None):
        from . import report
        if not path:
            key = self.current.key if self.current else "hadronz"
            path, _ = QFileDialog.getSaveFileName(self, tr(self.ctx.lang, "a_pdf_report"),
                                                  f"hadronz-{key}.pdf", "PDF (*.pdf)")
        if path:
            report.write(self, path)
            self.ctx.status(tr(self.ctx.lang, "saved_to", p=path))

    def keyPressEvent(self, e):
        if e.key() == Qt.Key_N and self.current is not None:
            self.current.new_event()
            return
        super().keyPressEvent(e)

    def closeEvent(self, e):
        lab_page = self.pages.get("lab")
        if lab_page is not None:
            lab_page.wait(120000)
        self.settings["geometry"] = bytes(self.saveGeometry().toBase64()).decode()
        self.settings.save()
        super().closeEvent(e)


def app_icon():
    from importlib import resources
    try:
        data = resources.files("hadronz").joinpath("data/icon.png").read_bytes()
        pm = QPixmap()
        pm.loadFromData(data)
        return QIcon(pm)
    except Exception:
        return QIcon()


def run(argv=None, page=None, step=None, session=None, lang=None, theme=None, fullscreen=False, report=None):
    """Open the app. page/step/session/fullscreen select what it shows; lang/theme apply to this run only."""
    app = QApplication.instance() or QApplication(argv or sys.argv)
    app.setApplicationName("hadronz")
    app.setOrganizationName("hadronz")
    app.setApplicationVersion(__version__)
    T.load_fonts()
    app.setWindowIcon(app_icon())
    settings = Settings()
    once = {k: v for k, v in (("lang", lang), ("theme", theme)) if v}
    before = {k: settings[k] for k in once}
    settings.update(once)
    w = MainWindow(settings)
    if session:
        w.open_session(session)
    if page:
        w.show_page(page)
    if step:
        w.goto_step(int(step) - 1)
    w.showFullScreen() if fullscreen else w.show()
    rc = app.exec()
    if once:
        # the window saves its settings on close; put back what the user had before this run
        s2 = Settings()
        s2.update(before)
        s2.save()
    return rc
