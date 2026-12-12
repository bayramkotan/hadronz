"""Themes, fonts and the application style sheet."""
from importlib import resources

from PySide6.QtGui import QColor, QFont, QFontDatabase

THEMES = {
    "observatory": {
        "dark": True,
        "bg": "#090D16", "panel": "#0F1522", "panel2": "#151D2E", "line": "#223049",
        "text": "#E8EDF6", "muted": "#8A97AE", "faint": "#4A5670",
        "accent": "#F5A524", "accent2": "#4CC9F0", "good": "#3DDC97", "warn": "#FFB547",
        "bad": "#FF5D6C",
        "quark": "#B78CFF", "lepton": "#4CC9F0", "gauge": "#F5A524", "scalar": "#FF5D8F",
        "hadron": "#3DDC97",
        "pixel": "#6C7A96", "strip": "#4F6287", "trt": "#3B4E73", "ecal": "#2E8B57", "hcal": "#3D5A9E",
        "solenoid": "#5B5F6B", "muon": "#8A6A3A", "beampipe": "#9AA6BD",
        "t_e": "#FFD166", "t_mu": "#FF5D6C", "t_gamma": "#7CF29A", "t_had": "#7FB2FF",
        "t_pu": "#3B4A66", "t_nu": "#FF8FE0",
    },
    "aurora": {
        "dark": True,
        "bg": "#0B0B18", "panel": "#12122A", "panel2": "#1A1A38", "line": "#2A2A52",
        "text": "#ECEBFF", "muted": "#9C9AC8", "faint": "#55548A",
        "accent": "#A78BFA", "accent2": "#34D399", "good": "#34D399", "warn": "#FBBF24",
        "bad": "#FB7185",
        "quark": "#C4B5FD", "lepton": "#67E8F9", "gauge": "#FBBF24", "scalar": "#FB7185",
        "hadron": "#34D399",
        "pixel": "#6E6C9E", "strip": "#55538A", "trt": "#44427A", "ecal": "#1F9D74", "hcal": "#4F46A5",
        "solenoid": "#5A5878", "muon": "#8F6B3E", "beampipe": "#B3B1DA",
        "t_e": "#FDE68A", "t_mu": "#FB7185", "t_gamma": "#86EFAC", "t_had": "#93C5FD",
        "t_pu": "#38375E", "t_nu": "#F0ABFC",
    },
    "bubble": {
        "dark": True,
        "bg": "#0E1311", "panel": "#141B18", "panel2": "#1B2420", "line": "#2B3832",
        "text": "#EAE6D8", "muted": "#A29D88", "faint": "#5D6358",
        "accent": "#E2C16B", "accent2": "#7FD1B9", "good": "#9BD67F", "warn": "#E2C16B",
        "bad": "#E77B6A",
        "quark": "#D9A6E8", "lepton": "#7FD1B9", "gauge": "#E2C16B", "scalar": "#E77B6A",
        "hadron": "#9BD67F",
        "pixel": "#6E7A70", "strip": "#56655B", "trt": "#455449", "ecal": "#5B8C5A", "hcal": "#4A6E8A",
        "solenoid": "#5E5E55", "muon": "#8C7442", "beampipe": "#B8B4A2",
        "t_e": "#F2D98D", "t_mu": "#E77B6A", "t_gamma": "#A9E58E", "t_had": "#A8C8E8",
        "t_pu": "#3A4740", "t_nu": "#E3A9F0",
    },
    "paper": {
        "dark": False,
        "bg": "#F3EFE6", "panel": "#FBF8F2", "panel2": "#EEE8DC", "line": "#D8CFBE",
        "text": "#1D1A15", "muted": "#6C6455", "faint": "#ADA391",
        "accent": "#C2410C", "accent2": "#1D4ED8", "good": "#15803D", "warn": "#B45309",
        "bad": "#B91C1C",
        "quark": "#7C3AED", "lepton": "#0369A1", "gauge": "#B45309", "scalar": "#BE185D",
        "hadron": "#15803D",
        "pixel": "#9C9484", "strip": "#B5AC98", "trt": "#C8C0AE", "ecal": "#6FA287", "hcal": "#8EA3C8",
        "solenoid": "#A7A39A", "muon": "#C9A56A", "beampipe": "#7C7464",
        "t_e": "#B45309", "t_mu": "#B91C1C", "t_gamma": "#15803D", "t_had": "#1D4ED8",
        "t_pu": "#CFC7B6", "t_nu": "#BE185D",
    },
    "contrast": {
        "dark": True,
        "bg": "#000000", "panel": "#0A0A0A", "panel2": "#141414", "line": "#FFFFFF",
        "text": "#FFFFFF", "muted": "#E0E0E0", "faint": "#9A9A9A",
        "accent": "#FFE600", "accent2": "#00E5FF", "good": "#00FF7F", "warn": "#FFE600",
        "bad": "#FF3B3B",
        "quark": "#FF66FF", "lepton": "#00E5FF", "gauge": "#FFE600", "scalar": "#FF3B3B",
        "hadron": "#00FF7F",
        "pixel": "#BBBBBB", "strip": "#999999", "trt": "#777777", "ecal": "#00C060", "hcal": "#3D7BFF",
        "solenoid": "#888888", "muon": "#FFA000", "beampipe": "#FFFFFF",
        "t_e": "#FFE600", "t_mu": "#FF3B3B", "t_gamma": "#00FF7F", "t_had": "#00E5FF",
        "t_pu": "#555555", "t_nu": "#FF66FF",
    },
}
THEME_ORDER = ["observatory", "aurora", "bubble", "paper", "contrast"]

