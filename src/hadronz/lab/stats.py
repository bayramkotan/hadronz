"""Statistical inference on a HistFactory model, done by pyhf with MINUIT.

Conventions follow the LHC statistics recommendations: profile likelihood ratio test statistics
(q0 for discovery, q̃μ for upper limits), CLs at 95 % CL, asymptotic formulae of Cowan, Cranmer, Gross and
Vitells (Eur. Phys. J. C 71 (2011) 1554) or toy experiments, expected bands from the background-only
Asimov data set, nuisance-parameter pulls and impacts on the POI (pre- and post-fit ±1σ).
"""
import math
import time

import numpy as np

from .scenario import Scenario


def _backend():
    import logging
    import pyhf
    # a fit that does not converge is handled here (retry / reported as missing); keep pyhf's log quiet
    logging.getLogger("pyhf").setLevel(logging.CRITICAL)
    pyhf.set_backend("numpy", pyhf.optimize.minuit_optimizer(verbose=0, tolerance=1e-3))
    return pyhf


def z_from_p(p):
    from scipy.stats import norm
    p = float(p)
    return float(norm.isf(p)) if 0.0 < p < 1.0 else (math.inf if p <= 0 else 0.0)


def cowan_z(s, b):
    """Median discovery significance of a counting experiment without systematics (Asimov)."""
    if s <= 0 or b <= 0:
        return 0.0
    return math.sqrt(2.0 * ((s + b) * math.log(1.0 + s / b) - s))


