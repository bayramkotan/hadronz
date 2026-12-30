"""hadronz.lab — statistical analysis for research use, on standard tools (pyhf, iminuit, scipy).

Install with ``pip install "hadronz[lab]"``. Typical use::

    from hadronz import lab
    sc = lab.Scenario.load("analysis.toml")      # or lab.example("higgs")
    res = lab.run(sc)                            # fit, discovery, limit, scan, impacts
    lab.write(res, "results/", sc.spec)          # JSON, CSV, Markdown, PNG

or from the terminal: ``hadronz lab run analysis.toml -o results/``.
"""
from .scenario import Scenario, ScenarioError, TASKS  # noqa: F401

MISSING_HINT = 'hadronz lab needs: pip install "hadronz[lab]"  (pyhf, iminuit, scipy, numpy, matplotlib)'


def available():
    """None when the lab dependencies are importable, else the name of the first missing one."""
    import importlib.util
    for mod in ("pyhf", "iminuit", "scipy", "numpy"):
        if importlib.util.find_spec(mod) is None:
            return mod
    return None


def example(name):
    from .examples import EXAMPLES
    try:
        import tomllib
    except ImportError:
        import tomli as tomllib
    return Scenario(tomllib.loads(EXAMPLES[name]))


def analysis(scenario):
    from .stats import Analysis
    return Analysis(scenario)


def run(scenario, tasks=None, progress=None):
    return analysis(scenario).run(tasks, progress)


def write(results, outdir, spec=None):
    from .report import write as _w
    return _w(results, outdir, spec)
