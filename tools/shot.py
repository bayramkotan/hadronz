"""Render pages offscreen to PNG for checking: python tools/shot.py page[:step] ... """
import os, sys, tempfile
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from PySide6.QtWidgets import QApplication
from hadronz.ui import theme as T
from hadronz.ui.app import MainWindow
from hadronz.core.settings import Settings
app = QApplication(sys.argv[:1])
T.load_fonts()
out = os.environ.get("SHOT_DIR", "/tmp/shots")
os.makedirs(out, exist_ok=True)
s = Settings(os.path.join(tempfile.mkdtemp(), "s.json"))
s["check_updates"] = False
s["lang"] = os.environ.get("SHOT_LANG", "tr")
s["theme"] = os.environ.get("SHOT_THEME", "observatory")
w = MainWindow(s)
w.resize(1600, 960)
w.show()
for spec in sys.argv[1:]:
    page, _, step = spec.partition(":")
    w.show_page(page)
    w.goto_step(int(step or 0))
    for _ in range(int(os.environ.get("SHOT_TICKS", "60"))):
        w.current.tick(0.05)
    app.processEvents()
    fn = os.path.join(out, f"{page}_{step or 0}_{s['theme']}_{s['lang']}.png")
    w.grab().save(fn)
    print(fn)
