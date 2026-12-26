"""Shared widgets: the painting canvas with clickable regions, narration text with concept links,
the concept popup, readout tiles and small helpers."""
import html
import math
import re

from PySide6.QtCore import QPointF, QRectF, Qt, Signal, QTimer
from PySide6.QtGui import (QColor, QCursor, QFont, QFontMetricsF, QGuiApplication, QPainter,
                           QPainterPath, QPen)
from PySide6.QtWidgets import (QCheckBox, QFrame, QHBoxLayout, QLabel, QPushButton, QSizePolicy,
                               QTextBrowser, QToolTip, QVBoxLayout, QWidget)

from ..core import concepts
from ..core.i18n import tr, up

LINK = re.compile(r"\[\[(\w+)\|([^\]]+)\]\]")


def rich(text, theme):
    """Turn lesson markup into HTML: [[key|label]] -> link, newlines -> paragraphs."""
    esc = html.escape(text)
    esc = LINK.sub(lambda m: f'<a href="c:{m.group(1)}">{m.group(2)}</a>', esc)
    paras = "".join(f"<p>{p}</p>" for p in esc.split("\n\n"))
    a2 = theme.p["accent2"]
    return (f"<style>a {{ color: {a2}; text-decoration: none; font-weight: 600; }} "
            f"p {{ margin: 0 0 8px 0; line-height: 140%; }}</style>{paras}")


def plain(text):
    return LINK.sub(lambda m: m.group(2), text)


class Narration(QTextBrowser):
    """Read-only rich text whose concept links emit concept(key) instead of navigating."""
    concept = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setOpenLinks(False)
        self.setOpenExternalLinks(False)
        self.anchorClicked.connect(self._on_anchor)
        self.setFrameShape(QFrame.NoFrame)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

    def _on_anchor(self, url):
        s = url.toString()
        if s.startswith("c:"):
            self.concept.emit(s[2:])


