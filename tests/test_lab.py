"""Statistics Lab: results checked against closed formulae and against pyhf called directly."""
import json
import math
import warnings

import pytest

pyhf = pytest.importorskip("pyhf")
pytest.importorskip("iminuit")

from hadronz import lab  # noqa: E402
from hadronz.lab import stats  # noqa: E402
from hadronz.lab.examples import EXAMPLES  # noqa: E402
from hadronz.lab.scenario import Scenario, ScenarioError, counting_spec  # noqa: E402

warnings.filterwarnings("ignore")


def test_discovery_matches_cowan_formula():
    # no systematics: the Asimov significance has a closed form (Cowan et al. 2011, eq. 97)
    for s, b in ((10.0, 50.0), (5.0, 2.0), (30.0, 400.0)):
        sc = Scenario({"model": {"counting": {"s": s, "b": b, "observed": s + b}}, "tasks": {"run": ["discovery"]}})
        d = lab.run(sc)["discovery"]
        assert d["z_exp"] == pytest.approx(stats.cowan_z(s, b), rel=1e-4)
        assert d["z_obs"] == pytest.approx(stats.cowan_z(s, b), rel=1e-4)


def test_limit_matches_pyhf_directly():
    spec = counting_spec(s=12.0, b=50.0, b_unc=0.1, observed=55)
    sc = Scenario({"model": {"workspace_spec": spec}, "tasks": {"run": ["limit"]}, "options": {"limit_scan": None}})
    u = lab.run(sc)["limit"]
    stats._backend()
    ws = pyhf.Workspace(spec)
    m = ws.model(modifier_settings={"normsys": {"interpcode": "code4"}, "histosys": {"interpcode": "code4p"}})
    obs, exp = pyhf.infer.intervals.upper_limits.upper_limit(ws.data(m), m, level=0.05)
    assert u["obs"] == pytest.approx(float(obs), rel=1e-3)
    assert u["exp"] == pytest.approx(float(exp[2]), rel=1e-3)
    assert u["exp_m2"] < u["exp_m1"] < u["exp"] < u["exp_p1"] < u["exp_p2"]


def test_fit_recovers_injected_signal_on_asimov_data():
    sc = Scenario({"channels": [{"name": "sr", "data": "asimov_sb", "samples": [
        {"name": "sig", "yields": [5, 20, 5], "modifiers": [{"type": "normfactor", "name": "mu"}]},
        {"name": "bkg", "yields": [100, 100, 100], "modifiers": [{"type": "normsys", "name": "b", "unc": 0.05}]}]}],
        "tasks": {"run": ["fit", "scan"]}, "options": {"scan": [0.0, 2.5, 26]}})
    r = lab.run(sc)
    assert r["fit"]["mu_hat"] == pytest.approx(1.0, abs=1e-3)
    pull = next(p for p in r["fit"]["parameters"] if p["label"] == "b")["pull"]
    assert abs(pull) < 1e-2
    lo, hi = r["scan"]["interval_68"]
    err = r["fit"]["mu_err"]
    # parabolic error and the scan's 68 % interval agree for this nearly Gaussian likelihood
    assert (hi - lo) / 2 == pytest.approx(err, rel=0.15)


def test_every_example_parses_and_exports():
    for name in ("counting", "shape", "higgs", "hl-lhc"):
        sc = lab.example(name)
        ws = sc.workspace()
        assert ws.model().config.poi_name == "mu"
        assert json.loads(json.dumps(sc.spec)) == sc.spec


def test_shape_example_full_run_and_report(tmp_path):
    sc = lab.example("shape")
    sc.options["limit_scan"] = [0.0, 3.0, 13]
    res = lab.run(sc)
    for t in ("fit", "discovery", "limit", "scan", "impacts"):
        assert t in res
    assert 0.5 < res["fit"]["mu_hat"] < 1.7
    assert res["impacts"]["rows"][0]["label"] == "bkg_norm"
    files = lab.write(res, tmp_path, sc.spec)
    for f in ("results.json", "workspace.json", "fit.csv", "limit.csv", "scan.csv", "impacts.csv", "report.md"):
        assert (tmp_path / f).exists()
    # the exported workspace reproduces the fit with pyhf alone
    spec = json.loads((tmp_path / "workspace.json").read_text())
    stats._backend()
    ws = pyhf.Workspace(spec)
    m = ws.model(modifier_settings={"normsys": {"interpcode": "code4"}, "histosys": {"interpcode": "code4p"}})
    best = pyhf.infer.mle.fit(ws.data(m), m)
    assert float(best[m.config.poi_index]) == pytest.approx(res["fit"]["mu_hat"], abs=1e-3)


def test_higgs_bridge_reaches_discovery_in_2012():
    sc = lab.example("higgs")
    d = lab.run(sc, ["discovery"])["discovery"]
    assert d["z_obs"] > 5.0 and d["z_exp"] > 4.5
    sc11 = Scenario({"model": {"hadronz": {"channels": ["gg", "4l"], "lumi": 4.8}}, "tasks": {"run": ["discovery"]}})
    assert lab.run(sc11)["discovery"]["z_exp"] < d["z_exp"]


def test_scenario_errors():
    with pytest.raises(ScenarioError):
        Scenario({"tasks": {"run": ["fit"]}})
    with pytest.raises(ScenarioError):
        Scenario({"model": {"counting": {"s": 1, "b": 1}}, "tasks": {"run": ["nonsense"]}})
    with pytest.raises(ScenarioError):
        Scenario({"channels": [{"name": "c", "samples": [{"name": "s", "yields": [1, 2],
                                                           "modifiers": [{"type": "weird"}]}]}]})


def test_toys_agree_with_asymptotics():
    sc = Scenario({"model": {"counting": {"s": 20.0, "b": 50.0, "observed": 70}}, "tasks": {"run": ["discovery"]},
                   "options": {"calctype": "toybased", "ntoys": 400, "seed": 3}})
    z_toys = lab.run(sc)["discovery"]["z_obs"]
    assert z_toys == pytest.approx(stats.cowan_z(20.0, 50.0), abs=0.35)


def test_cli_example_run_export(tmp_path, capsys):
    from hadronz.cli import main
    f = tmp_path / "c.toml"
    assert main(["lab", "example", "counting", "-o", str(f)]) == 0
    assert main(["lab", "info", str(f)]) == 0
    assert main(["lab", "export", str(f), "-o", str(tmp_path / "ws.json")]) == 0
    assert main(["lab", "run", str(f), "-o", str(tmp_path / "out"), "--tasks", "fit,discovery"]) == 0
    assert (tmp_path / "out" / "results.json").exists()
    assert main(["lab", "run", str(tmp_path / "missing.toml")]) == 4
    assert set(EXAMPLES) >= {"counting", "shape", "higgs", "hl-lhc", "workspace"}
    out = capsys.readouterr().out
    assert "discovery" in out and math.isfinite(1.0)
