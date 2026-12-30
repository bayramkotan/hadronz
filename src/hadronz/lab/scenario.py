"""Scenarios: one file that says which statistical model to build and what to compute with it.

A scenario is TOML, JSON or YAML (YAML needs PyYAML). Its model comes from exactly one source:

* ``[model] workspace = "file.json"`` — a pyhf / HistFactory JSON workspace, for example a published
  likelihood from HEPData;
* ``[model] counting = {...}`` — a single-bin counting experiment;
* ``[[channels]]`` — channels written out bin by bin, with samples and modifiers in the HistFactory
  vocabulary (normfactor, normsys, histosys, shapesys, staterror, lumi);
* ``[model] hadronz = {...}`` — the Higgs pseudo-data channels of the hadronz app turned into templates.

``[tasks]`` lists what to compute (fit, discovery, limit, scan, impacts) and ``[options]`` holds the
settings for each. Everything is converted to a standard pyhf workspace, which ``hadronz lab export`` writes
out, so every result can be reproduced with pyhf alone.
"""
import copy
import json
import pathlib

SCHEMA_VERSION = "1.0.0"
TASKS = ("fit", "discovery", "limit", "scan", "impacts")
DEFAULT_OPTIONS = {
    "poi": "mu",
    "calctype": "asymptotics",     # or "toybased"
    "ntoys": 2000,
    "test_stat": "qtilde",         # for limits: qtilde, q
    "cl": 0.95,
    "limit_scan": "auto",          # "auto" = root finding (TOMS 748) + CLs curves; [lo, hi, n]; None = limits only
    "scan": [0.0, 3.0, 61],        # profile likelihood scan of the POI
    "impacts_include_staterror": False,
    "seed": 1,
}
MODIFIER_TYPES = ("normfactor", "normsys", "histosys", "shapesys", "staterror", "lumi", "shapefactor")


class ScenarioError(ValueError):
    pass


def _read(path):
    p = pathlib.Path(path)
    text = p.read_text(encoding="utf-8")
    suf = p.suffix.lower()
    if suf == ".json":
        return json.loads(text)
    if suf in (".yaml", ".yml"):
        try:
            import yaml
        except ImportError as e:
            raise ScenarioError("YAML scenarios need PyYAML: pip install pyyaml") from e
        return yaml.safe_load(text)
    try:
        import tomllib
    except ImportError:                      # Python 3.10
        import tomli as tomllib
    return tomllib.loads(text)


class Scenario:
    """A parsed scenario: the pyhf workspace spec plus the tasks and options."""

    def __init__(self, raw, base_dir="."):
        self.raw = copy.deepcopy(raw)
        self.base_dir = pathlib.Path(base_dir)
        a = raw.get("analysis", {})
        self.name = a.get("name", "hadronz analysis")
        self.description = a.get("description", "")
        self.options = dict(DEFAULT_OPTIONS)
        self.options.update(raw.get("options", {}))
        if "poi" in a:
            self.options["poi"] = a["poi"]
        tasks = raw.get("tasks", {})
        if isinstance(tasks, dict):
            tasks = tasks.get("run", list(TASKS))
        bad = [t for t in tasks if t not in TASKS]
        if bad:
            raise ScenarioError(f"unknown task(s) {bad}; known: {', '.join(TASKS)}")
        self.tasks = list(tasks)
        self.spec = self._build_spec(raw)

    # ------------------------------------------------------------------ loading
    @classmethod
    def load(cls, path):
        p = pathlib.Path(path)
        return cls(_read(p), base_dir=p.parent)

    @classmethod
    def from_workspace(cls, spec, name="workspace", tasks=TASKS, **options):
        return cls({"analysis": {"name": name}, "model": {"workspace_spec": spec},
                    "tasks": {"run": list(tasks)}, "options": options})

    # ------------------------------------------------------------------ building
    def _build_spec(self, raw):
        model = raw.get("model", {})
        sources = [k for k in ("workspace", "workspace_spec", "counting", "hadronz") if k in model]
        if raw.get("channels"):
            sources.append("channels")
        if len(sources) != 1:
            raise ScenarioError("a scenario needs exactly one model source: [model] workspace, counting, "
                                f"hadronz, or [[channels]] (found: {sources or 'none'})")
        src = sources[0]
        if src == "workspace":
            spec = json.loads((self.base_dir / model["workspace"]).read_text(encoding="utf-8"))
        elif src == "workspace_spec":
            spec = copy.deepcopy(model["workspace_spec"])
        elif src == "counting":
            spec = counting_spec(**model["counting"], poi=self.options["poi"])
        elif src == "hadronz":
            from .higgs_bridge import higgs_spec
            spec = higgs_spec(poi=self.options["poi"], **model["hadronz"])
        else:
            spec = channels_spec(raw["channels"], raw.get("measurement", {}), self.options["poi"])
        spec.setdefault("version", SCHEMA_VERSION)
        if "measurements" not in spec or not spec["measurements"]:
            spec["measurements"] = [{"name": "meas", "config": {"poi": self.options["poi"], "parameters": []}}]
        self.measurement = model.get("measurement", spec["measurements"][0]["name"])
        # the POI of the workspace wins when the scenario did not name one explicitly
        meas = next(m for m in spec["measurements"] if m["name"] == self.measurement)
        if "poi" not in raw.get("options", {}) and "poi" not in raw.get("analysis", {}):
            self.options["poi"] = meas["config"]["poi"]
        return spec

    def workspace(self):
        import pyhf
        return pyhf.Workspace(self.spec)

    def model_and_data(self):
        ws = self.workspace()
        model = ws.model(measurement_name=self.measurement,
                         modifier_settings={"normsys": {"interpcode": "code4"},
                                            "histosys": {"interpcode": "code4p"}})
        return ws, model, ws.data(model)

    def summary(self):
        _ws, model, data = self.model_and_data()
        cfg = model.config
        lines = [f"{self.name}", f"  channels   {', '.join(cfg.channels)}",
                 f"  samples    {', '.join(cfg.samples)}", f"  bins       {sum(cfg.channel_nbins.values())}",
                 f"  POI        {cfg.poi_name}", f"  parameters {cfg.npars} "
                 f"({len(cfg.parameters)} sets)", f"  tasks      {', '.join(self.tasks)}"]
        return "\n".join(lines)


