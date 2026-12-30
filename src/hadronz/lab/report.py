"""Write results: results.json (everything), CSV tables, a Markdown report and PNG plots (matplotlib)."""
import csv
import json
import pathlib


def _fmt(x, nd=3):
    if x is None:
        return "—"
    if isinstance(x, float):
        return f"{x:.{nd}f}"
    return str(x)


def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def markdown(res):
    L = [f"# {res['analysis']}", ""]
    m = res["model"]
    L += [f"Channels: {', '.join(m['channels'])} · samples: {', '.join(m['samples'])} · bins: {m['bins']} · "
          f"parameters: {m['npars']} · POI: `{res['poi']}`", ""]
    v = res.get("versions", {})
    L += ["Software: " + ", ".join(f"{k} {x}" for k, x in v.items()), ""]
    if "fit" in res:
        f = res["fit"]
        L += ["## Maximum-likelihood fit", "", f"{res['poi']} = {_fmt(f['mu_hat'])} ± {_fmt(f['mu_err'])}  "
              f"(−2 ln L = {_fmt(f['twice_nll'], 2)})", "", "| parameter | value | error | pull | constraint |",
              "|---|---|---|---|---|"]
        for r in f["parameters"]:
            L.append(f"| {r['label']} | {_fmt(r['value'])} | {_fmt(r['error'])} | {_fmt(r.get('pull'))} | "
                     f"{_fmt(r.get('constraint'))} |")
        L.append("")
    if "discovery" in res:
        d = res["discovery"]
        L += ["## Discovery (q₀)", "", f"Observed: p₀ = {d['p0_obs']:.3g}, Z = {_fmt(d['z_obs'], 2)} σ  ",
              f"Expected (μ = 1): p₀ = {d['p0_exp']:.3g}, Z = {_fmt(d['z_exp'], 2)} σ  ", f"Method: {d['calctype']}", ""]
    if "limit" in res:
        u = res["limit"]
        L += [f"## Upper limit ({u['cl'] * 100:.0f} % CL, CLs, {u['test_stat']})", "",
              f"Observed: {_fmt(u['obs'])}  ", f"Expected: {_fmt(u['exp'])}  "
              f"[−1σ {_fmt(u['exp_m1'])}, +1σ {_fmt(u['exp_p1'])}] [−2σ {_fmt(u['exp_m2'])}, +2σ {_fmt(u['exp_p2'])}]  ",
              f"Method: {u['calctype']}", ""]
    if "scan" in res:
        s = res["scan"]
        L += ["## Profile likelihood scan", "", f"μ̂ = {_fmt(s['mu_hat'])}; 68 % interval {s['interval_68']}; "
              f"95 % interval {s['interval_95']}", ""]
    if "impacts" in res:
        L += ["## Impacts on μ̂ (ranked by post-fit impact)", "", "| parameter | pull | Δμ post +1σ | Δμ post −1σ | Δμ pre +1σ | Δμ pre −1σ |",
              "|---|---|---|---|---|---|"]
        for r in res["impacts"]["rows"]:
            L.append(f"| {r['label']} | {_fmt(r['pull'])} | {_fmt(r['post_up'])} | {_fmt(r['post_dn'])} | "
                     f"{_fmt(r['pre_up'])} | {_fmt(r['pre_dn'])} |")
        L.append("")
    return "\n".join(L)


