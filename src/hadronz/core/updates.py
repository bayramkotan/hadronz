"""Ask PyPI for the newest hadronz version and, for pip installs, upgrade in place."""
import json
import subprocess
import sys
import urllib.request

from .. import __version__

PYPI_URL = "https://pypi.org/pypi/hadronz/json"
REPO_URL = "https://github.com/bayramkotan/hadronz"
WEB_URL = "https://bayramkotan.github.io/hadronz/"


def parse(v):
    out = []
    for part in str(v).split("."):
        num = ""
        for ch in part:
            if ch.isdigit():
                num += ch
            else:
                break
        out.append(int(num or 0))
    return tuple(out)


def latest(timeout=6.0):
    req = urllib.request.Request(PYPI_URL, headers={"User-Agent": f"hadronz/{__version__}"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read().decode("utf-8"))
    return data["info"]["version"]


def is_newer(remote, local=__version__):
    return parse(remote) > parse(local)


def frozen():
    return bool(getattr(sys, "frozen", False))


def upgrade_command():
    return [sys.executable, "-m", "pip", "install", "--upgrade", "hadronz"]


def upgrade():
    """Run pip; returns (ok, output)."""
    try:
        p = subprocess.run(upgrade_command(), capture_output=True, text=True, timeout=600)
        out = (p.stdout or "") + (p.stderr or "")
        if p.returncode != 0 and "externally-managed" in out:
            p = subprocess.run(upgrade_command() + ["--break-system-packages"], capture_output=True,
                               text=True, timeout=600)
            out = (p.stdout or "") + (p.stderr or "")
        return p.returncode == 0, out[-2000:]
    except Exception as e:  # pragma: no cover - depends on the machine
        return False, str(e)
