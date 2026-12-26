"""Small plotting helpers shared by the newer modules: axes, curves, log scales and bars."""
import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QFont, QPainterPath, QPen


class Axes:
    def __init__(self, canvas, p, rect, xlo, xhi, ylo, yhi, xlog=False, ylog=False):
        self.c, self.p, self.r = canvas, p, rect
        self.xlo, self.xhi, self.ylo, self.yhi = xlo, xhi, ylo, yhi
        self.xlog, self.ylog = xlog, ylog

    def X(self, x):
        if self.xlog:
            x = math.log10(max(x, 1e-300))
            lo, hi = math.log10(self.xlo), math.log10(self.xhi)
        else:
            lo, hi = self.xlo, self.xhi
        return self.r.left() + (x - lo) / (hi - lo) * self.r.width()

    def Y(self, y):
        if self.ylog:
            y = math.log10(max(y, 1e-300))
            lo, hi = math.log10(self.ylo), math.log10(self.yhi)
        else:
            lo, hi = self.ylo, self.yhi
        return self.r.bottom() - (y - lo) / (hi - lo) * self.r.height()

    def frame(self, xticks=(), yticks=(), xlabel="", ylabel=""):
        th = self.c.th
        p = self.p
        p.setPen(QPen(th.c("line"), 1))
        p.setBrush(Qt.NoBrush)
        p.drawRect(self.r)
        for v, lab in xticks:
            x = self.X(v)
            p.setPen(QPen(th.c("line", 0.5), 1, Qt.DotLine))
            p.drawLine(QPointF(x, self.r.top()), QPointF(x, self.r.bottom()))
            self.c.text(p, x, self.r.bottom() + 5, lab, 8, "muted", QFont.Normal, "mono", Qt.AlignHCenter)
        for v, lab in yticks:
            y = self.Y(v)
            p.setPen(QPen(th.c("line", 0.5), 1, Qt.DotLine))
            p.drawLine(QPointF(self.r.left(), y), QPointF(self.r.right(), y))
            self.c.text(p, self.r.left() - 6, y, lab, 8, "muted", QFont.Normal, "mono", Qt.AlignRight | Qt.AlignVCenter)
        if xlabel:
            self.c.text(p, self.r.right(), self.r.bottom() + 20, xlabel, 8.5, "muted", QFont.Normal, "mono",
                        Qt.AlignRight)
        if ylabel:
            self.c.text(p, self.r.left(), self.r.top() - 20, ylabel, 8.5, "muted", QFont.DemiBold, "mono")

    def curve(self, pts, color, width=2.0, style=Qt.SolidLine):
        path = QPainterPath()
        first = True
        for x, y in pts:
            q = QPointF(self.X(x), self.Y(y))
            if first:
                path.moveTo(q)
                first = False
            else:
                path.lineTo(q)
        self.p.save()
        self.p.setClipRect(self.r.adjusted(-1, -1, 1, 1))
        self.p.setBrush(Qt.NoBrush)
        self.p.setPen(QPen(self.c.th.c(color) if isinstance(color, str) else color, width, style))
        self.p.drawPath(path)
        self.p.restore()

    def vline(self, x, color, label="", style=Qt.DashLine):
        xx = self.X(x)
        self.p.setPen(QPen(self.c.th.c(color, 0.8), 1.2, style))
        self.p.drawLine(QPointF(xx, self.r.top()), QPointF(xx, self.r.bottom()))
        if label:
            self.c.text(self.p, xx + 4, self.r.top() + 4, label, 8.5, color, QFont.DemiBold, "mono")


def legend(canvas, p, x, y, items):
    th = canvas.th
    for i, (color, label) in enumerate(items):
        yy = y + 18 * i
        p.setPen(QPen(th.c(color), 2.5))
        p.drawLine(QPointF(x, yy + 8), QPointF(x + 18, yy + 8))
        canvas.text(p, x + 26, yy, label, 9, "text", QFont.Normal, "ui")


def log_ticks(lo_exp, hi_exp, fmt=None):
    out = []
    for e in range(lo_exp, hi_exp + 1):
        sup = str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
        out.append((10.0 ** e, fmt(e) if fmt else f"10{sup}"))
    return out
