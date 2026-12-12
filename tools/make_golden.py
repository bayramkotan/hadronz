"""Write tests/golden.json: reference numbers that the Node and Rust ports must reproduce."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hadronz.core import accel, events, higgs  # noqa: E402
from hadronz.core.rng import Rng  # noqa: E402


def main():
    r = Rng(42)
    rng_seq = [r.next() for _ in range(20)]
    r = Rng(7)
    samplers = {"gauss": [r.gauss(1.0, 2.0) for _ in range(5)], "expo": [r.expo(3.0) for _ in range(5)],
                "poisson_small": [r.poisson(4.5) for _ in range(8)], "poisson_big": [r.poisson(120.0) for _ in range(4)],
                "bw": [r.breit_wigner(91.188, 2.4955, 60.0, 120.0) for _ in range(5)]}
    evs = {}
    for proc in events.ORDER:
        ev = events.generate(proc, 5, 3)
        evs[proc] = {"summary": events.summary(ev),
                     "particles": [[p["key"], p["q"], *p["p4"], *p["vtx"], int(p["final"])] for p in ev.particles]}
    chain = accel.chain_table()
    hg = {}
    for ch in ("gg", "4l"):
        hist = higgs.history(ch)
        c = higgs.counts_at(hist, ch, 10.1)
        hg[ch] = {"counts_10_1": c, "z_10_1": higgs.significance(ch, c, 10.1),
                  "counts_30": higgs.counts_at(hist, ch, 30.0)}
    out = {"rng42": rng_seq, "samplers7": samplers, "events_seed5_pu3": evs,
           "chain": [{k: v for k, v in row.items() if k in ("key", "ek", "gamma", "beta", "p", "deficit", "moon_lag",
                                                             "frev", "field")} for row in chain],
           "higgs": hg}
    p = ROOT / "tests" / "golden.json"
    p.write_text(json.dumps(out, indent=0) + "\n")
    print(p, p.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
