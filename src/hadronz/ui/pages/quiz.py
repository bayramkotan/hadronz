"""Quiz: multiple-choice questions per module, with the concept to read after each answer."""
import random

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QButtonGroup, QComboBox, QHBoxLayout, QLabel, QPushButton, QRadioButton,
                               QVBoxLayout)

from ...core import concepts, quiz
from ...core.i18n import tr
from .base import Page


class QuizPage(Page):
    key = "quiz"
    has_lesson = False

    def __init__(self, ctx, parent=None):
        super().__init__(ctx, parent)
        self.topic = QComboBox()
        self.topic.addItem(self.T("quiz_all"), "all")
        for t in quiz.topics():
            self.topic.addItem(self.T("page_" + t), t)
        self.topic.currentIndexChanged.connect(self.start)
        self.toolbar.addWidget(QLabel(self.T("quiz_topic")))
        self.toolbar.addWidget(self.topic)
        card = QVBoxLayout()
        card.setSpacing(12)
        self.count = QLabel("")
        self.count.setObjectName("Eyebrow")
        card.addWidget(self.count)
        self.q = QLabel("")
        self.q.setObjectName("StepTitle")
        self.q.setWordWrap(True)
        card.addWidget(self.q)
        self.group = QButtonGroup(self)
        self.opts = []
        for i in range(4):
            r = QRadioButton("")
            r.setStyleSheet("QRadioButton { padding: 8px; font-size: %.1fpt; }" % (11.5 * self.th.scale))
            self.group.addButton(r, i)
            self.opts.append(r)
            card.addWidget(r)
        self.result = QLabel("")
        self.result.setWordWrap(True)
        card.addWidget(self.result)
        row = QHBoxLayout()
        self.more = QPushButton("")
        self.more.setObjectName("Chip")
        self.more.clicked.connect(lambda: self.ctx.show_concept(self.cur["concept"]))
        row.addWidget(self.more)
        row.addStretch(1)
        self.score_l = QLabel("")
        self.score_l.setObjectName("StepCount")
        row.addWidget(self.score_l)
        self.btn = QPushButton(self.T("quiz_check"))
        self.btn.setObjectName("Primary")
        self.btn.clicked.connect(self.act)
        row.addWidget(self.btn)
        card.addLayout(row)
        card.addStretch(1)
        self.body.addLayout(card, 1)
        self.start()

    def start(self, *_):
        t = self.topic.currentData()
        qs = [q for q in quiz.Q if t == "all" or q["topic"] == t]
        rnd = random.Random()
        rnd.shuffle(qs)
        self.qs = qs[:10] if t == "all" else qs
        self.i = 0
        self.score = 0
        self.answered = False
        self.show_q()

    def show_q(self):
        th = self.th
        if self.i >= len(self.qs):
            self.count.setText("")
            self.q.setText(self.T("quiz_done", s=self.score, n=len(self.qs)))
            for r in self.opts:
                r.hide()
            self.result.setText("")
            self.more.hide()
            self.btn.setText(self.T("quiz_again"))
            best = self.ctx.settings.get("quiz_best", {})
            key = self.topic.currentData()
            best[key] = max(best.get(key, 0), self.score)
            self.ctx.settings["quiz_best"] = best
            return
        self.cur = self.qs[self.i]
        text, choices = self.cur.get(self.lang) or self.cur["en"]
        self.count.setText(self.T("quiz_q", i=self.i + 1, n=len(self.qs)))
        self.q.setText(text)
        self.group.setExclusive(False)
        for r, c in zip(self.opts, choices):
            r.show()
            r.setText(c)
            r.setChecked(False)
            r.setEnabled(True)
            r.setStyleSheet(r.styleSheet().split("}")[0] + "}")
        self.group.setExclusive(True)
        self.result.setText("")
        self.more.hide()
        self.answered = False
        self.btn.setText(self.T("quiz_check"))
        self.score_l.setText(self.T("quiz_score", s=self.score, n=len(self.qs)))

    def act(self):
        if self.i >= len(self.qs):
            self.start()
            return
        if not self.answered:
            pick = self.group.checkedId()
            if pick < 0:
                return
            th = self.th
            right = self.cur["answer"]
            _t, choices = self.cur.get(self.lang) or self.cur["en"]
            base = self.opts[0].styleSheet().split("}")[0] + "}"
            for i, r in enumerate(self.opts):
                r.setEnabled(False)
                if i == right:
                    r.setStyleSheet(base + f"QRadioButton {{ color: {th.p['good']}; font-weight: 600; }}")
                elif i == pick:
                    r.setStyleSheet(base + f"QRadioButton {{ color: {th.p['bad']}; }}")
            if pick == right:
                self.score += 1
                self.result.setText(f"<b style='color:{th.p['good']}'>{self.T('quiz_right')}</b>")
            else:
                self.result.setText(f"<b style='color:{th.p['bad']}'>"
                                    f"{self.T('quiz_wrong', a=choices[right])}</b>")
            c = concepts.get(self.cur["concept"], self.lang)
            self.more.setText(self.T("learn_more", t=c["title"]))
            self.more.show()
            self.answered = True
            self.btn.setText(self.T("quiz_next"))
            self.score_l.setText(self.T("quiz_score", s=self.score, n=len(self.qs)))
        else:
            self.i += 1
            self.show_q()
