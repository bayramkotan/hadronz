"""Base class of every module page: header, toolbar, lesson steps and animation hooks."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QLabel, QVBoxLayout, QWidget

from ...core import lessons
from ...core.i18n import PAGES, tr


class Page(QWidget):
    key = ""
    has_lesson = True

    def __init__(self, ctx, parent=None):
        super().__init__(parent)
        self.ctx = ctx
        self.setObjectName("Page")
        self.step = 0
        self.t = 0.0           # seconds since the step started
        self.playing = False
        outer = QVBoxLayout(self)
        outer.setContentsMargins(26, 18, 26, 14)
        outer.setSpacing(12)
        head = QHBoxLayout()
        head.setSpacing(16)
        titles = QVBoxLayout()
        titles.setSpacing(2)
        idx = PAGES.index(self.key) + 1 if self.key in PAGES else 0
        eb = f"{tr(self.lang, 'module')} {idx:02d}" if idx else tr(self.lang, "learn")
        self.eyebrow = QLabel(eb)
        self.eyebrow.setObjectName("Eyebrow")
        self.title = QLabel(tr(self.lang, "page_" + self.key))
        self.title.setObjectName("Title")
        self.subtitle = QLabel(tr(self.lang, "sub_" + self.key))
        self.subtitle.setObjectName("Subtitle")
        self.subtitle.setWordWrap(True)
        titles.addWidget(self.eyebrow)
        titles.addWidget(self.title)
        titles.addWidget(self.subtitle)
        head.addLayout(titles, 0)
        head.addStretch(1)
        self.toolbar = QHBoxLayout()
        self.toolbar.setSpacing(8)
        head.addLayout(self.toolbar, 0)
        head.setAlignment(self.toolbar, Qt.AlignBottom)
        outer.addLayout(head)
        self.body = QVBoxLayout()
        self.body.setSpacing(10)
        outer.addLayout(self.body, 1)

    def tool_button(self, text, checkable=True):
        from PySide6.QtWidgets import QPushButton
        b = QPushButton(text)
        b.setCheckable(checkable)
        b.setMinimumWidth(b.sizeHint().width() + 6)
        self.toolbar.addWidget(b)
        return b

    # ---- context shortcuts
    @property
    def lang(self):
        return self.ctx.lang

    @property
    def th(self):
        return self.ctx.theme

    def T(self, key, **kw):
        return tr(self.lang, key, **kw)

    # ---- lesson
    def steps(self):
        return lessons.steps(self.key) if self.has_lesson else []

    def set_step(self, i):
        st = self.steps()
        if not st:
            return
        self.step = max(0, min(i, len(st) - 1))
        self.t = 0.0
        self.apply_state(dict(st[self.step]["state"]), self.step)
        self.update_all()

    def apply_state(self, state, index):
        pass

    def step_duration(self):
        return float(self.ctx.settings.get("step_secs", 9.0))

    def tick(self, dt):
        """Called ~33 times a second while the page is visible."""
        self.t += dt

    def update_all(self):
        for w in self.findChildren(QWidget):
            if hasattr(w, "paint"):
                w.update()

    def on_play(self, playing):
        self.playing = playing

    # ---- export hooks
    def export_widget(self):
        return self

    def export_event(self):
        return None

    def new_event(self):
        pass
