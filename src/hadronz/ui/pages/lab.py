"""Module 13 — Statistics Lab: HistFactory models fitted with pyhf, in the app.

The computation runs in a worker thread (pyhf + MINUIT); the page draws the model, pulls and correlations,
the profile likelihood scan, the CLs "Brazil" plot and the impact ranking with the app's own painter.
"""
import math
import pathlib
import time

from PySide6.QtCore import QPointF, QRectF, Qt, QThread, Signal
from PySide6.QtGui import QColor, QFont, QPainterPath, QPen
from PySide6.QtWidgets import QComboBox, QFileDialog, QHBoxLayout, QLabel, QPushButton

from ... import lab
from ...core.i18n import up
from ..widgets import Canvas, Readout
from .base import Page
from .plotting import Axes, legend

EXAMPLES = [("shape", "lab_ex_shape"), ("counting", "lab_ex_counting"), ("higgs", "lab_ex_higgs"),
            ("hl-lhc", "lab_ex_hllhc")]
SAMPLE_COLORS = ["scalar", "accent2", "hadron", "quark", "gauge", "lepton", "warn"]
MODES = ("model", "pulls", "scan", "limit", "impacts")
NEEDS = {"pulls": "fit", "scan": "scan", "limit": "limit", "impacts": "impacts"}


class Worker(QThread):
    progress = Signal(str)
    done = Signal(object)
    failed = Signal(str)

    def __init__(self, scenario, tasks):
        super().__init__()
        self.scenario, self.tasks = scenario, tasks

    def run(self):
        import warnings
        warnings.filterwarnings("ignore")
        try:
            t0 = time.time()
            res = lab.run(self.scenario, self.tasks, progress=self.progress.emit)
            res["seconds_total"] = time.time() - t0
            self.done.emit(res)
        except Exception as e:  # report any model or fit problem in the page instead of crashing
            self.failed.emit(f"{type(e).__name__}: {e}")


def nice_ticks(lo, hi, n=5):
    span = max(hi - lo, 1e-12)
    raw = span / n
    mag = 10 ** math.floor(math.log10(raw))
    step = min((s * mag for s in (1, 2, 2.5, 5, 10) if s * mag >= raw), default=mag * 10)
    v = math.ceil(lo / step) * step
    out = []
    while v <= hi + 1e-9:
        out.append(round(v, 10))
        v += step
    return out


def fmt_tick(v):
    if v == 0:
        return "0"
    a = abs(v)
    return f"{v:.0f}" if a >= 10 else (f"{v:.1f}" if a >= 1 else f"{v:.2f}")