FAMILIES = {"ui": "Inter", "head": "Space Grotesk", "mono": "JetBrains Mono"}
_loaded = False


def load_fonts():
    """Register the bundled OFL fonts (Inter, Space Grotesk, JetBrains Mono)."""
    global _loaded
    if _loaded:
        return
    _loaded = True
    base = resources.files("hadronz").joinpath("data/fonts")
    for name in ("Inter.ttf", "SpaceGrotesk.ttf", "JetBrainsMono.ttf"):
        try:
            data = base.joinpath(name).read_bytes()
            QFontDatabase.addApplicationFontFromData(data)
        except Exception:
            pass


class Theme:
    def __init__(self, key="observatory", scale=1.0, ui_family=None):
        self.key = key if key in THEMES else "observatory"
        self.p = THEMES[self.key]
        self.scale = scale
        self.ui_family = ui_family or FAMILIES["ui"]

    def c(self, name, alpha=None):
        col = QColor(self.p.get(name, name))
        if alpha is not None:
            col.setAlphaF(alpha)
        return col

    @property
    def dark(self):
        return self.p["dark"]

    def font(self, size=10.0, weight=QFont.Normal, kind="ui"):
        fam = self.ui_family if kind == "ui" else FAMILIES[kind]
        f = QFont(fam)
        f.setPointSizeF(size * self.scale)
        f.setWeight(weight)
        if kind == "head":
            f.setLetterSpacing(QFont.PercentageSpacing, 98)
        if kind == "mono":
            f.setStyleHint(QFont.Monospace)
        return f

    def qss(self):
        p = self.p
        s = self.scale
        fam = self.ui_family
        return f"""
* {{ font-family: "{fam}"; font-size: {10 * s:.1f}pt; color: {p['text']}; }}
QMainWindow, QDialog {{ background: {p['bg']}; }}
QWidget#Rail {{ background: {p['panel']}; border-right: 1px solid {p['line']}; }}
QWidget#Guide {{ background: {p['panel']}; border-left: 1px solid {p['line']}; }}
QWidget#Player {{ background: {p['panel']}; border-top: 1px solid {p['line']}; }}
QWidget#Page, QWidget#Stage {{ background: {p['bg']}; }}
QLabel#Eyebrow {{ color: {p['accent']}; font-family: "JetBrains Mono"; font-size: {8.5 * s:.1f}pt;
  letter-spacing: 2px; }}
QLabel#Title {{ font-family: "Space Grotesk"; font-size: {21 * s:.1f}pt; font-weight: 600; }}
QLabel#Subtitle {{ color: {p['muted']}; font-size: {10.5 * s:.1f}pt; }}
QLabel#Muted {{ color: {p['muted']}; }}
QLabel#Small {{ color: {p['muted']}; font-size: {8.5 * s:.1f}pt; }}
QLabel#StepCount {{ color: {p['muted']}; font-family: "JetBrains Mono"; font-size: {8.5 * s:.1f}pt;
  letter-spacing: 1px; }}
QLabel#StepTitle {{ font-family: "Space Grotesk"; font-size: {15 * s:.1f}pt; font-weight: 600; }}
QLabel#Brand {{ font-family: "Space Grotesk"; font-size: {19 * s:.1f}pt; font-weight: 700; }}
QLabel#BrandSub {{ color: {p['muted']}; font-size: {8.5 * s:.1f}pt; }}
QTextBrowser {{ background: {p['panel']}; border: none; color: {p['text']};
  selection-background-color: {p['accent']}; }}
QPushButton#Nav {{ text-align: left; padding: {7 * s:.0f}px {10 * s:.0f}px; border: none;
  border-radius: 6px; background: transparent; color: {p['muted']}; }}
QPushButton#Nav:hover {{ background: {p['panel2']}; color: {p['text']}; }}
QPushButton#Nav:checked {{ background: {p['panel2']}; color: {p['text']};
  border-left: 3px solid {p['accent']}; }}
QPushButton {{ background: {p['panel2']}; border: 1px solid {p['line']}; border-radius: 6px;
  padding: {5 * s:.0f}px {11 * s:.0f}px; }}
QPushButton:hover {{ border-color: {p['accent']}; }}
QPushButton:pressed {{ background: {p['line']}; }}
QPushButton:checked {{ border-color: {p['accent']}; color: {p['accent']}; }}
QPushButton#Primary {{ background: {p['accent']}; color: {p['bg']}; border: none; font-weight: 600; }}
QPushButton#Primary:hover {{ background: {p['warn']}; }}
QPushButton#Icon {{ padding: {4 * s:.0f}px; min-width: {30 * s:.0f}px; min-height: {26 * s:.0f}px;
  font-family: "JetBrains Mono"; }}
QPushButton#Play {{ background: {p['accent']}; color: {p['bg']}; border: none; border-radius: 16px;
  min-width: {34 * s:.0f}px; min-height: {32 * s:.0f}px; font-weight: 700; }}
QPushButton#Chip {{ border-radius: 11px; padding: {2 * s:.0f}px {9 * s:.0f}px; color: {p['accent2']};
  background: transparent; border: 1px solid {p['line']}; font-size: {8.5 * s:.1f}pt; }}
QPushButton#Chip:hover {{ border-color: {p['accent2']}; }}
QComboBox, QSpinBox, QDoubleSpinBox, QLineEdit {{ background: {p['panel2']}; border: 1px solid {p['line']};
  border-radius: 6px; padding: {3 * s:.0f}px {7 * s:.0f}px; }}
QComboBox:hover, QLineEdit:focus {{ border-color: {p['accent']}; }}
QComboBox QAbstractItemView {{ background: {p['panel2']}; border: 1px solid {p['line']};
  selection-background-color: {p['accent']}; selection-color: {p['bg']}; }}
QSlider::groove:horizontal {{ height: 4px; background: {p['line']}; border-radius: 2px; }}
QSlider::sub-page:horizontal {{ background: {p['accent']}; border-radius: 2px; }}
QSlider::handle:horizontal {{ background: {p['text']}; width: 14px; height: 14px; margin: -5px 0;
  border-radius: 7px; }}
QCheckBox::indicator {{ width: 15px; height: 15px; border: 1px solid {p['line']}; border-radius: 4px;
  background: {p['panel2']}; }}
QCheckBox::indicator:checked {{ background: {p['accent']}; border-color: {p['accent']}; }}
QMenuBar {{ background: {p['panel']}; border-bottom: 1px solid {p['line']}; }}
QMenuBar::item {{ padding: 4px 10px; background: transparent; }}
QMenuBar::item:selected {{ background: {p['panel2']}; }}
QMenu {{ background: {p['panel']}; border: 1px solid {p['line']}; padding: 4px; }}
QMenu::item {{ padding: 5px 22px 5px 18px; border-radius: 4px; }}
QMenu::item:selected {{ background: {p['panel2']}; color: {p['accent']}; }}
QMenu::separator {{ height: 1px; background: {p['line']}; margin: 4px 6px; }}
QTabWidget::pane {{ border: 1px solid {p['line']}; border-radius: 6px; top: -1px; }}
QTabBar::tab {{ padding: 6px 14px; background: transparent; color: {p['muted']}; border: none; }}
QTabBar::tab:selected {{ color: {p['text']}; border-bottom: 2px solid {p['accent']}; }}
QScrollBar:vertical {{ background: transparent; width: 9px; }}
QScrollBar::handle:vertical {{ background: {p['line']}; border-radius: 4px; min-height: 28px; }}
QScrollBar::add-line, QScrollBar::sub-line {{ height: 0; width: 0; }}
QScrollBar:horizontal {{ background: transparent; height: 9px; }}
QScrollBar::handle:horizontal {{ background: {p['line']}; border-radius: 4px; min-width: 28px; }}
QTableWidget, QListWidget, QTreeWidget {{ background: {p['panel']}; border: 1px solid {p['line']};
  border-radius: 6px; gridline-color: {p['line']}; }}
QHeaderView::section {{ background: {p['panel2']}; border: none; border-bottom: 1px solid {p['line']};
  padding: 4px 6px; color: {p['muted']}; }}
QListWidget::item {{ padding: 6px; border-radius: 4px; }}
QListWidget::item:selected {{ background: {p['panel2']}; color: {p['accent']}; }}
QToolTip {{ background: {p['panel2']}; color: {p['text']}; border: 1px solid {p['line']}; padding: 5px; }}
QFrame#Card {{ background: {p['panel']}; border: 1px solid {p['line']}; border-radius: 10px; }}
QFrame#Popup {{ background: {p['panel']}; border: 1px solid {p['accent']}; border-radius: 10px; }}
QFrame#Hair {{ background: {p['line']}; max-height: 1px; min-height: 1px; }}
QSplitter::handle {{ background: {p['line']}; }}
QStatusBar {{ background: {p['panel']}; color: {p['muted']}; border-top: 1px solid {p['line']}; }}
"""
