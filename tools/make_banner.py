"""Draw docs/banner.png (README header): python tools/make_banner.py"""
import math
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import os  # noqa: E402
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtCore import QPointF, QRectF, Qt  # noqa: E402
from PySide6.QtGui import (QColor, QFont, QGuiApplication, QImage, QLinearGradient, QPainter, QPainterPath,  # noqa: E402
                           QPen, QRadialGradient)

from hadronz.ui import theme as T  # noqa: E402

W, H = 1600, 480


def main():
    app = QGuiApplication(sys.argv[:1])
    T.load_fonts()
    img = QImage(W, H, QImage.Format_ARGB32_Premultiplied)
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    g = QLinearGradient(0, 0, W, H)
    g.setColorAt(0, QColor("#070b14"))
    g.setColorAt(1, QColor("#101a2c"))
    p.fillRect(0, 0, W, H, g)
    # event display on the right: detector rings and curling tracks from the vertex
    cx, cy = W - 330, H / 2
    glow = QRadialGradient(cx, cy, 300)
    glow.setColorAt(0, QColor(245, 165, 36, 60))
    glow.setColorAt(1, QColor(245, 165, 36, 0))
    p.fillRect(0, 0, W, H, glow)
    for r, col, w in ((40, "#26354f", 1.2), (90, "#1d2b44", 10), (150, "#123a4a", 26), (205, "#3d2e12", 34),
                      (260, "#2b1a28", 20), (300, "#3a1726", 6)):
        p.setPen(QPen(QColor(col), w))
        p.setBrush(Qt.NoBrush)
        p.drawEllipse(QPointF(cx, cy), r, r)
    rnd = random.Random(7)
    cols = ["#3ddc97", "#ff5c8a", "#ffd75e", "#9fb4d6", "#3fc1e6"]
    for i in range(46):
        phi = rnd.uniform(0, 2 * math.pi)
        rho = rnd.choice([60, 90, 140, 220, 400, 900, 2000])
        s = rnd.choice([-1, 1])
        rmax = rnd.choice([150, 205, 300])
        col = QColor(rnd.choice(cols))
        col.setAlpha(210 if rho > 300 else 120)
        path = QPainterPath(QPointF(cx, cy))
        for k in range(1, 160):
            a = k / 160 * math.pi
            r = 2 * rho * math.sin(a / 2)
            if r > rmax:
                break
            ang = phi + s * a / 2
            path.lineTo(cx + r * math.cos(ang), cy - r * math.sin(ang))
        p.setPen(QPen(col, 2.2 if rho > 300 else 1.2))
        p.drawPath(path)
    for i in range(2):   # two photons: dashed towers
        phi = 0.6 + i * math.pi * 1.05
        p.setPen(QPen(QColor("#ffd75e"), 3, Qt.DashLine))
        p.drawLine(QPointF(cx, cy), QPointF(cx + 150 * math.cos(phi), cy - 150 * math.sin(phi)))
        p.setPen(QPen(QColor("#3fc1e6"), 12))
        p.drawLine(QPointF(cx + 152 * math.cos(phi), cy - 152 * math.sin(phi)),
                   QPointF(cx + 190 * math.cos(phi), cy - 190 * math.sin(phi)))
    # fade the display into the text side
    fade = QLinearGradient(0, 0, W, 0)
    fade.setColorAt(0.42, QColor(7, 11, 20, 255))
    fade.setColorAt(0.70, QColor(7, 11, 20, 0))
    p.fillRect(0, 0, W, H, fade)
    # icon + wordmark
    icon = QImage(str(ROOT / "src/hadronz/data/icon.png"))
    p.drawImage(QRectF(96, 120, 120, 120), icon)
    f = QFont("Space Grotesk")
    f.setPixelSize(112)
    f.setWeight(QFont.Bold)
    f.setLetterSpacing(QFont.PercentageSpacing, 97)
    p.setFont(f)
    p.setPen(QColor("#e7ecf5"))
    p.drawText(QRectF(244, 104, 700, 150), Qt.AlignLeft | Qt.AlignVCenter, "hadron")
    fm = p.fontMetrics()
    p.setPen(QColor("#f5a524"))
    p.drawText(QRectF(244 + fm.horizontalAdvance("hadron"), 104, 200, 150), Qt.AlignLeft | Qt.AlignVCenter, "z")
    f2 = QFont("Inter")
    f2.setPixelSize(30)
    p.setFont(f2)
    p.setPen(QColor("#c9d3e6"))
    p.drawText(QRectF(100, 276, 860, 44), Qt.AlignLeft, "Particle physics, CERN and the LHC —")
    p.drawText(QRectF(100, 316, 860, 44), Qt.AlignLeft, "learn by simulation, analyse like the experiments.")
    f3 = QFont("JetBrains Mono")
    f3.setPixelSize(19)
    p.setFont(f3)
    p.setPen(QColor("#8a96ad"))
    p.drawText(QRectF(100, 392, 900, 30), Qt.AlignLeft,
               "13 modules · statistics lab (pyhf) · Python · Node · Rust · web")
    p.end()
    out = ROOT / "docs" / "banner.png"
    img.save(str(out))
    print(out)


if __name__ == "__main__":
    main()
