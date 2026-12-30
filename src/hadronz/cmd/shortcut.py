"""`hdz shortcut create | remove | list` — menu and desktop shortcuts on Linux, Windows and macOS.

Linux: a freedesktop .desktop entry in ~/.local/share/applications (application menu) and on the desktop, with
the icon installed into the hicolor theme. Windows: .lnk files in the Start menu and on the desktop, written
through PowerShell's WScript.Shell (no extra packages), launching pythonw so no console window opens.
macOS: a small hadronz.app in ~/Applications and an alias on the desktop.
"""
import os
import pathlib
import shutil
import stat
import subprocess
import sys
from importlib import resources

from ..core import updates
from . import out

NAME = "hadronz"
COMMENT = "Particle physics, CERN and the LHC — learn by simulation"


def _home():
    return pathlib.Path(os.environ.get("HOME") or os.environ.get("USERPROFILE") or pathlib.Path.home())


def launch_command():
    """(program, args) that open the app."""
    if updates.frozen():
        return sys.executable, []
    exe = pathlib.Path(sys.executable)
    if sys.platform.startswith("win"):
        w = exe.with_name("pythonw.exe")
        if w.exists():
            exe = w
    return str(exe), ["-m", "hadronz", "gui"]


def _icon_file(ext):
    return resources.files("hadronz").joinpath(f"data/icon.{ext}")


# ---------------------------------------------------------------- Linux
def _xdg_desktop():
    cfg = pathlib.Path(os.environ.get("XDG_CONFIG_HOME", _home() / ".config")) / "user-dirs.dirs"
    try:
        for line in cfg.read_text(encoding="utf-8").splitlines():
            if line.startswith("XDG_DESKTOP_DIR="):
                v = line.split("=", 1)[1].strip().strip('"').replace("$HOME", str(_home()))
                return pathlib.Path(v)
    except OSError:
        pass
    return _home() / "Desktop"


def linux_paths():
    data = pathlib.Path(os.environ.get("XDG_DATA_HOME", _home() / ".local" / "share"))
    return {"menu": data / "applications" / f"{NAME}.desktop",
            "desktop": _xdg_desktop() / f"{NAME}.desktop",
            "icon": data / "icons" / "hicolor" / "256x256" / "apps" / f"{NAME}.png"}


def _desktop_entry(icon):
    prog, args = launch_command()
    cmd = " ".join([f'"{prog}"'] + args)
    return "\n".join(["[Desktop Entry]", "Type=Application", "Version=1.0", f"Name={NAME}",
                      "GenericName=Particle physics simulator", f"Comment={COMMENT}", f"Exec={cmd}",
                      f"Icon={icon}", "Terminal=false", "Categories=Education;Science;Physics;",
                      "Keywords=physics;CERN;LHC;Higgs;particle;", "StartupWMClass=hadronz", ""])


def _linux_create(where, dry):
    p = linux_paths()
    made = []
    if not dry:
        p["icon"].parent.mkdir(parents=True, exist_ok=True)
        p["icon"].write_bytes(_icon_file("png").read_bytes())
    made.append(p["icon"])
    entry = _desktop_entry(str(p["icon"]))
    for key in ("menu", "desktop"):
        if key not in where:
            continue
        f = p[key]
        if not dry:
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(entry, encoding="utf-8")
            f.chmod(f.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
            if key == "desktop" and shutil.which("gio"):
                # GNOME asks before running an untrusted launcher on the desktop
                subprocess.run(["gio", "set", str(f), "metadata::trusted", "true"], capture_output=True)
        made.append(f)
    if not dry and shutil.which("update-desktop-database"):
        subprocess.run(["update-desktop-database", str(p["menu"].parent)], capture_output=True)
    return made


# ---------------------------------------------------------------- Windows
def _ps(script):
    return subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", script],
                          capture_output=True, text=True)


def windows_paths():
    appdata = pathlib.Path(os.environ.get("APPDATA", _home() / "AppData" / "Roaming"))
    desktop = None
    if sys.platform.startswith("win"):
        r = _ps("[Environment]::GetFolderPath('Desktop')")
        if r.returncode == 0 and r.stdout.strip():
            desktop = pathlib.Path(r.stdout.strip())       # follows OneDrive desktop redirection
    desktop = desktop or _home() / "Desktop"
    local = pathlib.Path(os.environ.get("LOCALAPPDATA", _home() / "AppData" / "Local"))
    return {"menu": appdata / "Microsoft" / "Windows" / "Start Menu" / "Programs" / f"{NAME}.lnk",
            "desktop": desktop / f"{NAME}.lnk", "icon": local / NAME / f"{NAME}.ico"}


