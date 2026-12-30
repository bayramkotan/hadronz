"""The hdz command line: every command runs, --json is valid, settings / shortcuts / update behave."""
import io
import json
import sys

import pytest

from hadronz.cli import build_parser, main

JSON_COMMANDS = [
    "particle H", "particle --kind quark", "particle --search higgs", "chain", "chain --ions", "ring",
    "ring --particle e --energy 104.5 --rho 3026", "event --process z_mumu --seed 2", "event --list",
    "higgs --lumi 10.1", "higgs --lumi 30 --channels gg,4l", "decay B0 --p 20 --distance 0.01", "decay e-",
    "feynman", "feynman beta", "qcd alphas", "qcd pdf --x 0.1 0.3", "qcd lumi --sqrt-s 100 --mass 1000",
    "cp", "cp --meson Bs --t 0.5 1", "nu", "nu experiments", "nu --source e --anti --L 52.5 --E 0.004",
    "future", "future fcc-ee", "future field --sqrt-s 85", "lesson", "lesson higgs", "lesson lab --step 2",
    "concept", "concept search higgs", "concept show cls", "glossary", "quiz --list", "config list",
    "shortcut list", "paths", "version", "doctor --offline", "commands"]


@pytest.fixture(autouse=True)
def isolated(tmp_path, monkeypatch):
    home = tmp_path / "home"
    home.mkdir()
    for k, v in (("HOME", home), ("XDG_CONFIG_HOME", home / ".config"), ("XDG_DATA_HOME", home / ".local/share"),
                 ("APPDATA", home / "AppData/Roaming"), ("LOCALAPPDATA", home / "AppData/Local")):
        monkeypatch.setenv(k, str(v))
    monkeypatch.setenv("NO_COLOR", "1")
    return home


@pytest.mark.parametrize("cmd", JSON_COMMANDS)
def test_json_output(cmd, capsys):
    assert main(cmd.split() + ["--json"]) == 0
    json.loads(capsys.readouterr().out)


@pytest.mark.parametrize("cmd", JSON_COMMANDS)
def test_text_output(cmd, capsys):
    assert main(cmd.split()) == 0
    assert capsys.readouterr().out.strip()


def test_unknown_inputs(capsys):
    assert main(["particle", "nonsense"]) == 2
    assert main(["decay", "nonsense"]) == 2
    assert main(["lesson", "nonsense"]) == 2
    assert main(["concept", "show", "nonsense"]) == 2
    assert main(["particle", "H", "--lang", "xx"]) == 2
    with pytest.raises(SystemExit):
        main(["no-such-command"])


def test_config_roundtrip(capsys):
    assert main(["config", "set", "lang", "en"]) == 0
    assert main(["config", "set", "pileup", "40"]) == 0
    assert main(["config", "set", "fisheye", "off"]) == 0
    capsys.readouterr()
    assert main(["config", "get", "lang", "--json"]) == 0
    assert json.loads(capsys.readouterr().out) == "en"
    assert main(["config", "list", "--json"]) == 0
    d = json.loads(capsys.readouterr().out)
    assert d["pileup"] == 40 and d["fisheye"] is False
    assert main(["config", "set", "lang", "klingon"]) == 2
    assert main(["config", "set", "pileup", "9999"]) == 2
    assert main(["config", "set", "geometry", "x"]) == 2
    assert main(["config", "reset", "lang"]) == 0
    assert main(["config", "reset"]) == 0
    capsys.readouterr()
    assert main(["config", "get", "pileup"]) == 0
    assert capsys.readouterr().out.strip() == "12"


def test_language_follows_settings(capsys):
    main(["config", "set", "lang", "en"])
    capsys.readouterr()
    main(["concept", "show", "cls", "--json"])
    assert json.loads(capsys.readouterr().out)["title"] == "CLs method"
    main(["concept", "show", "cls", "--json", "--lang", "tr"])
    assert json.loads(capsys.readouterr().out)["title"] == "CLs yöntemi"


