"""Headless outputs: `hdz screenshot`, `hdz report` (PDF), `hdz session info`, `hdz web`."""
import json
import os
import pathlib
import sys
import webbrowser

from . import out


def _window(a, size="1500x920"):
    """An off-screen main window for screenshots and reports (no display needed)."""
    if not (os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")) or a.offscreen:
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    from PySide6.QtWidgets import QApplication
    from ..core.settings import Settings
    from ..ui import theme as T
    from ..ui.app import MainWindow
    app = QApplication.instance() or QApplication(sys.argv[:1])
    T.load_fonts()
    s = Settings(pathlib.Path(os.environ.get("TMPDIR", "/tmp")) / "hadronz-headless-settings.json") \
        if a.clean else Settings()
    s["check_updates"] = False
    if a.lang:
        s["lang"] = a.lang
    if a.theme:
        s["theme"] = a.theme
    s.save = lambda: None               # never write the user's settings from a headless run
    w = MainWindow(s)
    wdt, hgt = (int(x) for x in (a.size or size).lower().split("x"))
    w.resize(wdt, hgt)
    w.show()
    return app, w


def _goto(app, w, a):
    w.show_page(a.page)
    if a.step:
        w.goto_step(a.step - 1)
    for _ in range(max(1, a.ticks)):
        w.current.tick(0.05)
        app.processEvents()
    if a.page == "lab" and hasattr(w.current, "wait"):
        w.current.wait()
        app.processEvents()


def cmd_screenshot(a):
    from ..core.i18n import PAGES
    if a.page not in PAGES + ["glossary", "quiz"]:
        out.err(f"unknown module {a.page!r}")
        return 2
    app, w = _window(a)
    _goto(app, w, a)
    target = w
    if a.canvas_only and hasattr(w.current, "export_widget"):
        target = w.current.export_widget()
    path = a.output or f"hadronz-{a.page}-{a.step or 1}.png"
    ok = target.grab().save(path)
    w.close()
    if not ok:
        out.err(f"could not write {path}")
        return 2
    out.ok(f"saved {path}")
    return 0


def cmd_report(a):
    from ..core.i18n import PAGES
    if a.page not in PAGES:
        out.err(f"unknown module {a.page!r}")
        return 2
    app, w = _window(a)
    _goto(app, w, a)
    from ..ui import report
    path = a.output or f"hadronz-{a.page}.pdf"
    report.write(w, path)
    w.close()
    out.ok(f"saved {path}")
    return 0


def cmd_session(a):
    if a.session_cmd == "open":
        from .app import cmd_gui
        a.session = a.file
        return cmd_gui(a)
    try:
        data = json.loads(pathlib.Path(a.file).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        out.err(f"cannot read {a.file}: {e}")
        return 2
    if data.get("format") != "hadronz-session":
        out.err(f"{a.file} is not a hadronz session")
        return 2
    info = {"file": a.file, "version": data.get("version"), "saved": data.get("saved"), "current": data.get("current"),
            "lang": data.get("lang"), "pages": {k: v.get("step", 0) + 1 for k, v in data.get("pages", {}).items()}}
    if a.json:
        out.emit(info)
        return 0
    out.title(f"hadronz session {a.file}")
    out.kv([("saved", info["saved"]), ("by hadronz", info["version"]), ("open module", info["current"]),
            ("language", info["lang"])])
    out.table(["module", "step"], list(info["pages"].items()), ["l", "r"])
    return 0


def cmd_web(a):
    from ..core import updates
    if a.web_cmd == "build":
        from .install import source_dir
        src = source_dir()
        if not src or not (src / "tools" / "build_web.py").exists():
            out.err("building the web edition needs a source checkout (git clone the repository); "
                    f"the published edition is at {updates.WEB_URL}")
            return 2
        sys.path.insert(0, str(src / "tools"))
        import build_web
        p = build_web.build(a.output or (src / "web" / "dist"))
        out.ok(f"built {p}")
        if a.open:
            webbrowser.open(pathlib.Path(p).resolve().as_uri())
        return 0
    print(updates.WEB_URL)
    if not a.print_only:
        webbrowser.open(updates.WEB_URL)
    return 0