def plots(res, out):
    """PNG figures; returns the list of files written (empty when matplotlib is missing)."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return []
    files = []
    poi = res["poi"]
    u = res.get("limit")
    if u and u.get("curves"):
        c = u["curves"]
        mu = c["mu"]
        e = list(zip(*c["cls_exp"]))
        fig, ax = plt.subplots(figsize=(6.4, 4.4))
        ax.fill_between(mu, e[0], e[4], color="#ffe14d", label="expected ±2σ")
        ax.fill_between(mu, e[1], e[3], color="#3ddc5a", label="expected ±1σ")
        ax.plot(mu, e[2], "k--", label="expected")
        ax.plot(mu, c["cls_obs"], "k-", marker=".", label="observed")
        ax.axhline(1 - u["cl"], color="#d62728", lw=1)
        ax.set_xlabel(poi)
        ax.set_ylabel("CLs")
        ax.set_title(f"{res['analysis']}: {u['cl'] * 100:.0f} % CL upper limit")
        ax.legend(frameon=False)
        fig.tight_layout()
        p = out / "limit_brazil.png"
        fig.savefig(p, dpi=150)
        plt.close(fig)
        files.append(p.name)
    s = res.get("scan")
    if s:
        fig, ax = plt.subplots(figsize=(6.4, 4.4))
        ax.plot(s["mu"], s["dnll2"], "k-")
        for thr, lab in ((1.0, "68 %"), (3.84, "95 %")):
            ax.axhline(thr, color="#888", lw=0.8, ls="--")
            ax.text(s["mu"][-1], thr, lab, ha="right", va="bottom", fontsize=8, color="#555")
        ax.set_xlabel(poi)
        ax.set_ylabel(r"$-2\,\Delta\ln L$")
        ax.set_ylim(0, max(5.0, min(10.0, max(s["dnll2"]) * 1.05)))
        ax.set_title(f"{res['analysis']}: profile likelihood")
        fig.tight_layout()
        p = out / "scan.png"
        fig.savefig(p, dpi=150)
        plt.close(fig)
        files.append(p.name)
    im = res.get("impacts")
    if im and im["rows"]:
        rows = im["rows"][:20][::-1]
        y = range(len(rows))
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 0.45 * len(rows) + 1.6), sharey=True,
                                     gridspec_kw={"width_ratios": [1, 1.3]})
        pulls = [r["pull"] or 0.0 for r in rows]
        cons = [r["constraint"] or 0.0 for r in rows]
        a1.errorbar(pulls, list(y), xerr=cons, fmt="ko", ms=4)
        a1.axvspan(-1, 1, color="#eee")
        a1.set_xlabel(r"$(\hat\theta-\theta_0)/\Delta\theta$")
        a1.set_yticks(list(y))
        a1.set_yticklabels([r["label"] for r in rows])
        for key, col, a in (("pre_up", "#a6c8ff", 0.9), ("pre_dn", "#ffb3b3", 0.9),
                            ("post_up", "#1f5fbf", 1.0), ("post_dn", "#c0392b", 1.0)):
            a2.barh(list(y), [r[key] or 0.0 for r in rows], color=col, alpha=a,
                    height=0.6 if key.startswith("pre") else 0.35, label=key.replace("_", " "))
        a2.axvline(0, color="k", lw=0.6)
        a2.set_xlabel(r"$\Delta\hat{\mu}$" if poi == "mu" else f"Δ {poi} (fitted)")
        a2.legend(frameon=False, fontsize=8)
        fig.tight_layout()
        p = out / "impacts.png"
        fig.savefig(p, dpi=150)
        plt.close(fig)
        files.append(p.name)
    return files


def write(res, outdir, spec=None):
    out = pathlib.Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "results.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    files = ["results.json"]
    if spec is not None:
        (out / "workspace.json").write_text(json.dumps(spec, indent=1), encoding="utf-8")
        files.append("workspace.json")
    if "fit" in res:
        write_csv(out / "fit.csv", ["parameter", "value", "error", "pull", "constraint"],
                  [[r["label"], r["value"], r["error"], r.get("pull", ""), r.get("constraint", "")]
                   for r in res["fit"]["parameters"]])
        files.append("fit.csv")
    if res.get("limit", {}).get("curves"):
        c = res["limit"]["curves"]
        write_csv(out / "limit.csv", ["mu", "cls_obs", "exp_m2", "exp_m1", "exp", "exp_p1", "exp_p2"],
                  [[m, o] + e for m, o, e in zip(c["mu"], c["cls_obs"], c["cls_exp"])])
        files.append("limit.csv")
    if "scan" in res:
        write_csv(out / "scan.csv", ["mu", "minus2_dlnL"], list(zip(res["scan"]["mu"], res["scan"]["dnll2"])))
        files.append("scan.csv")
    if "impacts" in res:
        write_csv(out / "impacts.csv", ["parameter", "pull", "constraint", "post_up", "post_dn", "pre_up", "pre_dn"],
                  [[r["label"], r["pull"], r["constraint"], r["post_up"], r["post_dn"], r["pre_up"], r["pre_dn"]]
                   for r in res["impacts"]["rows"]])
        files.append("impacts.csv")
    (out / "report.md").write_text(markdown(res), encoding="utf-8")
    files.append("report.md")
    files += plots(res, out)
    return files
