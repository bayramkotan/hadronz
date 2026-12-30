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


def test_every_detector_geometry(app, tmp_path):
    from hadronz.ui.pages.detector_views import JetDialog
    s = Settings(tmp_path / "s.json")
    s["check_updates"] = False
    w = MainWindow(s)
    w.resize(1500, 920)
    w.show()
    w.show_page("detector")
    page = w.current
    for i, geo in enumerate(["cms", "atlas", "alice", "lhcb"]):
        page.cb_geo.setCurrentIndex(i)
        for stage in range(9):
            page.stage = stage
            page.progress = 1.0
            page.update_all()
            app.processEvents()
            assert not w.grab().isNull()
        page.btn_3d.click()
        app.processEvents()
        assert not page.grab().isNull()
        page.btn_3d.click()
    page.cb_geo.setCurrentIndex(0)
    for proc in range(page.cb_proc.count()):
        page.cb_proc.setCurrentIndex(proc)
        jets = page.sim["reco"]["jets"]
        if jets:
            JetDialog(page, jets[0]).grab()
            break
    w.close()


@pytest.mark.parametrize("lang", ["az", "de", "fr", "es", "ru", "ar", "fa", "zh"])
def test_interface_languages(app, tmp_path, lang):
    s = Settings(tmp_path / "s.json")
    s.update({"lang": lang, "check_updates": False})
    w = MainWindow(s)
    w.resize(1400, 880)
    w.show()
    for key in ("sm", "detector", "higgs", "qcd", "future", "glossary", "quiz"):
        w.show_page(key)
        w.goto_step(1)
        app.processEvents()
        assert not w.grab().isNull()
    w.close()


def test_session_and_pdf_report(app, tmp_path):
    from hadronz.ui import report, session
    s = Settings(tmp_path / "s.json")
    s["check_updates"] = False
    w = MainWindow(s)
    w.show()
    w.show_page("cp")
    w.goto_step(3)
    w.show_page("neutrino")
    w.goto_step(2)
    path = tmp_path / "lesson.hadronz"
    session.save(w, str(path))
    w.show_page("sm")
    w.goto_step(0)
    session.load(w, str(path))
    assert w.current.key == "neutrino" and w.current.step == 2
    assert w.pages["cp"].step == 3
    pdf = tmp_path / "r.pdf"
    report.write(w, str(pdf))
    assert pdf.read_bytes()[:4] == b"%PDF"
    w.close()


def test_lab_page(app, tmp_path):
    pytest.importorskip("pyhf")
    s = Settings(tmp_path / "s.json")
    s["check_updates"] = False
    w = MainWindow(s)
    w.resize(1400, 880)
    w.show()
    w.show_page("lab")
    page = w.current
    page.wait()
    assert page.results is not None and "impacts" in page.results
    for i in range(len(page.steps())):
        w.goto_step(i)
        app.processEvents()
        assert not w.grab().isNull()
    files = page.save_results(str(tmp_path / "out"))
    assert "results.json" in files
    page.cb.setCurrentIndex(1)
    page.run()
    page.wait()
    assert "limit" in page.results
    w.close()
