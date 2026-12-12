"""User settings, stored as JSON in the platform config directory."""
import json
import os
import sys
from pathlib import Path

DEFAULTS = {
    "lang": "tr",
    "theme": "observatory",
    "scale": 1.0,
    "ui_font": "bundled",
    "anim": 1.0,
    "start_page": "sm",
    "restore_page": True,
    "last_page": "sm",
    "detector": "cms",
    "pileup": 12,
    "b_scale": 1.0,
    "fisheye": True,
    "simple_first": False,
    "auto_advance": True,
    "step_secs": 9.0,
    "check_updates": True,
    "last_update_check": 0,
    "guide_visible": True,
    "geometry": None,
    "quiz_best": {},
}


def config_dir() -> Path:
    if sys.platform.startswith("win"):
        base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support"
    else:
        base = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return base / "hadronz"


class Settings(dict):
    def __init__(self, path=None):
        super().__init__(DEFAULTS)
        self.path = Path(path) if path else config_dir() / "settings.json"
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                for k, v in data.items():
                    if k in DEFAULTS:
                        self[k] = v
        except Exception:
            pass

    def save(self):
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(json.dumps(dict(self), indent=1, ensure_ascii=False), encoding="utf-8")
        except Exception:
            pass

    def reset(self):
        keep = {k: self[k] for k in ("geometry", "last_update_check", "quiz_best")}
        self.clear()
        self.update(DEFAULTS)
        self.update(keep)