def _windows_create(where, dry):
    p = windows_paths()
    prog, args = launch_command()
    made = []
    if not dry:
        p["icon"].parent.mkdir(parents=True, exist_ok=True)
        p["icon"].write_bytes(_icon_file("ico").read_bytes())
    made.append(p["icon"])
    for key in ("menu", "desktop"):
        if key not in where:
            continue
        f = p[key]
        q = lambda s: str(s).replace("'", "''")
        script = (f"$s = (New-Object -ComObject WScript.Shell).CreateShortcut('{q(f)}'); "
                  f"$s.TargetPath = '{q(prog)}'; $s.Arguments = '{q(' '.join(args))}'; "
                  f"$s.WorkingDirectory = '{q(_home())}'; $s.IconLocation = '{q(p['icon'])}'; "
                  f"$s.Description = '{q(COMMENT)}'; $s.Save()")
        if not dry:
            f.parent.mkdir(parents=True, exist_ok=True)
            r = _ps(script)
            if r.returncode != 0:
                raise RuntimeError(r.stderr.strip() or "PowerShell could not create the shortcut")
        made.append(f)
    return made


# ---------------------------------------------------------------- macOS
def mac_paths():
    return {"menu": _home() / "Applications" / f"{NAME}.app", "desktop": _home() / "Desktop" / NAME}


def _mac_create(where, dry):
    p = mac_paths()
    prog, args = launch_command()
    app = p["menu"]
    made = []
    if not dry:
        (app / "Contents" / "MacOS").mkdir(parents=True, exist_ok=True)
        (app / "Contents" / "Resources").mkdir(parents=True, exist_ok=True)
        launcher = app / "Contents" / "MacOS" / NAME
        launcher.write_text("#!/bin/sh\nexec " + " ".join([f'"{prog}"'] + args) + "\n", encoding="utf-8")
        launcher.chmod(0o755)
        icon = app / "Contents" / "Resources" / "icon.png"
        icon.write_bytes(_icon_file("png").read_bytes())
        icns = ""
        if shutil.which("sips"):
            r = subprocess.run(["sips", "-s", "format", "icns", str(icon), "--out",
                                str(app / "Contents" / "Resources" / "icon.icns")], capture_output=True)
            if r.returncode == 0:
                icns = "<key>CFBundleIconFile</key><string>icon.icns</string>"
        (app / "Contents" / "Info.plist").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n<plist version="1.0"><dict>'
            f"<key>CFBundleName</key><string>{NAME}</string><key>CFBundleExecutable</key><string>{NAME}</string>"
            "<key>CFBundleIdentifier</key><string>io.github.bayramkotan.hadronz</string>"
            "<key>CFBundlePackageType</key><string>APPL</string>" + icns + "</dict></plist>\n", encoding="utf-8")
    made.append(app)
    if "desktop" in where:
        if not dry:
            if p["desktop"].is_symlink() or p["desktop"].exists():
                p["desktop"].unlink()
            p["desktop"].symlink_to(app)
        made.append(p["desktop"])
    return made


# ---------------------------------------------------------------- dispatch
def paths():
    if sys.platform.startswith("win"):
        return windows_paths()
    if sys.platform == "darwin":
        return mac_paths()
    return linux_paths()


def create(where=("menu", "desktop"), dry=False):
    if sys.platform.startswith("win"):
        return _windows_create(where, dry)
    if sys.platform == "darwin":
        return _mac_create(where, dry)
    return _linux_create(where, dry)


def remove_all(dry=False):
    removed = []
    for key, f in paths().items():
        if f.is_symlink() or f.exists():
            removed.append(f)
            if not dry:
                if f.is_dir() and not f.is_symlink():
                    shutil.rmtree(f, ignore_errors=True)
                else:
                    f.unlink()
    return removed


def cmd_shortcut(a):
    action = a.shortcut_cmd or "create"
    if action == "list":
        rows = [(k, "yes" if (f.exists() or f.is_symlink()) else "no", str(f)) for k, f in paths().items()]
        if a.json:
            out.emit([{"kind": k, "exists": e == "yes", "path": f} for k, e, f in rows])
        else:
            prog, args = launch_command()
            out.title("hadronz shortcuts")
            out.table(["kind", "exists", "path"], rows)
            print(out.c("launches: " + " ".join([prog] + args), "grey"))
        return 0
    if action == "remove":
        removed = remove_all(a.dry_run)
        for f in removed:
            out.ok(f"removed {f}")
        if not removed:
            out.ok("no shortcuts to remove")
        return 0
    where = []
    if not a.no_menu:
        where.append("menu")
    if not a.no_desktop:
        where.append("desktop")
    try:
        made = create(tuple(where), a.dry_run)
    except Exception as e:
        out.err(f"could not create the shortcut: {e}")
        return 2
    for f in made:
        out.ok(("would create " if a.dry_run else "created ") + str(f))
    return 0
