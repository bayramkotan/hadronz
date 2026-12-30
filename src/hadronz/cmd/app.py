"""`hdz gui | version | doctor | open | paths`."""
import os
import platform
import sys
import webbrowser

from .. import __version__
from ..core import updates
from . import install, out

LINKS = {"repo": updates.REPO_URL, "releases": updates.REPO_URL + "/releases", "issues": updates.REPO_URL + "/issues",
         "docs": updates.REPO_URL + "#readme", "lab-docs": updates.REPO_URL + "/blob/main/docs/lab.md",
         "cli-docs": updates.REPO_URL + "/blob/main/docs/cli.md", "web": updates.WEB_URL,
         "pypi": "https://pypi.org/project/hadronz/", "npm": "https://www.npmjs.com/package/hadronz",
         "crates": "https://crates.io/crates/hadronz", "pdg": "https://pdg.lbl.gov/"}


def cmd_gui(a):
    from ..core.i18n import PAGES
    page = getattr(a, "page", None)
    if page and page not in PAGES + ["glossary", "quiz"]:
        out.err(f"unknown module {page!r}; modules: {', '.join(PAGES + ['glossary', 'quiz'])}")
        return 2
    try:
        from ..ui.app import run
    except ImportError as e:
        out.err(f"the desktop app needs PySide6: {e}")
        return 3
    return run(sys.argv[:1], page=page, step=getattr(a, "step", None), session=getattr(a, "session", None),
               lang=getattr(a, "lang", None), theme=getattr(a, "theme", None),
               fullscreen=getattr(a, "fullscreen", False))


def cmd_version(a):
    if not a.verbose and not a.json:
        print(f"hadronz {__version__}")
        return 0
    env = install.environment()
    if a.json:
        out.emit(env)
        return 0
    out.title(f"hadronz {__version__}")
    out.kv([(k, "—" if v is None else v) for k, v in env.items() if k != "hadronz"])
    return 0


def cmd_doctor(a):
    from ..core.settings import config_dir
    from . import shortcut
    env = install.environment()
    checks = []

    def check(name, ok, detail, fix=None, level="error"):
        checks.append({"check": name, "ok": bool(ok), "detail": detail, "fix": None if ok else fix,
                       "level": "ok" if ok else level})

    py = sys.version_info
    check("Python ≥ 3.10", py >= (3, 10), platform.python_version(), "install Python 3.10 or newer")
    check("PySide6 (desktop app)", env["PySide6"], env["PySide6"] or "missing", 'pip install "hadronz"')
    lab_missing = [p for p in ("pyhf", "iminuit", "scipy", "numpy") if not env[p]]
    check("lab packages", not lab_missing, "all present" if not lab_missing else "missing: " + ", ".join(lab_missing),
          'pip install "hadronz[lab]"  (or: hdz update --lab)', "warn")
    check("matplotlib (lab figures)", env["matplotlib"], env["matplotlib"] or "missing", "pip install matplotlib", "warn")
    cfg = config_dir()
    try:
        cfg.mkdir(parents=True, exist_ok=True)
        probe = cfg / ".write-test"
        probe.write_text("ok")
        probe.unlink()
        writable = True
    except OSError:
        writable = False
    check("settings folder writable", writable, str(cfg), f"check the permissions of {cfg}")
    check("display available", env["display"], "yes" if env["display"] else "no DISPLAY / WAYLAND_DISPLAY",
          "the app needs a desktop session; the command line works without one", "warn")
    check("hdz on PATH", env["hdz_on_path"], env["hdz_on_path"] or "not found",
          "add the scripts folder of this Python to PATH (pipx ensurepath does it for pipx)", "warn")
    sc = [f for f in shortcut.paths().values() if f.exists() or f.is_symlink()]
    check("shortcuts", sc, f"{len(sc)} found" if sc else "none", "hdz shortcut create", "warn")
    if not a.offline:
        try:
            latest = updates.latest()
            newer = updates.is_newer(latest)
            check("latest version", not newer, f"installed {__version__}, PyPI {latest}", "hdz update", "warn")
        except Exception as e:
            check("PyPI reachable", False, str(e)[:80], "check the network or proxy (or use --offline)", "warn")
    if a.json:
        out.emit({"environment": env, "checks": checks})
    else:
        out.title(f"hadronz doctor — {__version__} on {env['platform']} ({env['method']})")
        for c in checks:
            mark = out.c("✓", "green") if c["ok"] else (out.c("!", "yellow") if c["level"] == "warn" else out.c("✗", "red"))
            line = f" {mark} {c['check']}: {c['detail']}"
            if c["fix"]:
                line += out.c(f"  → {c['fix']}", "grey")
            print(line)
    errors = [c for c in checks if c["level"] == "error"]
    return 1 if errors else 0


def cmd_open(a):
    url = LINKS[a.target]
    print(url)
    if not a.print_only:
        webbrowser.open(url)
    return 0


def cmd_paths(a):
    from ..core.settings import config_dir
    from . import shortcut
    import hadronz
    d = {"settings": str(config_dir() / "settings.json"), "config_dir": str(config_dir()),
         "package": os.path.dirname(hadronz.__file__), "python": sys.executable, "install_method": install.method(),
         "source_checkout": str(install.source_dir()) if install.source_dir() else None}
    d.update({f"shortcut_{k}": str(v) for k, v in shortcut.paths().items()})
    if a.json:
        out.emit(d)
    else:
        out.kv(list(d.items()))
    return 0
