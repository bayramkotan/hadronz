"""Portable desktop build with PyInstaller: python packaging/build.py -> dist/hadronz-<version>-<os>.(zip|tar.gz)"""
import os
import pathlib
import platform
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from hadronz import __version__  # noqa: E402

EXCLUDES = ["PySide6.QtWebEngineCore", "PySide6.QtWebEngineWidgets", "PySide6.QtWebEngineQuick", "PySide6.Qt3DCore",
            "PySide6.Qt3DRender", "PySide6.QtQuick", "PySide6.QtQml", "PySide6.QtMultimedia", "PySide6.QtPdf",
            "PySide6.QtCharts", "PySide6.QtDataVisualization", "PySide6.QtBluetooth", "PySide6.QtSql",
            "PySide6.QtTest", "PySide6.QtDesigner", "PySide6.QtHelp", "PySide6.QtOpenGL", "PySide6.QtNetwork",
            "numpy", "tkinter"]


def main():
    system = {"Windows": "windows", "Darwin": "macos"}.get(platform.system(), "linux")
    icon = ROOT / "packaging" / ("icon.ico" if system == "windows" else "icon.png")
    cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--windowed", "--name", "hadronz",
           "--paths", str(ROOT / "src"), "--icon", str(icon),
           "--add-data", f"{ROOT / 'src' / 'hadronz' / 'data'}{os.pathsep}hadronz/data"]
    for e in EXCLUDES:
        cmd += ["--exclude-module", e]
    cmd.append(str(ROOT / "packaging" / "hadronz_app.py"))
    subprocess.run(cmd, check=True, cwd=ROOT)
    dist = ROOT / "dist"
    name = f"hadronz-{__version__}-{system}-{platform.machine().lower()}"
    src = dist / ("hadronz.app" if system == "macos" and (dist / "hadronz.app").exists() else "hadronz")
    fmt = "zip" if system in ("windows", "macos") else "gztar"
    out = shutil.make_archive(str(dist / name), fmt, root_dir=src.parent, base_dir=src.name)
    print(out)


if __name__ == "__main__":
    main()
