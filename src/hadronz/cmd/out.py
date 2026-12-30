"""Terminal output: colours (off for pipes, NO_COLOR and --no-color), tables, key-value lists, JSON."""
import json
import os
import sys

STATE = {"color": None, "json": False}


def color_on():
    if STATE["color"] is not None:
        return STATE["color"]
    return sys.stdout.isatty() and not os.environ.get("NO_COLOR") and os.environ.get("TERM") != "dumb"


_CODES = {"bold": "1", "dim": "2", "red": "31", "green": "32", "yellow": "33", "blue": "34", "magenta": "35",
          "cyan": "36", "grey": "90", "accent": "38;5;214"}


def c(text, *styles):
    if not color_on() or not styles:
        return str(text)
    return "\033[" + ";".join(_CODES[s] for s in styles) + "m" + str(text) + "\033[0m"


def title(text):
    print(c(text, "bold", "accent"))


def ok(text):
    print(c("✓ ", "green") + text)


def warn(text):
    print(c("! ", "yellow") + text)


def err(text):
    print(c("✗ ", "red") + text, file=sys.stderr)


def kv(pairs, width=None):
    pairs = [(k, v) for k, v in pairs if v is not None]
    w = width or max((len(k) for k, _ in pairs), default=0)
    for k, v in pairs:
        print(f"  {c(k.ljust(w), 'grey')}  {v}")


def _vis(s):
    import re
    return len(re.sub(r"\033\[[0-9;]*m", "", str(s)))


def table(headers, rows, align=None):
    rows = [[("" if x is None else str(x)) for x in r] for r in rows]
    n = len(headers)
    widths = [max([_vis(headers[i])] + [_vis(r[i]) for r in rows]) for i in range(n)]
    align = align or ["l"] * n

    def fmt(cells, head=False):
        out = []
        for i, x in enumerate(cells):
            pad = " " * (widths[i] - _vis(x))
            out.append((x + pad) if align[i] == "l" else (pad + x))
        line = "  ".join(out).rstrip()
        return c(line, "bold") if head else line
    print(fmt(headers, True))
    print(c("  ".join("─" * w for w in widths), "grey"))
    for r in rows:
        print(fmt(r))


def emit(data):
    """Print JSON (for --json); numbers that are not finite become null."""
    import math

    def clean(x):
        if isinstance(x, float) and not math.isfinite(x):
            return None
        if isinstance(x, dict):
            return {k: clean(v) for k, v in x.items()}
        if isinstance(x, (list, tuple)):
            return [clean(v) for v in x]
        return x
    print(json.dumps(clean(data), ensure_ascii=False, indent=1))


def fmt_e(gev):
    """Energy in GeV as text with a sensible unit."""
    a = abs(gev)
    if a >= 1e3:
        return f"{gev / 1e3:.4g} TeV"
    if a >= 1:
        return f"{gev:.4g} GeV"
    if a >= 1e-3:
        return f"{gev * 1e3:.4g} MeV"
    if a >= 1e-6:
        return f"{gev * 1e6:.4g} keV"
    return f"{gev * 1e9:.4g} eV"


def confirm(question, default=False, assume=None):
    if assume is not None:
        return assume
    if not sys.stdin.isatty():
        return default
    ans = input(f"{question} [{'Y/n' if default else 'y/N'}] ").strip().lower()
    return default if not ans else ans in ("y", "yes", "e", "evet")