class LabCanvas(Canvas):
    def __init__(self, page):
        super().__init__(page.ctx)
        self.page = page

    def paint(self, p, w, h):
        self.grid_bg(p, w, h)
        pg = self.page
        if pg.missing:
            self.text(p, w / 2, h / 2 - 30, pg.T("lab_missing"), 13, "text", QFont.DemiBold, "ui", Qt.AlignHCenter)
            self.text(p, w / 2, h / 2 + 4, 'pip install "hadronz[lab]"', 14, "accent", QFont.DemiBold, "mono",
                      Qt.AlignHCenter)
            self.text(p, w / 2, h / 2 + 34, "pyhf · iminuit · scipy · numpy · matplotlib", 10, "muted",
                      QFont.Normal, "mono", Qt.AlignHCenter)
            if pg.mode != "model":
                return
        need = NEEDS.get(pg.mode)
        if need and (pg.results is None or need not in pg.results):
            if pg.mode != "model":
                msg = pg.T("lab_press_run") if pg.results is None else pg.T("lab_no_task", t=need)
                self.text(p, w / 2, h / 2, msg, 12, "muted", QFont.Normal, "ui", Qt.AlignHCenter)
                return
        getattr(self, "paint_" + pg.mode)(p, w, h)

    # ------------------------------------------------------------------ model
    def paint_model(self, p, w, h):
        spec = self.page.spec
        if not spec:
            return
        chans = spec["channels"][:4]
        obs = {o["name"]: o["data"] for o in spec.get("observations", [])}
        n = len(chans)
        gap = 28
        cw = (w - 90 - gap * (n - 1)) / n
        samples = []
        for c in chans:
            for s in c["samples"]:
                if s["name"] not in samples:
                    samples.append(s["name"])
        for k, ch in enumerate(chans):
            nb = len(ch["samples"][0]["data"])
            tot = [sum(s["data"][i] for s in ch["samples"]) for i in range(nb)]
            data = obs.get(ch["name"], [])
            ymax = max(tot + [d + math.sqrt(max(d, 0)) for d in data] + [1e-9]) * 1.15
            x0 = 70 + k * (cw + gap)
            ax = Axes(self, p, QRectF(x0, 48, cw, h - 120), 0, nb, 0, ymax)
            ticks = nice_ticks(0, ymax)
            ax.frame([], [(t, fmt_tick(t)) for t in ticks], ch["name"], "")
            bw = cw / nb
            base = [0.0] * nb
            # background first, signal on top
            order = sorted(ch["samples"], key=lambda s: any(m["type"] == "normfactor" and m["name"] == self.page.poi
                                                            for m in s["modifiers"]))
            for s in order:
                col = self.th.c(SAMPLE_COLORS[samples.index(s["name"]) % len(SAMPLE_COLORS)], 0.78)
                p.setPen(Qt.NoPen)
                p.setBrush(col)
                for i, v in enumerate(s["data"]):
                    y0, y1 = ax.Y(base[i]), ax.Y(base[i] + v)
                    p.drawRect(QRectF(ax.X(i) + (0.5 if bw > 4 else 0), y1, max(1.0, bw - (1 if bw > 4 else 0)), y0 - y1))
                    base[i] += v
            p.setPen(QPen(self.th.c("text"), 1.2))
            p.setBrush(self.th.c("text"))
            for i, d in enumerate(data):
                cx = ax.X(i + 0.5)
                e = math.sqrt(max(d, 0))
                p.drawLine(QPointF(cx, ax.Y(d + e)), QPointF(cx, ax.Y(max(0.0, d - e))))
                p.drawEllipse(QPointF(cx, ax.Y(d)), 2.4 if bw > 6 else 1.6, 2.4 if bw > 6 else 1.6)
            self.add_hit(ax.r, ("concept", "histfactory"))
        items = [(SAMPLE_COLORS[i % len(SAMPLE_COLORS)], s) for i, s in enumerate(samples)] + [("text", self.page.T("data"))]
        legend(self, p, w - 170, 56, items)

    # ------------------------------------------------------------------ pulls + correlations
    def paint_pulls(self, p, w, h):
        f = self.page.results["fit"]
        rows = [r for r in f["parameters"] if r.get("pull") is not None]
        free = [r for r in f["parameters"] if r.get("pull") is None]
        lw = w * 0.5
        n = max(1, len(rows))
        top, bot = 56, h - 70
        ax = Axes(self, p, QRectF(190, top, lw - 220, bot - top), -2.5, 2.5, -0.5, n - 0.5)
        ax.frame([(v, str(v)) for v in (-2, -1, 0, 1, 2)], [], "(θ̂ − θ₀)/Δθ", up(self.page.T("lab_pulls")))
        p.setPen(Qt.NoPen)
        p.setBrush(self.th.c("good", 0.10))
        p.drawRect(QRectF(ax.X(-1), ax.r.top(), ax.X(1) - ax.X(-1), ax.r.height()))
        for i, r in enumerate(rows[::-1]):
            y = ax.Y(i)
            if n <= 40:
                self.text(p, ax.r.left() - 8, y, r["label"], 8.5, "text", QFont.Normal, "mono",
                          Qt.AlignRight | Qt.AlignVCenter)
            x, c = r["pull"], r.get("constraint") or 0
            p.setPen(QPen(self.th.c("text"), 1.4))
            p.drawLine(QPointF(ax.X(max(-2.5, x - c)), y), QPointF(ax.X(min(2.5, x + c)), y))
            p.setBrush(self.th.c("accent"))
            p.drawEllipse(QPointF(ax.X(max(-2.5, min(2.5, x))), y), 3.5, 3.5)
        self.add_hit(ax.r, ("concept", "pull"))
        yy = bot + 34
        txt = "   ".join(f"{r['label']} = {r['value']:.3f} ± {r['error']:.3f}" for r in free[:4])
        self.text(p, 40, yy, txt, 9.5, "accent", QFont.DemiBold, "mono")
        # correlation matrix
        labels = f["labels"]
        corr = f["correlation"]
        keep = [i for i, lab_ in enumerate(labels) if not lab_.startswith("staterror")][:24]
        m = len(keep)
        if m < 2:
            return
        size = min(w - lw - 160, bot - top)
        cs = size / m
        ox, oy = lw + 130, top
        self.text(p, ox, oy - 22, up(self.page.T("lab_corr")), 8.5, "muted", QFont.DemiBold, "mono")
        for a, i in enumerate(keep):
            for b, j in enumerate(keep):
                v = corr[i][j]
                col = QColor(self.th.c("bad" if v > 0 else "accent2"))
                col.setAlphaF(min(1.0, abs(v)) * 0.9 + 0.04)
                p.setPen(Qt.NoPen)
                p.setBrush(col)
                p.drawRect(QRectF(ox + b * cs, oy + a * cs, cs - 1, cs - 1))
                if cs > 26 and abs(v) >= 0.05:
                    self.text(p, ox + b * cs + cs / 2, oy + a * cs + cs / 2, f"{v:.2f}", 7.5, "text", QFont.Normal,
                              "mono", Qt.AlignHCenter | Qt.AlignVCenter)
            if cs > 9:
                self.text(p, ox - 6, oy + a * cs + cs / 2, labels[i], min(8.5, cs * 0.6), "muted", QFont.Normal, "mono",
                          Qt.AlignRight | Qt.AlignVCenter)

    # ------------------------------------------------------------------ scan
    def paint_scan(self, p, w, h):
        s = self.page.results["scan"]
        mu, v = s["mu"], s["dnll2"]
        ymax = max(5.0, min(10.0, max(v) * 1.05))
        ax = Axes(self, p, QRectF(80, 48, w - 130, h - 120), mu[0], mu[-1], 0, ymax)
        ax.frame([(t, fmt_tick(t)) for t in nice_ticks(mu[0], mu[-1])], [(t, fmt_tick(t)) for t in nice_ticks(0, ymax)],
                 self.page.poi, "−2 Δ ln L")
        for thr, lab_ in ((1.0, "68 %"), (3.84, "95 %")):
            p.setPen(QPen(self.th.c("muted", 0.7), 1, Qt.DashLine))
            p.drawLine(QPointF(ax.r.left(), ax.Y(thr)), QPointF(ax.r.right(), ax.Y(thr)))
            self.text(p, ax.r.right() - 6, ax.Y(thr) - 16, lab_, 8.5, "muted", QFont.Normal, "mono", Qt.AlignRight)
        ax.curve(list(zip(mu, v)), "accent", 2.6)
        ax.vline(s["mu_hat"], "good", f"μ̂ = {s['mu_hat']:.3f}")
        f = lambda x: "—" if x is None else f"{x:.3f}"
        a68, a95 = s["interval_68"], s["interval_95"]
        self.text(p, 90, h - 44, f"68 %: [{f(a68[0])}, {f(a68[1])}]     95 %: [{f(a95[0])}, {f(a95[1])}]", 10.5,
                  "text", QFont.Medium, "mono")
        self.add_hit(ax.r, ("concept", "profile_likelihood"))

    # ------------------------------------------------------------------ limit
    def paint_limit(self, p, w, h):
        u = self.page.results["limit"]
        c = u.get("curves")
        ax = Axes(self, p, QRectF(80, 48, w - 130, h - 120), 0 if not c else c["mu"][0],
                  (1.3 * max(u["obs"], u["exp_p2"])) if not c else c["mu"][-1], 0, 1.05)
        ax.frame([(t, fmt_tick(t)) for t in nice_ticks(ax.xlo, ax.xhi)], [(t, f"{t:.1f}") for t in (0.2, 0.4, 0.6, 0.8, 1.0)],
                 self.page.poi, "CLs")
        if c:
            mu = c["mu"]
            ex = list(zip(*c["cls_exp"]))
            for lo_i, hi_i, col in ((0, 4, QColor("#E8C93A")), (1, 3, QColor("#3DBE5A"))):
                path = QPainterPath(QPointF(ax.X(mu[0]), ax.Y(ex[hi_i][0])))
                for x, y in zip(mu, ex[hi_i]):
                    path.lineTo(ax.X(x), ax.Y(y))
                for x, y in zip(mu[::-1], ex[lo_i][::-1]):
                    path.lineTo(ax.X(x), ax.Y(y))
                path.closeSubpath()
                col.setAlphaF(0.85)
                p.setPen(Qt.NoPen)
                p.setBrush(col)
                p.drawPath(path)
            ax.curve(list(zip(mu, ex[2])), "text", 1.8, Qt.DashLine)
            ax.curve(list(zip(mu, c["cls_obs"])), "accent", 2.6)
        thr = 1 - u["cl"]
        p.setPen(QPen(self.th.c("bad"), 1.2))
        p.drawLine(QPointF(ax.r.left(), ax.Y(thr)), QPointF(ax.r.right(), ax.Y(thr)))
        ax.vline(u["obs"], "accent", f"obs {u['obs']:.3f}")
        legend(self, p, ax.r.right() - 190, ax.r.top() + 12,
               [("accent", "observed"), ("text", "expected"), ("good", "expected ±1σ"), ("warn", "expected ±2σ")])
        self.text(p, 90, h - 44, f"{u['cl'] * 100:.0f} % CL ({u['test_stat']}, {u['calctype']}):  obs {u['obs']:.3f}   "
                  f"exp {u['exp']:.3f}  [{u['exp_m1']:.3f}, {u['exp_p1']:.3f}] ±1σ  [{u['exp_m2']:.3f}, {u['exp_p2']:.3f}] ±2σ",
                  10, "text", QFont.Medium, "mono")
        self.add_hit(ax.r, ("concept", "cls"))

    # ------------------------------------------------------------------ impacts
    def paint_impacts(self, p, w, h):
        rows = self.page.results["impacts"]["rows"][:18]
        if not rows:
            self.text(p, w / 2, h / 2, "—", 12, "muted", QFont.Normal, "ui", Qt.AlignHCenter)
            return
        m = max(max(abs(r[k] or 0.0) for k in ("pre_up", "pre_dn", "post_up", "post_dn")) for r in rows) * 1.15 or 1.0
        n = len(rows)
        ax = Axes(self, p, QRectF(230, 48, w - 280, h - 120), -m, m, -0.5, n - 0.5)
        ax.frame([(t, fmt_tick(t)) for t in nice_ticks(-m, m)], [], "Δμ̂", up(self.page.T("lab_impacts")))
        bh = min(22.0, ax.r.height() / n * 0.7)
        for i, r in enumerate(rows):
            y = ax.Y(n - 1 - i)
            self.text(p, ax.r.left() - 8, y, r["label"], 9, "text", QFont.Normal, "mono", Qt.AlignRight | Qt.AlignVCenter)
            for key, col, frac, alpha in (("pre_up", "accent2", 1.0, 0.35), ("pre_dn", "bad", 1.0, 0.35),
                                          ("post_up", "accent2", 0.55, 1.0), ("post_dn", "bad", 0.55, 1.0)):
                v = r[key]
                if v is None:
                    continue
                x0, x1 = ax.X(0), ax.X(v)
                p.setPen(Qt.NoPen)
                p.setBrush(self.th.c(col, alpha))
                p.drawRect(QRectF(min(x0, x1), y - bh * frac / 2, abs(x1 - x0), bh * frac))
        p.setPen(QPen(self.th.c("text"), 1))
        p.drawLine(QPointF(ax.X(0), ax.r.top()), QPointF(ax.X(0), ax.r.bottom()))
        items = [("accent2", 1.0, "+1σ " + self.page.T("lab_postfit")), ("bad", 1.0, "−1σ " + self.page.T("lab_postfit")),
                 ("accent2", 0.35, "+1σ " + self.page.T("lab_prefit")), ("bad", 0.35, "−1σ " + self.page.T("lab_prefit"))]
        lx, ly = ax.r.right() - 190, ax.r.bottom() - 18 * len(items) - 8
        p.setPen(Qt.NoPen)
        p.setBrush(self.th.c("bg", 0.85))
        p.drawRect(QRectF(lx - 8, ly - 6, 194, 18 * len(items) + 10))
        for k, (col, alpha, label) in enumerate(items):
            p.setBrush(self.th.c(col, alpha))
            p.drawRect(QRectF(lx, ly + 18 * k + 3, 16, 10))
            self.text(p, lx + 24, ly + 18 * k, label, 8.5, "text", QFont.Normal, "ui")
        self.add_hit(ax.r, ("concept", "impact"))