class Analysis:
    """All computations on one model. Results are plain dicts of floats and lists (JSON-ready)."""

    def __init__(self, scenario):
        if not isinstance(scenario, Scenario):
            scenario = Scenario.from_workspace(scenario)
        self.scenario = scenario
        self.pyhf = _backend()
        self.ws, self.model, self.data = scenario.model_and_data()
        self.opt = scenario.options
        cfg = self.model.config
        self.poi = cfg.poi_name
        self.poi_index = cfg.poi_index
        self.labels = list(cfg.par_names)
        self._fit = None

    # ------------------------------------------------------------------ helpers
    def _hypo_kwargs(self):
        kw = {"calctype": self.opt["calctype"], "test_stat": self.opt["test_stat"]}
        if self.opt["calctype"] == "toybased":
            kw["ntoys"] = int(self.opt["ntoys"])
            np.random.seed(int(self.opt["seed"]))
        return kw

    def _par_info(self):
        """(label, set name, index in set, constrained, prefit centre, prefit sigma) per parameter."""
        cfg = self.model.config
        out = []
        inits = cfg.suggested_init()
        for name in cfg.par_order:
            ps = cfg.param_set(name)
            sl = cfg.par_slice(name)
            widths = ps.width() if ps.constrained else [None] * ps.n_parameters
            for k, idx in enumerate(range(sl.start, sl.stop)):
                out.append({"label": self.labels[idx], "set": name, "index": idx, "constrained": ps.constrained,
                            "type": getattr(ps, "pdf_type", ""), "init": float(inits[idx]),
                            "sigma": None if widths[k] is None else float(widths[k])})
        return out

    # ------------------------------------------------------------------ tasks
    def fit(self):
        t0 = time.time()
        pars, corr, twice_nll = self.pyhf.infer.mle.fit(self.data, self.model, return_uncertainties=True,
                                                        return_correlations=True, return_fitted_val=True)
        pars = np.asarray(pars)
        rows = []
        for info in self._par_info():
            v, e = float(pars[info["index"], 0]), float(pars[info["index"], 1])
            row = dict(info, value=v, error=e)
            if info["constrained"] and info["sigma"]:
                row["pull"] = (v - info["init"]) / info["sigma"]
                row["constraint"] = e / info["sigma"]
            rows.append(row)
        self._fit = {"pars": pars, "twice_nll": float(twice_nll)}
        return {"poi": self.poi, "mu_hat": float(pars[self.poi_index, 0]),
                "mu_err": float(pars[self.poi_index, 1]), "twice_nll": float(twice_nll),
                "parameters": rows, "labels": self.labels,
                "correlation": np.asarray(corr).round(6).tolist(), "seconds": time.time() - t0}

    def discovery(self):
        """p0 and significance of the observed data, and the median expected for μ = 1 (Asimov)."""
        t0 = time.time()
        kw = self._hypo_kwargs()
        kw["test_stat"] = "q0"
        p0, p0_exp = self.pyhf.infer.hypotest(0.0, self.data, self.model, return_expected=True, **kw)
        return {"p0_obs": float(p0), "p0_exp": float(p0_exp), "z_obs": z_from_p(p0), "z_exp": z_from_p(p0_exp),
                "calctype": kw["calctype"], "seconds": time.time() - t0}

    def limit(self):
        """CLs upper limit on the POI with the expected median and ±1σ, ±2σ bands."""
        t0 = time.time()
        kw = self._hypo_kwargs()
        level = 1.0 - float(self.opt["cl"])
        scan = self.opt.get("limit_scan")
        if scan == "auto":
            # find the limits by root finding, then draw the CLs curves on a grid that covers them
            obs, exp = self.pyhf.infer.intervals.upper_limits.upper_limit(self.data, self.model, level=level, **kw)
            hi = 1.4 * max(float(obs), float(exp[4]))
            scan = [0.0, hi, 25]
            grid = np.linspace(0.0, hi, 25)
            _o, _e, (grid, results) = self.pyhf.infer.intervals.upper_limits.upper_limit(
                self.data, self.model, grid, level=level, return_results=True, **kw)
            curves = {"mu": grid.tolist(), "cls_obs": [float(r[0]) for r in results],
                      "cls_exp": [[float(x) for x in r[1]] for r in results]}
        elif scan:
            grid = np.linspace(float(scan[0]), float(scan[1]), int(scan[2]))
            obs, exp, (grid, results) = self.pyhf.infer.intervals.upper_limits.upper_limit(
                self.data, self.model, grid, level=level, return_results=True, **kw)
            curves = {"mu": grid.tolist(), "cls_obs": [float(r[0]) for r in results],
                      "cls_exp": [[float(x) for x in r[1]] for r in results]}
        else:
            obs, exp = self.pyhf.infer.intervals.upper_limits.upper_limit(self.data, self.model, level=level, **kw)
            curves = None
        exp = [float(x) for x in exp]
        return {"cl": float(self.opt["cl"]), "obs": float(obs), "exp": exp[2],
                "exp_m2": exp[0], "exp_m1": exp[1], "exp_p1": exp[3], "exp_p2": exp[4],
                "calctype": kw["calctype"], "test_stat": kw["test_stat"], "curves": curves,
                "seconds": time.time() - t0}

    def scan(self):
        """Profile likelihood −2 ln λ(μ) and the 68 % / 95 % intervals read from it."""
        t0 = time.time()
        lo, hi, n = self.opt["scan"]
        grid = np.linspace(float(lo), float(hi), int(n))
        if self._fit is None:
            self.fit()
        best = self._fit["twice_nll"]
        mu_hat = float(self._fit["pars"][self.poi_index, 0])
        vals = []
        for mu in grid:
            _p, tn = self.pyhf.infer.mle.fixed_poi_fit(float(mu), self.data, self.model, return_fitted_val=True)
            vals.append(max(0.0, float(tn) - best))
        res = {"mu": grid.tolist(), "dnll2": vals, "mu_hat": mu_hat}
        for name, thr in (("68", 1.0), ("95", 3.841458820694124)):
            res[f"interval_{name}"] = _crossings(grid, vals, thr, mu_hat)
        res["seconds"] = time.time() - t0
        return res

    def impacts(self):
        """Shift of μ̂ when each constrained nuisance parameter is fixed at θ̂ ± σ̂ (post-fit) and θ0 ± σ (pre-fit)."""
        t0 = time.time()
        if self._fit is None:
            self.fit()
        pars = self._fit["pars"]
        mu_hat = float(pars[self.poi_index, 0])
        init = pars[:, 0].tolist()
        fixed0 = list(self.model.config.suggested_fixed())
        rows = []
        for info in self._par_info():
            if not info["constrained"] or info["index"] == self.poi_index:
                continue
            if "staterror" in info["set"] and not self.opt["impacts_include_staterror"]:
                continue
            i = info["index"]
            post, pre = float(pars[i, 1]), info["sigma"]
            shifts = {}
            for key, val in (("post_up", pars[i, 0] + post), ("post_dn", pars[i, 0] - post),
                             ("pre_up", info["init"] + pre), ("pre_dn", info["init"] - pre)):
                p0 = list(init)
                p0[i] = float(val)
                fx = list(fixed0)
                fx[i] = True
                r = self._robust_fit(p0, fx)
                shifts[key] = None if r is None else float(r[self.poi_index]) - mu_hat
            rows.append(dict(label=info["label"], pull=(pars[i, 0] - info["init"]) / pre if pre else None,
                             constraint=post / pre if pre else None, **shifts))
        rows.sort(key=lambda r: -max(abs(r["post_up"] or 0.0), abs(r["post_dn"] or 0.0)))
        return {"mu_hat": mu_hat, "rows": rows, "seconds": time.time() - t0}

    def _robust_fit(self, init, fixed):
        """MINUIT first; if it does not converge, SciPy's SLSQP from the same start; None if both fail."""
        pyhf = self.pyhf
        try:
            return pyhf.infer.mle.fit(self.data, self.model, init_pars=init, fixed_params=fixed)
        except Exception:
            pass
        try:
            pyhf.set_backend("numpy", pyhf.optimize.scipy_optimizer())
            return pyhf.infer.mle.fit(self.data, self.model, init_pars=init, fixed_params=fixed)
        except Exception:
            return None
        finally:
            _backend()

    def run(self, tasks=None, progress=None):
        out = {"analysis": self.scenario.name, "poi": self.poi, "options": dict(self.opt),
               "model": {"channels": list(self.model.config.channels), "samples": list(self.model.config.samples),
                         "npars": self.model.config.npars,
                         "bins": int(sum(self.model.config.channel_nbins.values()))},
               "versions": versions()}
        for t in tasks or self.scenario.tasks:
            if progress:
                progress(t)
            out[t] = getattr(self, t)()
        return out


def _crossings(grid, vals, thr, mu_hat):
    """Interval [lo, hi] where the curve is below thr, by linear interpolation; None where open."""
    lo = hi = None
    for i in range(len(grid) - 1):
        a, b = vals[i] - thr, vals[i + 1] - thr
        if a * b < 0:
            x = grid[i] + (grid[i + 1] - grid[i]) * a / (a - b)
            if x < mu_hat:
                lo = float(x)
            elif hi is None:
                hi = float(x)
    return [lo, hi]


def versions():
    import importlib.metadata as md
    from .. import __version__
    v = {"hadronz": __version__}
    for pkg in ("pyhf", "iminuit", "numpy", "scipy"):
        try:
            v[pkg] = md.version(pkg)
        except md.PackageNotFoundError:
            pass
    return v