class Canvas(QWidget):
    """A widget that paints itself and keeps a list of clickable regions."""
    clicked = Signal(object)

    def __init__(self, ctx, parent=None):
        super().__init__(parent)
        self.ctx = ctx
        self.hits = []
        self._hover = None
        self.setMouseTracking(True)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.setMinimumSize(320, 240)

    @property
    def th(self):
        return self.ctx.theme

    def add_hit(self, shape, payload, tip=None):
        if isinstance(shape, QRectF):
            path = QPainterPath()
            path.addRect(shape)
        else:
            path = shape
        self.hits.append((path, payload, tip))

    def hit_at(self, pos):
        for path, payload, tip in reversed(self.hits):
            if path.contains(QPointF(pos)):
                return payload, tip
        return None, None

    def paintEvent(self, _e):
        self.hits = []
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing, True)
        p.setRenderHint(QPainter.TextAntialiasing, True)
        try:
            self.paint(p, self.width(), self.height())
        finally:
            p.end()

    def paint(self, p, w, h):
        pass

    def mouseMoveEvent(self, e):
        payload, tip = self.hit_at(e.position())
        self.setCursor(Qt.PointingHandCursor if payload is not None else Qt.ArrowCursor)
        if payload != self._hover:
            self._hover = payload
            self.on_hover(payload)
            if tip:
                QToolTip.showText(e.globalPosition().toPoint(), tip, self)
            else:
                QToolTip.hideText()

    def leaveEvent(self, _e):
        if self._hover is not None:
            self._hover = None
            self.on_hover(None)

    def on_hover(self, payload):
        pass

    def mousePressEvent(self, e):
        if e.button() != Qt.LeftButton:
            return
        payload, _ = self.hit_at(e.position())
        if payload is not None:
            self.clicked.emit(payload)
        else:
            self.on_empty_click(e.position())

    def on_empty_click(self, pos):
        pass

    # ---- drawing helpers
    def text(self, p, x, y, s, size=10.0, color="text", weight=QFont.Normal, kind="ui",
             align=Qt.AlignLeft | Qt.AlignTop, w=None, h=None):
        p.setFont(self.th.font(size, weight, kind))
        p.setPen(self.th.c(color) if isinstance(color, str) else color)
        fm = QFontMetricsF(p.font())
        wrap = False
        if w is None:
            w = fm.horizontalAdvance(s) + 4
        elif fm.horizontalAdvance(s) + 4 > w:
            wrap = True
        if h is None:
            if wrap:
                h = fm.boundingRect(QRectF(0, 0, w, 10000), int(Qt.TextWordWrap), s).height() + 2
            else:
                h = fm.height() + 2
        r = QRectF(x, y, w, h)
        if align & Qt.AlignHCenter:
            r.moveLeft(x - w / 2)
        elif align & Qt.AlignRight:
            r.moveLeft(x - w)
        if align & Qt.AlignVCenter:
            r.moveTop(y - h / 2)
        elif align & Qt.AlignBottom:
            r.moveTop(y - h)
        flags = int(align & (Qt.AlignHorizontal_Mask)) | int(Qt.AlignVCenter)
        if wrap:
            flags |= int(Qt.TextWordWrap)
        p.drawText(r, flags, s)
        return r

    def sym(self, p, x, y, s, size, color="text", align=Qt.AlignHCenter | Qt.AlignVCenter):
        """Draw a particle symbol; "ν_μ" style subscripts are drawn small and lowered."""
        base, _, sub = s.partition("_")
        col = self.th.c(color) if isinstance(color, str) else color
        fb = self.th.font(size, QFont.DemiBold, "head")
        fs = self.th.font(size * 0.55, QFont.DemiBold, "head")
        wb = QFontMetricsF(fb).horizontalAdvance(base)
        ws = QFontMetricsF(fs).horizontalAdvance(sub) if sub else 0.0
        total = wb + ws
        if align & Qt.AlignHCenter:
            x0 = x - total / 2
        elif align & Qt.AlignRight:
            x0 = x - total
        else:
            x0 = x
        hb = QFontMetricsF(fb).height()
        top = y - hb / 2 if align & Qt.AlignVCenter else y
        p.setPen(col)
        p.setFont(fb)
        p.drawText(QRectF(x0, top, wb + 2, hb), int(Qt.AlignLeft | Qt.AlignVCenter), base)
        if sub:
            p.setFont(fs)
            p.drawText(QRectF(x0 + wb, top + hb * 0.38, ws + 2, hb * 0.62), int(Qt.AlignLeft | Qt.AlignVCenter), sub)
        return QRectF(x0, top, total, hb)

    def grid_bg(self, p, w, h, step=28):
        """Fine dotted grid like engineering paper."""
        col = self.th.c("line", 0.35)
        p.setPen(QPen(col, 1.0))
        for x in range(0, int(w), step):
            for y in range(0, int(h), step):
                p.drawPoint(x, y)


