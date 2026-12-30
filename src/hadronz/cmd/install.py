"""How hadronz is installed, and `hdz update` / `hdz uninstall`."""
import importlib.metadata as md
import json
import os
import pathlib
import platform
import shutil
import subprocess
import sys
import urllib.request

from .. import __version__
from ..core import updates
from . import out

RELEASES_API = "https://api.github.com/repos/bayramkotan/hadronz/releases/latest"


def method():
    """'frozen' (portable build), 'pipx', 'editable' (source checkout), 'pip' or 'source' (not installed)."""
    if updates.frozen():
        return "frozen"
    try:
        dist = md.distribution("hadronz")
    except md.PackageNotFoundError:
        return "source"
    try:
        direct = dist.read_text("direct_url.json")
        if direct and json.loads(direct).get("dir_info", {}).get("editable"):
            return "editable"
    except Exception:
        pass
    if "pipx" in pathlib.Path(sys.prefix).as_posix().split("/"):
        return "pipx"
    return "pip"


def source_dir():
    """The repository folder for editable / source runs (it holds pyproject.toml)."""
    here = pathlib.Path(__file__).resolve()
    for p in here.parents:
        if (p / "pyproject.toml").exists() and (p / "src" / "hadronz").exists():
            return p
    return None


def has_lab():
    from ..lab import available
    return available() is None


def pip_cmd(spec, pre=False):
    cmd = [sys.executable, "-m", "pip", "install", "--upgrade", spec]
    if pre:
        cmd.append("--pre")
    return cmd


def _run(cmd, dry):
    print(out.c("$ " + " ".join(cmd), "grey"))
    if dry:
        return 0
    p = subprocess.run(cmd)
    if p.returncode != 0 and cmd[1:3] == ["-m", "pip"]:
        # PEP 668 environments refuse plain pip; retry with the flag pip itself suggests
        p2 = subprocess.run(cmd + ["--break-system-packages"])
        return p2.returncode
    return p.returncode


def release_asset_name():
    system = {"Windows": "windows", "Darwin": "macos"}.get(platform.system(), "linux")
    return system, platform.machine().lower()


def cmd_update(a):
    m = method()
    try:
        latest = updates.latest()
    except Exception as e:
        latest = None
        if not a.json:
            out.warn(f"cannot reach PyPI: {e}")
    target = a.to or latest
    newer = bool(latest) and updates.is_newer(latest)
    info = {"installed": __version__, "latest": latest, "update_available": newer, "method": m,
            "lab": has_lab(), "target": target}
    if a.json:
        out.emit(info)
        return 0 if latest else 1
    out.title("hadronz update")
    out.kv([("installed", __version__), ("latest on PyPI", latest or "unknown"), ("install method", m),
            ("lab packages", "yes" if info["lab"] else "no")])
    if a.check:
        if newer:
            out.warn(f"version {latest} is available — run: hdz update")
            return 10
        out.ok("up to date" if latest else "could not check")
        return 0 if latest else 1
    if not newer and not a.to and not a.force and not (a.lab and not info["lab"]):
        out.ok("already the newest version")
        return 0
    lab = a.lab or info["lab"]
    spec = "hadronz[lab]" if lab else "hadronz"
    if a.to:
        spec += f"=={a.to}"
    if m == "frozen":
        system, arch = release_asset_name()
        out.warn("this is a portable build; download the new archive from the GitHub release:")
        print(f"  {updates.REPO_URL}/releases/latest   (hadronz-{latest or '<version>'}-{system}-{arch})")
        if a.download:
            return download_release(a.dry_run)
        return 0
    if m == "editable":
        src = source_dir()
        out.warn("hadronz runs from a source checkout; update the checkout instead:")
        print(f"  cd {src}" if src else "")
        print("  git pull")
        return 0
    if m == "source":
        out.warn("hadronz is not installed as a package; install it with:")
        print(f"  {sys.executable} -m pip install \"{spec}\"")
        return 0
    if not out.confirm(f"update hadronz {__version__} → {target or 'latest'}?", True, True if a.yes else None):
        return 1
    if m == "pipx":
        cmd = ["pipx", "install", "--force", spec] if (a.to or lab) else ["pipx", "upgrade", "hadronz"]
        if shutil.which("pipx") is None:
            out.err("pipx is not on PATH")
            return 2
    else:
        cmd = pip_cmd(spec, a.pre)
    rc = _run(cmd, a.dry_run)
    if rc == 0:
        out.ok("done — restart hadronz to use the new version")
    else:
        out.err(f"the update command failed (exit code {rc})")
    return rc


def download_release(dry):
    req = urllib.request.Request(RELEASES_API, headers={"User-Agent": f"hadronz/{__version__}",
                                                        "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        rel = json.loads(r.read().decode("utf-8"))
    system, arch = release_asset_name()
    asset = next((x for x in rel.get("assets", []) if x["name"].startswith("hadronz-") and system in x["name"]
                  and arch.replace("amd64", "x86_64") in x["name"].replace("amd64", "x86_64")
                  and "gui" not in x["name"] and "web" not in x["name"]), None)
    if asset is None:
        out.err(f"no portable build for {system}-{arch} in {rel.get('tag_name')}")
        return 2
    dest = pathlib.Path.home() / "Downloads" / asset["name"]
    print(f"  {asset['browser_download_url']} → {dest}")
    if dry:
        return 0
    dest.parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(asset["browser_download_url"], dest)
    out.ok(f"downloaded {dest}")
    return 0


def cmd_uninstall(a):
    from . import shortcut
    from ..core.settings import config_dir
    m = method()
    removed = shortcut.remove_all(dry=a.dry_run)
    for p in removed:
        out.ok(f"removed shortcut {p}")
    if a.purge:
        cfg = config_dir()
        if cfg.exists():
            print(out.c(f"remove {cfg}", "grey"))
            if not a.dry_run:
                shutil.rmtree(cfg, ignore_errors=True)
            out.ok("removed settings")
    if m in ("pip", "pipx"):
        cmd = ["pipx", "uninstall", "hadronz"] if m == "pipx" else [sys.executable, "-m", "pip", "uninstall", "-y", "hadronz"]
        if out.confirm("uninstall the hadronz package now?", False, True if a.yes else None):
            return _run(cmd, a.dry_run)
        print("  to remove the package: " + " ".join(cmd))
    elif m == "frozen":
        print(f"  portable build: delete the folder {pathlib.Path(sys.executable).parent}")
    else:
        print("  source checkout: delete the folder yourself if you no longer need it")
    return 0


def environment():
    """Everything `hdz doctor` and `hdz version --verbose` report."""
    env = {"hadronz": __version__, "python": platform.python_version(), "executable": sys.executable,
           "platform": f"{platform.system()} {platform.release()} ({platform.machine()})", "method": method()}
    for pkg in ("PySide6", "pyhf", "iminuit", "scipy", "numpy", "matplotlib"):
        try:
            env[pkg] = md.version(pkg)
        except md.PackageNotFoundError:
            env[pkg] = None
    env["hdz_on_path"] = shutil.which("hdz")
    env["hadronz_on_path"] = shutil.which("hadronz")
    env["display"] = bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")) \
        if sys.platform.startswith("linux") else True
    return env