# ---------------------------------------------------------------------- spec builders
def counting_spec(s, b, b_unc=0.0, s_unc=0.0, observed=None, poi="mu", lumi_unc=0.0):
    """Single bin: signal s, background b with relative uncertainties; observed defaults to b (+0)."""
    sig_mods = [{"name": poi, "type": "normfactor", "data": None}]
    bkg_mods = []
    if s_unc:
        sig_mods.append({"name": "sig_norm", "type": "normsys", "data": {"hi": 1 + s_unc, "lo": 1 - s_unc}})
    if b_unc:
        bkg_mods.append({"name": "bkg_norm", "type": "normsys", "data": {"hi": 1 + b_unc, "lo": 1 - b_unc}})
    params = []
    if lumi_unc:
        sig_mods.append({"name": "lumi", "type": "lumi", "data": None})
        params.append({"name": "lumi", "auxdata": [1.0], "sigmas": [lumi_unc], "bounds": [[0.5, 1.5]],
                       "inits": [1.0]})
    obs = float(b if observed is None else observed)
    return {"channels": [{"name": "counting", "samples": [
        {"name": "signal", "data": [float(s)], "modifiers": sig_mods},
        {"name": "background", "data": [float(b)], "modifiers": bkg_mods}]}],
        "observations": [{"name": "counting", "data": [obs]}],
        "measurements": [{"name": "meas", "config": {"poi": poi, "parameters": params}}],
        "version": SCHEMA_VERSION}


def _modifier(m, nbins, sample_name):
    t = m.get("type")
    if t not in MODIFIER_TYPES:
        raise ScenarioError(f"sample {sample_name}: unknown modifier type {t!r}")
    name = m.get("name", t)
    if t in ("normfactor", "lumi", "shapefactor"):
        return {"name": name, "type": t, "data": None}
    if t == "normsys":
        if "unc" in m:
            return {"name": name, "type": t, "data": {"hi": 1 + m["unc"], "lo": 1 - m["unc"]}}
        return {"name": name, "type": t, "data": {"hi": float(m["hi"]), "lo": float(m["lo"])}}
    if t == "histosys":
        hi, lo = list(map(float, m["hi"])), list(map(float, m["lo"]))
        if len(hi) != nbins or len(lo) != nbins:
            raise ScenarioError(f"sample {sample_name}: histosys {name} needs {nbins} bins")
        return {"name": name, "type": t, "data": {"hi_data": hi, "lo_data": lo}}
    unc = list(map(float, m["unc"]))
    if len(unc) != nbins:
        raise ScenarioError(f"sample {sample_name}: {t} {name} needs {nbins} bins")
    return {"name": name, "type": t, "data": unc}


def channels_spec(channels, measurement, poi):
    spec = {"channels": [], "observations": [], "version": SCHEMA_VERSION}
    for ch in channels:
        cname = ch["name"]
        samples = []
        nb = None
        for s in ch["samples"]:
            y = list(map(float, s["yields"]))
            nb = nb or len(y)
            if len(y) != nb:
                raise ScenarioError(f"channel {cname}: samples have different numbers of bins")
            samples.append({"name": s["name"], "data": y,
                            "modifiers": [_modifier(m, nb, s["name"]) for m in s.get("modifiers", [])]})
        data = ch.get("data", "asimov_b")
        if isinstance(data, str):
            # "asimov_b": background only; "asimov_sb": signal + background at mu = 1
            with_sig = data == "asimov_sb"
            data = [sum(s["data"][i] for s in samples
                        if with_sig or not any(md["type"] == "normfactor" and md["name"] == poi
                                               for md in s["modifiers"]))
                    for i in range(nb)]
        spec["channels"].append({"name": cname, "samples": samples})
        spec["observations"].append({"name": cname, "data": list(map(float, data))})
    params = []
    for p in measurement.get("parameters", []):
        params.append(p)
    spec["measurements"] = [{"name": measurement.get("name", "meas"), "config": {"poi": poi, "parameters": params}}]
    # a lumi modifier needs its constraint in the measurement
    if any(md["type"] == "lumi" for c in spec["channels"] for s in c["samples"] for md in s["modifiers"]) \
            and not any(p["name"] == "lumi" for p in params):
        unc = float(measurement.get("lumi_unc", 0.017))
        params.append({"name": "lumi", "auxdata": [1.0], "sigmas": [unc], "bounds": [[0.5, 1.5]], "inits": [1.0]})
    return spec