@pytest.mark.skipif(not sys.platform.startswith("linux"), reason="freedesktop shortcuts")
def test_shortcuts_linux(isolated, capsys):
    assert main(["shortcut", "create"]) == 0
    entry = isolated / ".local/share/applications/hadronz.desktop"
    assert entry.exists() and "Exec=" in entry.read_text()
    assert (isolated / "Desktop/hadronz.desktop").exists()
    assert main(["shortcut", "list", "--json"]) == 0
    capsys.readouterr()
    assert main(["shortcut", "remove"]) == 0
    assert not entry.exists()
    assert main(["shortcut", "create", "--no-desktop"]) == 0
    assert entry.exists() and not (isolated / "Desktop/hadronz.desktop").exists()


def test_update_paths(monkeypatch, capsys):
    from hadronz import __version__
    from hadronz.cmd import install
    from hadronz.core import updates
    major, minor, patch = (int(x) for x in __version__.split("."))
    monkeypatch.setattr(updates, "latest", lambda timeout=6.0: f"{major}.{minor}.{patch + 1}")
    assert main(["update", "--check"]) == 10
    monkeypatch.setattr(updates, "latest", lambda timeout=6.0: __version__)
    assert main(["update", "--check"]) == 0
    monkeypatch.setattr(updates, "latest", lambda timeout=6.0: f"{major}.{minor}.{patch + 1}")
    monkeypatch.setattr(install, "method", lambda: "pip")
    assert main(["update", "-y", "--dry-run"]) == 0
    out = capsys.readouterr().out
    assert "pip install --upgrade hadronz" in out
    monkeypatch.setattr(install, "method", lambda: "editable")
    assert main(["update", "-y"]) == 0
    assert "git pull" in capsys.readouterr().out
    assert main(["uninstall", "--dry-run"]) == 0


@pytest.mark.parametrize("shell", ["bash", "zsh", "fish", "powershell"])
def test_completion(shell, capsys):
    assert main(["completion", shell]) == 0
    text = capsys.readouterr().out
    assert "lab" in text and "shortcut" in text and "update" in text


def test_completion_tree_covers_every_command():
    from hadronz.cmd.completion import tree
    t = tree(build_parser())
    for path in (("lab", "run"), ("config", "set"), ("shortcut", "create"), ("qcd", "alphas"), ("session", "info")):
        assert path in t


def test_quiz_interactive(monkeypatch, capsys):
    monkeypatch.setattr(sys, "stdin", io.StringIO("a\nb\nc\n"))
    assert main(["quiz", "--topic", "lab", "--seed", "1", "--lang", "en"]) == 0
    out = capsys.readouterr().out
    assert "/ 3" in out


def test_alpha_s_one_loop():
    from hadronz.core import frontier as F
    assert F.alpha_s(91.188) == pytest.approx(0.118, abs=1e-4)
    assert F.alpha_s(1000.0) == pytest.approx(0.0877, abs=2e-3)
    assert F.alpha_s(10.0) == pytest.approx(0.173, abs=5e-3)


def test_theme_list_matches_app():
    pytest.importorskip("PySide6")
    from hadronz.cmd.config import THEMES
    from hadronz.ui.theme import THEME_ORDER
    assert THEMES == THEME_ORDER


def test_screenshot_and_report(tmp_path, monkeypatch):
    pytest.importorskip("PySide6")
    monkeypatch.setenv("QT_QPA_PLATFORM", "offscreen")
    png, pdf = tmp_path / "s.png", tmp_path / "r.pdf"
    assert main(["screenshot", "complex", "--step", "3", "-o", str(png), "--clean", "--ticks", "5"]) == 0
    assert png.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
    assert main(["report", "decay", "-o", str(pdf), "--clean", "--ticks", "2"]) == 0
    assert pdf.read_bytes()[:4] == b"%PDF"
