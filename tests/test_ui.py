import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from PySide6.QtWidgets import QApplication

from hadronz.core.i18n import PAGES
from hadronz.core.settings import Settings
from hadronz.ui import theme as T
from hadronz.ui.app import MainWindow
from hadronz.ui.dialogs import AboutDialog, ParticleDialog, SettingsDialog, ShortcutsDialog


@pytest.fixture(scope="module")
def app():
    a = QApplication.instance() or QApplication([])
    T.load_fonts()
    return a


@pytest.mark.parametrize("lang,theme", [("tr", "observatory"), ("en", "paper"), ("tr", "contrast")])
def test_every_page_and_step(app, tmp_path, lang, theme):
    s = Settings(tmp_path / "s.json")
    s.update({"lang": lang, "theme": theme, "check_updates": False})
    w = MainWindow(s)
    w.resize(1500, 920)
    w.show()
    for key in PAGES + ["glossary", "quiz"]:
        w.show_page(key)
        for i in range(max(1, len(w.current.steps()))):
            w.goto_step(i)
            for _ in range(5):
                w.current.tick(0.2)
            app.processEvents()
            assert not w.grab().isNull()
    w.set_playing(True)
    w._tick()
    w.set_playing(False)
    w.close()


def test_dialogs(app, tmp_path):
    s = Settings(tmp_path / "s.json")
    s["check_updates"] = False
    w = MainWindow(s)
    for key in ("H", "p", "mu-", "Omega-", "nu_e", "e+"):
        ParticleDialog(w.ctx, key, w).grab()
    SettingsDialog(w.ctx, w).grab()
    AboutDialog(w.ctx, w).grab()
    ShortcutsDialog(w.ctx, w).grab()
    w.show_concept("higgs_boson")
    w.popup.hide()
    w.show_page("detector")
    assert w.current.export_event()["particles"]
    w.close()
