"""Lesson sessions (.hadronz files): which modules were open, at which step, and their controls.

A session is plain JSON. Controls are stored in the order Qt finds them inside each page, which is
fixed by the page's code, so a file written by one version reads back in the same version; unknown
or mismatched entries are skipped rather than failing.
"""
import json
import time

from PySide6.QtWidgets import QAbstractButton, QAbstractSlider, QComboBox, QSpinBox, QDoubleSpinBox

from .. import __version__

FORMAT = "hadronz-session"


def _controls(page):
    out = []
    for w in page.findChildren(QAbstractSlider):
        out.append(("slider", w))
    for w in page.findChildren(QComboBox):
        out.append(("combo", w))
    for w in page.findChildren(QSpinBox) + page.findChildren(QDoubleSpinBox):
        out.append(("spin", w))
    for w in page.findChildren(QAbstractButton):
        if w.isCheckable():
            out.append(("check", w))
    return out


def page_state(page):
    vals = []
    for kind, w in _controls(page):
        if kind in ("slider", "spin"):
            vals.append([kind, w.value()])
        elif kind == "combo":
            vals.append([kind, w.currentIndex()])
        else:
            vals.append([kind, bool(w.isChecked())])
    st = {"step": page.step, "controls": vals}
    extra = getattr(page, "session_state", None)
    if callable(extra):
        st["extra"] = extra()
    return st


def restore_page(page, st):
    page.set_step(int(st.get("step", 0)))
    ctr = _controls(page)
    for (kind, w), saved in zip(ctr, st.get("controls", [])):
        if not isinstance(saved, list) or len(saved) != 2 or saved[0] != kind:
            continue
        v = saved[1]
        try:
            if kind in ("slider", "spin"):
                w.setValue(v)
            elif kind == "combo":
                if 0 <= int(v) < w.count():
                    w.setCurrentIndex(int(v))
            elif bool(w.isChecked()) != bool(v):
                w.click() if v else w.setChecked(False)
        except Exception:
            pass
    extra = getattr(page, "restore_session_state", None)
    if callable(extra) and "extra" in st:
        extra(st["extra"])
    page.update_all()


def collect(win):
    pages = {k: page_state(p) for k, p in win.pages.items()}
    return {"format": FORMAT, "version": __version__, "saved": time.strftime("%Y-%m-%d %H:%M"),
            "current": win.current.key if win.current else "sm", "lang": win.ctx.lang, "pages": pages}


def save(win, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(collect(win), f, ensure_ascii=False, indent=1)


def apply(win, data):
    if data.get("format") != FORMAT:
        raise ValueError("not a hadronz session")
    for key, st in data.get("pages", {}).items():
        try:
            page = win.pages.get(key) or win.make_page(key)
        except KeyError:
            continue
        restore_page(page, st)
    cur = data.get("current", "sm")
    win.show_page(cur if cur in win.pages else "sm")
    if win.current is not None:
        win.player.slider.blockSignals(True)
        win.player.slider.setValue(win.current.step)
        win.player.slider.blockSignals(False)
        win.refresh_guide()


def load(win, path):
    with open(path, encoding="utf-8") as f:
        apply(win, json.load(f))
