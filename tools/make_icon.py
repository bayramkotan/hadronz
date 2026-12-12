"""Draw the app icon (data/icon.png, packaging/icon.ico, packaging/icon.icns source PNG)."""
import math
import os
import pathlib
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QGuiApplication, QImage, QPainter, QPainterPath, QPen, QRadialGradient

ROOT = pathlib.Path(__file__).resolve().parents[1]


def draw(size=512):
    img = QImage(size, size, QImage.Format_ARGB32)
    img.fill(Qt.transparent)
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    s = size / 512
    p.setPen(Qt.NoPen)
    p.setBrush(QColor("#0B1120"))
    p.drawRoundedRect(QRectF(16 * s, 16 * s, 480 * s, 480 * s), 110 * s, 110 * s)
    c = QPointF(256 * s, 256 * s)
    # ring = the LHC
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(QColor("#F5A524"), 22 * s))
    p.drawEllipse(c, 168 * s, 168 * s)
    p.setPen(QPen(QColor("#4CC9F0"), 7 * s))
    p.drawEllipse(c, 140 * s, 140 * s)
    # collision: curved tracks from the centre
    cols = ["#FFD166", "#FF5D6C", "#7CF29A", "#7FB2FF", "#B78CFF", "#FFD166"]
    for i in range(6):
        a0 = i * math.pi / 3 + 0.3
        R = (60 + 40 * (i % 3)) * s
        h = 1 if i % 2 else -1
        path = QPainterPath(c)
        for k in range(1, 40):
            t = k / 40 * 1.1
            a = a0 - h * t
            x = c.x() + h * R * (math.sin(a0) - math.sin(a))
            y = c.y() - h * R * (-math.cos(a0) + math.cos(a))
            if math.hypot(x - c.x(), y - c.y()) > 128 * s:
                break
            path.lineTo(x, y)
        p.setPen(QPen(QColor(cols[i]), 9 * s, Qt.SolidLine, Qt.RoundCap))
        p.drawPath(path)
    g = QRadialGradient(c, 60 * s)
    g.setColorAt(0, QColor(255, 240, 200, 255))
    g.setColorAt(1, QColor(255, 180, 60, 0))
    p.setPen(Qt.NoPen)
    p.setBrush(g)
    p.drawEllipse(c, 60 * s, 60 * s)
    p.end()
    return img


def main():
    QGuiApplication(sys.argv[:1])
    img = draw(512)
    (ROOT / "src" / "hadronz" / "data").mkdir(parents=True, exist_ok=True)
    img.save(str(ROOT / "src" / "hadronz" / "data" / "icon.png"))
    (ROOT / "packaging").mkdir(exist_ok=True)
    img.save(str(ROOT / "packaging" / "icon.png"))
    try:
        from PIL import Image
        im = Image.open(ROOT / "packaging" / "icon.png")
        im.save(ROOT / "packaging" / "icon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    except Exception as e:  # Pillow missing: the .ico is optional
        print("ico skipped:", e)
    print("icon written")


if __name__ == "__main__":
    main()
