"""`hdz config list | get | set | reset | path | edit` — the same settings the app's Settings dialog writes."""
import json
import os
import shutil
import subprocess
import sys

from ..core.i18n import LANGS, PAGES
from ..core.settings import DEFAULTS, Settings
from . import out

THEMES = ["observatory", "aurora", "bubble", "paper", "contrast"]
CHOICES = {"lang": list(LANGS), "theme": THEMES, "ui_font": ["bundled", "system"],
           "start_page": PAGES + ["glossary", "quiz"], "last_page": PAGES + ["glossary", "quiz"],
           "detector": ["cms", "atlas", "alice", "lhcb"]}
RANGES = {"scale": (0.7, 1.8), "anim": (0.1, 4.0), "pileup": (0, 200), "b_scale": (0.2, 3.0),
          "step_secs": (2.0, 60.0)}
INTERNAL = {"geometry", "last_update_check", "quiz_best"}
HELP = {"lang": "interface language", "theme": "colour theme", "scale": "text size factor",
        "ui_font": "bundled Inter or the system font", "anim": "animation speed", "start_page": "module at start",
        "restore_page": "start with the last open module", "detector": "default detector geometry",
        "pileup": "default pile-up", "b_scale": "magnetic field factor", "fisheye": "magnify the inner detector",
        "simple_first": "open concept cards in plain language", "auto_advance": "advance steps while playing",
        "step_secs": "seconds per step", "check_updates": "check PyPI once a day", "guide_visible": "guide panel",
        "last_page": "last open module"}


class ConfigError(ValueError):
    pass


def coerce(key, text):
    if key not in DEFAULTS or key in INTERNAL:
        raise ConfigError(f"unknown setting {key!r}; see: hdz config list")
    d = DEFAULTS[key]
    if isinstance(d, bool):
        t = str(text).strip().lower()
        if t in ("1", "true", "yes", "on", "evet", "açık"):
            return True
        if t in ("0", "false", "no", "off", "hayır", "kapalı"):
            return False
        raise ConfigError(f"{key} takes true or false")
    if isinstance(d, int) and not isinstance(d, bool):
        v = int(float(text))
    elif isinstance(d, float):
        v = float(text)
    else:
        v = str(text)
    if key in CHOICES and v not in CHOICES[key]:
        raise ConfigError(f"{key} must be one of: {', '.join(CHOICES[key])}")
    if key in RANGES:
        lo, hi = RANGES[key]
        if not lo <= v <= hi:
            raise ConfigError(f"{key} must be between {lo} and {hi}")
    return v


def cmd_config(a):
    s = Settings(a.settings_file) if getattr(a, "settings_file", None) else Settings()
    act = a.config_cmd or "list"
    if act == "path":
        print(s.path)
        return 0
    if act == "list":
        keys = [k for k in DEFAULTS if k not in INTERNAL]
        if a.json:
            out.emit({k: s[k] for k in keys})
            return 0
        out.title(f"hadronz settings  ({s.path})")
        rows = []
        for k in keys:
            v = s[k]
            mark = "" if v == DEFAULTS[k] else out.c(" *", "accent")
            allowed = ", ".join(CHOICES[k]) if k in CHOICES else (f"{RANGES[k][0]}–{RANGES[k][1]}" if k in RANGES
                                                                 else ("true/false" if isinstance(DEFAULTS[k], bool) else ""))
            rows.append((k, f"{v}{mark}", HELP.get(k, ""), allowed))
        out.table(["key", "value", "meaning", "allowed"], rows)
        print(out.c("* changed from the default", "grey"))
        return 0
    if act == "get":
        if a.key not in DEFAULTS:
            out.err(f"unknown setting {a.key!r}")
            return 2
        v = s[a.key]
        print(json.dumps(v, ensure_ascii=False) if a.json else v)
        return 0
    if act == "set":
        try:
            v = coerce(a.key, a.value)
        except (ConfigError, ValueError) as e:
            out.err(str(e))
            return 2
        s[a.key] = v
        s.save()
        out.ok(f"{a.key} = {v}")
        return 0
    if act == "reset":
        if a.key:
            if a.key not in DEFAULTS or a.key in INTERNAL:
                out.err(f"unknown setting {a.key!r}")
                return 2
            s[a.key] = DEFAULTS[a.key]
            out.ok(f"{a.key} = {DEFAULTS[a.key]} (default)")
        else:
            s.reset()
            out.ok("all settings are back to their defaults")
        s.save()
        return 0
    if act == "edit":
        s.save()
        editor = os.environ.get("VISUAL") or os.environ.get("EDITOR")
        if sys.platform.startswith("win"):
            cmd = [editor or "notepad", str(s.path)]
        elif sys.platform == "darwin":
            cmd = [editor, str(s.path)] if editor else ["open", "-t", str(s.path)]
        else:
            cmd = [editor or shutil.which("nano") or shutil.which("vi") or "xdg-open", str(s.path)]
        return subprocess.call(cmd)
    return 2