class LabPage(Page):
    key = "lab"

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        self.mode = "model"
        self.results = None
        self.worker = None
        self.scenario = None
        self.spec = None
        self.poi = "mu"
        self.source_path = None
        self.missing = lab.available()
        self.btn = {}
        for m in MODES:
            b = self.tool_button(self.T("lab_" + m))
            b.clicked.connect(lambda _=False, mm=m: self.set_mode(mm))
            self.btn[m] = b
        self.canvas = LabCanvas(self)
        self.canvas.clicked.connect(lambda pl: self.ctx.show_concept(pl[1]))
        self.body.addWidget(self.canvas, 1)
        row = QHBoxLayout()
        lab_l = QLabel(up(self.T("lab_scenario")))
        lab_l.setObjectName("StepCount")
        row.addWidget(lab_l)
        self.cb = QComboBox()
        for key, tk in EXAMPLES:
            self.cb.addItem(self.T(tk), key)
        self.cb.currentIndexChanged.connect(self._pick)
        row.addWidget(self.cb, 1)
        self.b_open = QPushButton(self.T("lab_open"))
        self.b_open.clicked.connect(self.open_scenario)
        row.addWidget(self.b_open)
        self.b_run = QPushButton(self.T("lab_run"))
        self.b_run.setObjectName("Primary")
        self.b_run.clicked.connect(self.run)
        self.b_run.setEnabled(not self.missing)
        row.addWidget(self.b_run)
        self.b_save = QPushButton(self.T("lab_save"))
        self.b_save.clicked.connect(self.save_results)
        self.b_save.setEnabled(False)
        row.addWidget(self.b_save)
        self.status = QLabel("")
        self.status.setObjectName("Small")
        self.status.setMinimumWidth(170)
        row.addWidget(self.status)
        self.body.addLayout(row)
        row2 = QHBoxLayout()
        self.r_fit = Readout(self.T("lab_fit_r"))
        self.r_z = Readout(self.T("lab_disc_r"))
        self.r_lim = Readout(self.T("lab_limit_r"))
        for r in (self.r_fit, self.r_z, self.r_lim):
            row2.addWidget(r, 1)
        self.body.addLayout(row2)
        self._auto_ran = False
        self._pick(0)
        self.set_mode("model")

    # ------------------------------------------------------------------ scenario handling
    def _load(self, sc, label=None):
        self.scenario = sc
        self.spec = sc.spec
        self.poi = sc.options["poi"]
        if sc.options.get("limit_scan") is None:
            sc.options["limit_scan"] = "auto"
        self.results = None
        self.b_save.setEnabled(False)
        self._readouts()
        if label:
            self.status.setText(label)
        self.canvas.update()

    def _pick(self, i):
        key = self.cb.itemData(i)
        if key is None or key == "__file__":
            return
        self.source_path = None
        self._load(lab.example(key))

    def open_scenario(self, path=None):
        if not path:
            path, _ = QFileDialog.getOpenFileName(self, self.T("lab_open"), "",
                                                  "Scenario (*.toml *.json *.yaml *.yml)")
        if not path:
            return
        try:
            sc = lab.Scenario.load(path)
        except Exception as e:
            self.status.setText(self.T("lab_failed", e=e))
            return
        self.source_path = path
        name = pathlib.Path(path).name
        idx = self.cb.findData("__file__")
        if idx < 0:
            self.cb.addItem(self.T("lab_file", f=name), "__file__")
            idx = self.cb.count() - 1
        else:
            self.cb.setItemText(idx, self.T("lab_file", f=name))
        self.cb.blockSignals(True)
        self.cb.setCurrentIndex(idx)
        self.cb.blockSignals(False)
        self._load(sc, name)

    # ------------------------------------------------------------------ running
    def run(self):
        if self.missing or self.scenario is None or self.busy():
            return
        self.b_run.setEnabled(False)
        self.t_start = time.time()
        self.worker = Worker(self.scenario, None)
        self.worker.progress.connect(lambda t: self.status.setText(self.T("lab_running", t=t)))
        self.worker.done.connect(self._done)
        self.worker.failed.connect(self._failed)
        self.worker.start()

    def busy(self):
        return self.worker is not None and self.worker.isRunning()

    def wait(self, ms=600000):
        if self.worker is not None:
            self.worker.wait(ms)
            from PySide6.QtWidgets import QApplication
            QApplication.processEvents()

    def _done(self, res):
        self.results = res
        self.b_run.setEnabled(True)
        self.b_save.setEnabled(True)
        self.status.setText(self.T("lab_done", s=time.time() - self.t_start))
        self._readouts()
        self.canvas.update()

    def _failed(self, msg):
        self.b_run.setEnabled(True)
        self.status.setText(self.T("lab_failed", e=msg[:120]))

    def _readouts(self):
        r = self.results or {}
        if "fit" in r:
            self.r_fit.set(f"{r['fit']['mu_hat']:.3f} ± {r['fit']['mu_err']:.3f}", f"{self.poi}")
        else:
            self.r_fit.set("—", "")
        if "discovery" in r:
            d = r["discovery"]
            self.r_z.set(f"{d['z_obs']:.2f} / {d['z_exp']:.2f}", "σ")
        else:
            self.r_z.set("—", "")
        if "limit" in r:
            u = r["limit"]
            self.r_lim.set(f"{u['obs']:.3f} / {u['exp']:.3f}", self.poi)
        else:
            self.r_lim.set("—", "")

    def save_results(self, outdir=None):
        if not self.results:
            return
        if not outdir:
            outdir = QFileDialog.getExistingDirectory(self, self.T("lab_save"))
        if outdir:
            files = lab.write(self.results, outdir, self.spec)
            self.status.setText(self.T("lab_saved", p=outdir))
            return files

    # ------------------------------------------------------------------ page hooks
    def set_mode(self, m):
        self.mode = m
        for k, b in self.btn.items():
            b.setChecked(k == m)
        self.canvas.update()

    def apply_state(self, state, index):
        self.set_mode(state.get("mode", "model"))

    def showEvent(self, e):
        super().showEvent(e)
        if not self._auto_ran and not self.missing:
            self._auto_ran = True
            self.run()

    def session_state(self):
        return {"source": self.source_path}

    def restore_session_state(self, st):
        if st.get("source"):
            self.open_scenario(st["source"])
