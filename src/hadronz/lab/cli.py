"""`hadronz lab …` — run scenarios from the terminal."""
import json
import pathlib
import sys
import warnings

from . import MISSING_HINT, available
from .examples import EXAMPLES


def add_parser(sub):
    p = sub.add_parser("lab", help="statistical analysis: fits, discovery, CLs limits, scans, impacts")
    ls = p.add_subparsers(dest="lab_cmd")
    r = ls.add_parser("run", help="run a scenario (TOML, JSON or YAML)")
    r.add_argument("scenario")
    r.add_argument("-o", "--out", help="output folder (default: <scenario>_results)")
    r.add_argument("--tasks", help="comma-separated subset of: fit,discovery,limit,scan,impacts")
    r.add_argument("--toys", type=int, help="use toy experiments with this many toys instead of asymptotics")
    r.add_argument("--json", action="store_true", help="print results.json to stdout as well")
    e = ls.add_parser("example", help="write an example scenario")
    e.add_argument("name", choices=sorted(EXAMPLES))
    e.add_argument("-o", "--out", help="file to write (default: stdout)")
    i = ls.add_parser("info", help="describe the model a scenario builds")
    i.add_argument("scenario")
    x = ls.add_parser("export", help="write the scenario's model as a pyhf / HistFactory JSON workspace")
    x.add_argument("scenario")
    x.add_argument("-o", "--out", required=True)
    p.set_defaults(func=main)
    return p


def main(a):
    cmd = getattr(a, "lab_cmd", None)
    if cmd is None:
        print("usage: hadronz lab {run,example,info,export} …  (hadronz lab -h)")
        return 2
    if cmd == "example":
        text = EXAMPLES[a.name]
        if a.out:
            pathlib.Path(a.out).write_text(text, encoding="utf-8")
            print(f"wrote {a.out}")
        else:
            sys.stdout.write(text)
        return 0
    missing = available()
    if missing:
        print(f"missing package: {missing}\n{MISSING_HINT}", file=sys.stderr)
        return 3
    from . import Scenario, ScenarioError, run, write
    warnings.filterwarnings("ignore")
    try:
        sc = Scenario.load(a.scenario)
    except (OSError, ScenarioError, ValueError, KeyError) as e:
        print(f"hadronz lab: cannot read {a.scenario}: {e}", file=sys.stderr)
        return 4
    if cmd == "info":
        print(sc.summary())
        return 0
    if cmd == "export":
        pathlib.Path(a.out).write_text(json.dumps(sc.spec, indent=1), encoding="utf-8")
        print(f"wrote {a.out}")
        return 0
    if a.toys:
        sc.options.update(calctype="toybased", ntoys=a.toys)
    tasks = a.tasks.split(",") if a.tasks else None
    out = a.out or str(pathlib.Path(a.scenario).with_suffix("")) + "_results"
    print(sc.summary())
    res = run(sc, tasks, progress=lambda t: print(f"  … {t}", flush=True))
    files = write(res, out, sc.spec)
    _print(res)
    print(f"\nwrote {len(files)} files to {out}/: {', '.join(files)}")
    if a.json:
        print(json.dumps(res, indent=1))
    return 0


def _print(res):
    poi = res["poi"]
    if "fit" in res:
        f = res["fit"]
        print(f"\nfit        {poi} = {f['mu_hat']:.3f} ± {f['mu_err']:.3f}")
    if "discovery" in res:
        d = res["discovery"]
        print(f"discovery  Z_obs = {d['z_obs']:.2f} σ (p0 {d['p0_obs']:.2e})   Z_exp = {d['z_exp']:.2f} σ")
    if "limit" in res:
        u = res["limit"]
        print(f"limit      {u['cl'] * 100:.0f}% CL  obs {u['obs']:.3f}   exp {u['exp']:.3f} "
              f"[{u['exp_m1']:.3f}, {u['exp_p1']:.3f}] ±1σ  [{u['exp_m2']:.3f}, {u['exp_p2']:.3f}] ±2σ")
    if "scan" in res:
        s = res["scan"]
        f = lambda v: "open" if v is None else f"{v:.3f}"
        print(f"scan       68%: [{f(s['interval_68'][0])}, {f(s['interval_68'][1])}]   "
              f"95%: [{f(s['interval_95'][0])}, {f(s['interval_95'][1])}]")
    if "impacts" in res:
        print("impacts    " + ", ".join(f"{r['label']} {max(abs(r['post_up'] or 0), abs(r['post_dn'] or 0)):.3f}"
                                        for r in res["impacts"]["rows"][:5]))
