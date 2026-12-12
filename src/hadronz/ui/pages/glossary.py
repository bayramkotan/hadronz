"""Glossary: every concept, searchable, with a plain-language switch."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QCheckBox, QHBoxLayout, QLabel, QLineEdit, QListWidget, QListWidgetItem,
                               QPushButton, QVBoxLayout, QWidget)

from ...core import concepts
from ..widgets import Narration, rich
from .base import Page


class GlossaryPage(Page):
    key = "glossary"
    has_lesson = False

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        row = QHBoxLayout()
        row.setSpacing(16)
        left = QVBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText(self.T("search"))
        self.search.textChanged.connect(self.fill)
        left.addWidget(self.search)
        self.list = QListWidget()
        self.list.currentItemChanged.connect(self._pick)
        left.addWidget(self.list, 1)
        self.count = QLabel("")
        self.count.setObjectName("Small")
        left.addWidget(self.count)
        wl = QWidget()
        wl.setLayout(left)
        wl.setFixedWidth(int(320 * self.th.scale))
        row.addWidget(wl)
        right = QVBoxLayout()
        right.setSpacing(10)
        self.title_l = QLabel("")
        self.title_l.setObjectName("Title")
        self.title_l.setWordWrap(True)
        right.addWidget(self.title_l)
        self.simple = QCheckBox(self.T("explain_simply"))
        self.simple.setChecked(bool(ctx.settings.get("simple_first")))
        self.simple.toggled.connect(lambda _v: self.show_key(self.cur))
        right.addWidget(self.simple)
        self.text = Narration()
        self.text.concept.connect(self.select)
        self.text.setStyleSheet("font-size: %.1fpt;" % (12 * self.th.scale))
        right.addWidget(self.text, 1)
        self.chips = QHBoxLayout()
        right.addLayout(self.chips)
        wr = QWidget()
        wr.setLayout(right)
        row.addWidget(wr, 1)
        self.body.addLayout(row, 1)
        self.cur = None
        self.fill()

    def fill(self, *_):
        q = self.search.text().strip().lower()
        self.list.clear()
        items = []
        for k in concepts.keys():
            c = concepts.get(k, self.lang)
            if not q or q in c["title"].lower() or q in c["body"].lower():
                items.append((c["title"].lower(), k, c["title"]))
        items.sort()
        for _, k, t in items:
            it = QListWidgetItem(t)
            it.setData(Qt.UserRole, k)
            self.list.addItem(it)
        self.count.setText(self.T("n_concepts", n=len(items)))
        if self.list.count() and self.list.currentRow() < 0:
            self.list.setCurrentRow(0)

    def _pick(self, cur, _prev):
        if cur is not None:
            self.show_key(cur.data(Qt.UserRole))

    def select(self, key):
        self.search.clear()
        for i in range(self.list.count()):
            if self.list.item(i).data(Qt.UserRole) == key:
                self.list.setCurrentRow(i)
                return

    def show_key(self, key):
        if not key:
            return
        self.cur = key
        c = concepts.get(key, self.lang)
        self.title_l.setText(c["title"])
        self.text.setHtml(rich(c["simple"] if self.simple.isChecked() else c["body"], self.th))
        while self.chips.count():
            it = self.chips.takeAt(0)
            if it.widget():
                it.widget().hide()
                it.widget().deleteLater()
        for k in c["see"]:
            cc = concepts.get(k, self.lang)
            b = QPushButton(cc["title"])
            b.setObjectName("Chip")
            b.clicked.connect(lambda _=False, kk=k: self.select(kk))
            self.chips.addWidget(b)
        self.chips.addStretch(1)
