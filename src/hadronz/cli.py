"""Command line: `hdz` (short) or `hadronz`. Without a command it opens the desktop app.

Every part of hadronz is reachable from here: the app (any module, step, language, theme, session), updates,
shortcuts, settings, diagnostics, the physics calculators, lessons, glossary and quiz, headless screenshots and
PDF reports, the web edition, the statistics lab and shell completion. `hdz commands` prints the whole tree.
"""
import argparse
import sys

from . import __version__

EXAMPLES = """examples:
  hdz                                   open the app
  hdz gui --page higgs --step 4 --lang en
  hdz update                            update to the newest version (hdz update --check only checks)
  hdz shortcut create                   menu + desktop shortcut
  hdz particle H                        PDG data for the Higgs boson
  hdz ring --energy 6800                LHC numbers at 6.8 TeV
  hdz nu --source mu --L 295 --E 0.6    T2K oscillation probabilities
  hdz lab run analysis.toml             likelihood analysis (pip install "hadronz[lab]")
  hdz screenshot detector --step 9 -o detector.png
  hdz completion bash --install         tab completion
  hdz commands                          every command and option
"""


def _common():
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("--json", action="store_true", help="machine-readable JSON output")
    p.add_argument("--lang", help="language for texts (tr, en, az, de, fr, es, ru, ar, fa, zh)")
    p.add_argument("--no-color", action="store_true", help="no ANSI colours")
    return p


