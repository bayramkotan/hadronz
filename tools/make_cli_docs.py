"""Write docs/cli.md from the argparse tree: python tools/make_cli_docs.py"""
import argparse
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from hadronz.cli import build_parser  # noqa: E402

HEAD = ["# hdz — command reference", "",
        "`hdz` is the short name of `hadronz`; both run the same program. Without a command it opens the desktop app.",
        "Every command takes `--json` (machine-readable output), `--lang` (tr, en, az, de, fr, es, ru, ar, fa, zh) and",
        "`--no-color`. `hdz COMMAND -h` shows the same text as below; `hdz commands` prints the whole tree.", "",
        "Tab completion: `hdz completion bash --install` (also `zsh`, `fish`, `powershell`).", ""]


def walk(p, path, lines):
    for act in p._actions:
        if isinstance(act, argparse._SubParsersAction):
            helps = {c.dest: c.help for c in act._choices_actions}
            for name, sp in act.choices.items():
                full = path + [name]
                lines += [("## " if len(full) == 1 else "### ") + "`hdz " + " ".join(full) + "`", ""]
                if helps.get(name):
                    lines += [helps[name] + ".", ""]
                sp.prog = "hdz " + " ".join(full)
                lines += ["```", sp.format_help().rstrip(), "```", ""]
                walk(sp, full, lines)


def main():
    import os
    os.environ["COLUMNS"] = "100"
    lines = list(HEAD)
    walk(build_parser(), [], lines)
    (ROOT / "docs" / "cli.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