class ConceptPopup(QFrame):
    """A floating card that explains a concept, with a plain-language switch and related chips."""
    open_glossary = Signal(str)

    def __init__(self, ctx, parent=None):
        super().__init__(parent, Qt.Popup | Qt.FramelessWindowHint)
        self.ctx = ctx
        self.setObjectName("Popup")
        self.setAttribute(Qt.WA_TranslucentBackground, False)
        self.key = None
        lay = QVBoxLayout(self)
        lay.setContentsMargins(18, 14, 18, 14)
        lay.setSpacing(8)
        top = QHBoxLayout()
        self.eyebrow = QLabel()
        self.eyebrow.setObjectName("Eyebrow")
        top.addWidget(self.eyebrow)
        top.addStretch(1)
        self.close_btn = QPushButton("✕")
        self.close_btn.setObjectName("Icon")
        self.close_btn.clicked.connect(self.hide)
        top.addWidget(self.close_btn)
        lay.addLayout(top)
        self.title = QLabel()
        self.title.setObjectName("StepTitle")
        self.title.setWordWrap(True)
        lay.addWidget(self.title)
        self.body = Narration()
        self.body.concept.connect(self.show_key)
        self.body.setMinimumHeight(120)
        lay.addWidget(self.body, 1)
        self.simple = QCheckBox()
        self.simple.toggled.connect(lambda _v: self._fill())
        lay.addWidget(self.simple)
        self.chips = QHBoxLayout()
        self.chips.setSpacing(6)
        lay.addLayout(self.chips)
        bottom = QHBoxLayout()
        bottom.addStretch(1)
        self.gloss = QPushButton()
        self.gloss.clicked.connect(lambda: (self.hide(), self.open_glossary.emit(self.key)))
        bottom.addWidget(self.gloss)
        lay.addLayout(bottom)
        self.setFixedWidth(440)

    def show_key(self, key, at=None):
        if concepts.get(key, self.ctx.lang) is None:
            return
        self.key = key
        self.simple.blockSignals(True)
        self.simple.setChecked(bool(self.ctx.settings.get("simple_first")))
        self.simple.blockSignals(False)
        self._fill()
        self.adjustSize()
        self.resize(440, min(520, max(300, self.sizeHint().height())))
        if at is not None:
            self._place(at)
        self.show()
        self.raise_()

    def _place(self, at):
        scr = QGuiApplication.screenAt(at) or QGuiApplication.primaryScreen()
        g = scr.availableGeometry()
        x = min(max(g.left() + 8, at.x() + 14), g.right() - self.width() - 8)
        y = min(max(g.top() + 8, at.y() + 14), g.bottom() - self.height() - 8)
        self.move(x, y)

    def _fill(self):
        lang = self.ctx.lang
        c = concepts.get(self.key, lang)
        th = self.ctx.theme
        self.eyebrow.setText(up(tr(lang, "concept")))
        self.title.setText(c["title"])
        txt = c["simple"] if self.simple.isChecked() else c["body"]
        self.body.setHtml(rich(txt, th))
        self.simple.setText(tr(lang, "explain_simply"))
        self.gloss.setText(tr(lang, "open_in_glossary"))
        while self.chips.count():
            it = self.chips.takeAt(0)
            if it.widget():
                it.widget().deleteLater()
        for k in c["see"][:4]:
            cc = concepts.get(k, lang)
            if not cc:
                continue
            b = QPushButton(cc["title"])
            b.setObjectName("Chip")
            b.clicked.connect(lambda _=False, kk=k: self.show_key(kk))
            self.chips.addWidget(b)
        self.chips.addStretch(1)


class Readout(QFrame):
    """Instrument tile: small caps label, big monospace value, unit."""

    def __init__(self, label="", value="—", unit="", parent=None):
        super().__init__(parent)
        self.setObjectName("Card")
        lay = QVBoxLayout(self)
        lay.setContentsMargins(12, 8, 12, 9)
        lay.setSpacing(1)
        self.l = QLabel(up(label))
        self.l.setObjectName("StepCount")
        self.v = QLabel(value)
        self.v.setStyleSheet("font-family: 'JetBrains Mono'; font-size: 15pt; font-weight: 600;")
        self.u = QLabel(unit)
        self.u.setObjectName("Small")
        lay.addWidget(self.l)
        row = QHBoxLayout()
        row.setSpacing(6)
        row.addWidget(self.v)
        row.addWidget(self.u, 0, Qt.AlignBottom)
        row.addStretch(1)
        lay.addLayout(row)

    def set(self, value, unit=None, label=None):
        self.v.setText(value)
        if unit is not None:
            self.u.setText(unit)
        if label is not None:
            self.l.setText(up(label))


def hair():
    f = QFrame()
    f.setObjectName("Hair")
    return f


def fmt_sci(x, digits=3):
    """1.23 × 10⁴ style."""
    if x == 0 or x is None:
        return "0"
    e = int(math.floor(math.log10(abs(x))))
    if -2 <= e <= 4:
        return f"{x:.{max(0, digits - 1 - max(e, 0))}f}" if e >= 0 else f"{x:.{digits + 1}f}"
    m = x / 10 ** e
    sup = str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
    return f"{m:.{digits - 1}f} × 10{sup}"


def lerp_color(a: QColor, b: QColor, t: float) -> QColor:
    t = max(0.0, min(1.0, t))
    return QColor(int(a.red() + (b.red() - a.red()) * t), int(a.green() + (b.green() - a.green()) * t),
                  int(a.blue() + (b.blue() - a.blue()) * t), int(a.alpha() + (b.alpha() - a.alpha()) * t))