def build_parser():
    from .cmd import app, completion, config, install, learn, media, physics, shortcut
    from .core.events import PROCESSES
    from .core.frontier import B_MESONS
    from .lab.cli import add_parser as add_lab

    common = _common()
    ap = argparse.ArgumentParser(prog="hdz", description="hadronz — particle physics, CERN and the LHC: "
                                 "learn by simulation, analyse like the experiments.",
                                 epilog=EXAMPLES, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--version", action="version", version=f"hadronz {__version__}")
    sub = ap.add_subparsers(dest="cmd", metavar="COMMAND")

    def add(name, func, help_, **kw):
        p = sub.add_parser(name, help=help_, description=help_, parents=[common], **kw)
        p.set_defaults(func=func)
        return p

    # ---------------------------------------------------------------- app
    p = add("gui", app.cmd_gui, "open the desktop app (the default without a command)")
    p.add_argument("--page", help="module to open: sm, hadron, complex, ring, detector, higgs, feynman, decay, qcd, "
                                  "cp, neutrino, future, lab, glossary, quiz")
    p.add_argument("--step", type=int, help="lesson step (1 = first)")
    p.add_argument("--theme", choices=config.THEMES, help="theme for this run")
    p.add_argument("--session", help="open a .hadronz session file")
    p.add_argument("--fullscreen", action="store_true")
    p = add("version", app.cmd_version, "show the version (--verbose: Python, packages, install method)")
    p.add_argument("-v", "--verbose", action="store_true")
    p = add("doctor", app.cmd_doctor, "check the installation and suggest fixes")
    p.add_argument("--offline", action="store_true", help="do not contact PyPI")
    p = add("paths", app.cmd_paths, "where settings, the package and the shortcuts live")
    p = add("open", app.cmd_open, "open a project page in the browser")
    p.add_argument("target", choices=sorted(app.LINKS))
    p.add_argument("--print-only", action="store_true", help="only print the address")

    # ---------------------------------------------------------------- install
    p = add("update", install.cmd_update, "update hadronz (pip, pipx; tells what to do for portable builds and "
                                          "source checkouts)")
    p.add_argument("--check", action="store_true", help="only check (exit code 10 when a newer version exists)")
    p.add_argument("--lab", action="store_true", help="also install the statistics lab packages")
    p.add_argument("--to", metavar="VERSION", help="install this exact version (also older ones)")
    p.add_argument("--pre", action="store_true", help="allow pre-releases")
    p.add_argument("--force", action="store_true", help="reinstall even when up to date")
    p.add_argument("-y", "--yes", action="store_true", help="do not ask")
    p.add_argument("--download", action="store_true", help="portable build: download the new archive to Downloads")
    p.add_argument("--dry-run", action="store_true", help="show the commands without running them")
    p = add("uninstall", install.cmd_uninstall, "remove shortcuts (and with --purge the settings), then the package")
    p.add_argument("--purge", action="store_true", help="also delete the settings folder")
    p.add_argument("-y", "--yes", action="store_true")
    p.add_argument("--dry-run", action="store_true")

    p = add("shortcut", shortcut.cmd_shortcut, "menu and desktop shortcuts (create, remove, list)")
    ss = p.add_subparsers(dest="shortcut_cmd", metavar="ACTION")
    for name, h in (("create", "create the shortcuts (default)"), ("remove", "remove them"), ("list", "show them")):
        q = ss.add_parser(name, help=h, parents=[common])
        if name == "create":
            q.add_argument("--no-desktop", action="store_true", help="only the application menu / Start menu")
            q.add_argument("--no-menu", action="store_true", help="only the desktop")
        q.add_argument("--dry-run", action="store_true")
    p.add_argument("--no-desktop", action="store_true", help=argparse.SUPPRESS)
    p.add_argument("--no-menu", action="store_true", help=argparse.SUPPRESS)
    p.add_argument("--dry-run", action="store_true", help=argparse.SUPPRESS)

    p = add("config", config.cmd_config, "settings: list, get, set, reset, path, edit")
    cs = p.add_subparsers(dest="config_cmd", metavar="ACTION")
    cs.add_parser("list", help="all settings (default)", parents=[common])
    q = cs.add_parser("get", help="one setting", parents=[common])
    q.add_argument("key")
    q = cs.add_parser("set", help="change a setting, e.g. hdz config set lang en", parents=[common])
    q.add_argument("key")
    q.add_argument("value")
    q = cs.add_parser("reset", help="back to the default (one key or all)", parents=[common])
    q.add_argument("key", nargs="?")
    cs.add_parser("path", help="the settings file", parents=[common])
    cs.add_parser("edit", help="open the settings file in an editor", parents=[common])

    # ---------------------------------------------------------------- physics
    p = add("particle", physics.cmd_particle, "particle data (PDG 2024): one particle, a list, a kind or a search")
    p.add_argument("key", nargs="?", help="e.g. H, mu-, B0, Upsilon; 'list' for all")
    p.add_argument("--kind", choices=["quark", "lepton", "gauge", "scalar", "meson", "baryon"])
    p.add_argument("--search", metavar="TEXT")
    p = add("chain", physics.cmd_chain, "CERN accelerator chain: energy, γ, speed, revolution frequency, field")
    p.add_argument("--ions", action="store_true", help="lead ions: Linac3 → LEIR → PS → SPS → LHC")
    p = add("ring", physics.cmd_ring, "storage-ring calculator: field, revolution, synchrotron loss, luminosity, pile-up")
    p.add_argument("--energy", type=float, default=6800.0, help="beam energy in GeV (default 6800)")
    p.add_argument("--particle", choices=["p", "e"], default="p")
    p.add_argument("--rho", type=float, default=2803.95, help="bending radius in m (LHC 2803.95)")
    p.add_argument("--circumference", type=float, default=26658.883, help="in m (LHC 26658.883)")
    p.add_argument("--protons", type=float, default=1.2e11, help="protons per bunch")
    p.add_argument("--bunches", type=int, default=2464)
    p.add_argument("--emittance", type=float, default=2.5, help="normalised emittance in μm")
    p.add_argument("--beta-star", type=float, default=0.30, help="β* in m")
    p.add_argument("--crossing", type=float, default=320.0, help="full crossing angle in μrad")
    p = add("event", physics.cmd_event, "generate one collision and reconstruct it in a detector")
    p.add_argument("--process", default="h_gg", choices=sorted(PROCESSES))
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--pileup", type=int, default=0)
    p.add_argument("--detector", default="cms", choices=["cms", "atlas", "alice", "lhcb"])
    p.add_argument("--list", action="store_true", help="list the processes and cross-sections")
    p = add("higgs", physics.cmd_higgs, "Higgs pseudo-data: significance per channel, combination, mass fit")
    p.add_argument("--lumi", type=float, default=10.1, help="integrated luminosity in fb⁻¹ (≤ 30)")
    p.add_argument("--channels", help="comma-separated: gg,4l,ww,tautau,bb")
    p = add("decay", physics.cmd_decay, "lifetime, time dilation and decay length of a particle at a momentum")
    p.add_argument("key")
    p.add_argument("--p", type=float, default=10.0, help="momentum in GeV (default 10)")
    p.add_argument("--distance", type=float, help="also: fraction surviving after this many metres")
    p = add("feynman", physics.cmd_feynman, "Feynman diagrams in the app: list, or one diagram's lines")
    p.add_argument("key", nargs="?")
    p = add("qcd", physics.cmd_qcd, "QCD: running αs, parton densities, gluon–gluon luminosity ratio")
    qs = p.add_subparsers(dest="qcd_cmd", metavar="ACTION", required=True)
    q = qs.add_parser("alphas", help="αs at scales Q", parents=[common])
    q.add_argument("--q", type=float, nargs="*", help="scales in GeV")
    q = qs.add_parser("pdf", help="x·f(x) of valence, gluon and sea", parents=[common])
    q.add_argument("--x", type=float, nargs="*")
    q = qs.add_parser("lumi", help="how much more often a mass is made at a bigger collider", parents=[common])
    q.add_argument("--sqrt-s", type=float, default=100.0, help="collider energy in TeV")
    q.add_argument("--mass", type=float, default=125.0, help="final-state mass in GeV")
    p = add("cp", physics.cmd_cp, "B-meson mixing and the time-dependent CP asymmetry")
    p.add_argument("--meson", choices=sorted(B_MESONS), default="B0")
    p.add_argument("--t", type=float, nargs="*", help="proper times in ps")
    p = add("nu", physics.cmd_nu, "neutrino oscillations: probabilities at L and E, or the real experiments")
    p.add_argument("nu_cmd", nargs="?", choices=["osc", "experiments"], default="osc")
    p.add_argument("--source", choices=["e", "mu", "tau"], default="mu")
    p.add_argument("--L", type=float, default=295.0, help="baseline in km")
    p.add_argument("--E", type=float, default=0.6, help="energy in GeV")
    p.add_argument("--anti", action="store_true", help="antineutrinos")
    p.add_argument("--inverted", action="store_true", help="inverted mass ordering")
    p = add("future", physics.cmd_future, "future colliders: comparison, FCC-ee synchrotron loss, dipole field")
    p.add_argument("future_cmd", nargs="?", choices=["colliders", "fcc-ee", "field"], default="colliders")
    p.add_argument("--sqrt-s", type=float, default=100.0, help="for field: collision energy in TeV")
    p.add_argument("--rho", type=float, default=10760.0, help="for field: bending radius in m")

    # ---------------------------------------------------------------- learning
    p = add("lesson", learn.cmd_lesson, "read the lessons in the terminal (list, a module, one step)")
    p.add_argument("page", nargs="?")
    p.add_argument("--step", type=int)
    p = add("concept", learn.cmd_concept, "glossary: list, search, show")
    cc = p.add_subparsers(dest="concept_cmd", metavar="ACTION")
    cc.add_parser("list", help="all concepts (default)", parents=[common])
    q = cc.add_parser("search", help="search titles and texts", parents=[common])
    q.add_argument("text")
    q = cc.add_parser("show", help="one concept", parents=[common])
    q.add_argument("key")
    q.add_argument("--simple", action="store_true", help="the plain-language version")
    p = add("glossary", learn.cmd_concept, "all concepts (same as: hdz concept list)")
    p.set_defaults(concept_cmd="list")
    p = add("quiz", learn.cmd_quiz, "interactive quiz in the terminal")
    p.add_argument("--topic", help="module key, e.g. higgs, lab (see --list)")
    p.add_argument("-n", type=int, default=10, help="number of questions (0 = all)")
    p.add_argument("--seed", type=int, help="fixed order")
    p.add_argument("--list", action="store_true", help="topics and question counts")

    # ---------------------------------------------------------------- media
    for name, func, h in (("screenshot", media.cmd_screenshot, "PNG of a module at a lesson step (no window needed)"),
                          ("report", media.cmd_report, "PDF lesson report of a module (no window needed)")):
        p = add(name, func, h)
        p.add_argument("page")
        p.add_argument("--step", type=int)
        p.add_argument("-o", "--output")
        p.add_argument("--theme", choices=config.THEMES)
        p.add_argument("--size", help="window size, e.g. 1920x1080")
        p.add_argument("--ticks", type=int, default=40, help="animation frames to run before capturing")
        p.add_argument("--offscreen", action="store_true", help="force off-screen rendering")
        p.add_argument("--clean", action="store_true", help="ignore your settings (default look)")
        if name == "screenshot":
            p.add_argument("--canvas-only", action="store_true", help="only the module's drawing")
    p = add("session", media.cmd_session, "lesson sessions (.hadronz): info, open")
    se = p.add_subparsers(dest="session_cmd", metavar="ACTION", required=True)
    q = se.add_parser("info", help="what a session file holds", parents=[common])
    q.add_argument("file")
    q = se.add_parser("open", help="open it in the app", parents=[common])
    q.add_argument("file")
    p = add("web", media.cmd_web, "web edition: open it, or build it from a source checkout")
    p.add_argument("web_cmd", nargs="?", choices=["open", "build"], default="open")
    p.add_argument("-o", "--output", help="build: output folder")
    p.add_argument("--open", action="store_true", help="build: open the result")
    p.add_argument("--print-only", action="store_true")

    # ---------------------------------------------------------------- lab, shell
    lab = add_lab(sub)
    lab.description = "statistics lab: likelihood fits, discovery, CLs limits, scans, impacts (pyhf)"
    p = add("completion", None, "shell completion: bash, zsh, fish, powershell")
    p.add_argument("shell", choices=sorted(completion.GEN))
    p.add_argument("--install", action="store_true", help="write it where the shell loads it")
    p.set_defaults(func=lambda a: completion.cmd_completion(a, ap))
    p = add("commands", None, "every command and option")
    p.set_defaults(func=lambda a: print_tree(ap, a))
    return ap


def print_tree(ap, a):
    from .cmd import completion, out
    t = completion.tree(ap)
    if a.json:
        out.emit({" ".join(k) or "hdz": {"subcommands": [n for n, _ in v["subs"]], "options": v["opts"]}
                  for k, v in t.items()})
        return 0
    helps = {}
    for path, node in t.items():
        for name, h in node["subs"]:
            helps[path + (name,)] = h
    for path in sorted(t):
        if not path:
            continue
        node = t[path]
        indent = "  " * (len(path) - 1)
        opts = [o for o in node["opts"] if o not in ("--help", "--json", "--lang", "--no-color")]
        line = f"{indent}{out.c(path[-1], 'bold')}"
        if helps.get(path):
            line += out.c(f"  {helps[path]}", "grey")
        print(line)
        if opts:
            print(f"{indent}  {out.c(' '.join(opts), 'cyan')}")
    print(out.c("\nall commands also take --json, --lang and --no-color · hdz COMMAND -h for details", "grey"))
    return 0


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    ap = build_parser()
    if not argv:
        from .cmd.app import cmd_gui
        return cmd_gui(argparse.Namespace())
    a = ap.parse_args(argv)
    from .cmd import out
    if getattr(a, "no_color", False):
        out.STATE["color"] = False
    from .core import i18n
    from .core.settings import Settings
    lang = getattr(a, "lang", None) or Settings().get("lang", "tr")
    if lang not in i18n.LANGS:
        out.err(f"unknown language {lang!r}; choose from: {', '.join(i18n.LANGS)}")
        return 2
    a.ui_lang = lang
    a.content_lang = i18n.content_lang(lang)
    if getattr(a, "json", None) is None:
        a.json = False
    if a.cmd == "lab":
        return a.func(a)
    try:
        return a.func(a) or 0
    except KeyboardInterrupt:
        print()
        return 130
    except BrokenPipeError:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
