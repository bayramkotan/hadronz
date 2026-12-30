"""Learning in the terminal: lessons, the glossary and an interactive quiz."""
import random
import re
import sys
import textwrap

from . import out

LINK = re.compile(r"\[\[([^|\]]+)\|([^\]]+)\]\]")


def plain(s, color=False):
    return LINK.sub((lambda m: out.c(m.group(2), "cyan")) if color else (lambda m: m.group(2)), s)


def wrap(s, indent="  ", width=96):
    paras = [p for p in s.split("\n") if p.strip()]
    return "\n".join(textwrap.fill(p, width=width, initial_indent=indent, subsequent_indent=indent) for p in paras)


def cmd_lesson(a):
    from ..core import lessons
    from ..core.i18n import PAGES, tr
    lang = a.content_lang
    if not a.page:
        rows = [(i + 1, k, tr(a.ui_lang, "page_" + k), len(lessons.steps(k))) for i, k in enumerate(PAGES)]
        if a.json:
            out.emit([{"n": r[0], "key": r[1], "title": r[2], "steps": r[3]} for r in rows])
        else:
            out.table(["#", "key", "module", "steps"], rows, ["r", "l", "l", "r"])
            print(out.c("hdz lesson KEY [--step N] to read one · hdz gui --page KEY to open it", "grey"))
        return 0
    steps = lessons.steps(a.page)
    if not steps:
        out.err(f"no lessons for {a.page!r}; see: hdz lesson")
        return 2
    sel = range(len(steps))
    if a.step:
        if not 1 <= a.step <= len(steps):
            out.err(f"{a.page} has steps 1–{len(steps)}")
            return 2
        sel = [a.step - 1]
    data = []
    for i in sel:
        t, b = lessons.text(steps[i], lang)
        data.append({"step": i + 1, "title": t, "text": plain(b), "concepts": steps[i]["concepts"]})
    if a.json:
        out.emit(data)
        return 0
    out.title(tr(a.ui_lang, "page_" + a.page))
    for i, d in zip(sel, data):
        print()
        print(out.c(f"{d['step']}/{len(steps)}  {d['title']}", "bold"))
        t, b = lessons.text(steps[i], lang)
        print(wrap(plain(b, out.color_on())))
        if d["concepts"]:
            print(out.c("  concepts: " + ", ".join(d["concepts"]), "grey"))
    return 0


def cmd_concept(a):
    from ..core import concepts
    lang = a.content_lang
    if a.concept_cmd in (None, "list"):
        items = [concepts.get(k, lang) for k in concepts.keys()]
        if a.json:
            out.emit([{"key": c["key"], "title": c["title"]} for c in items])
            return 0
        out.table(["key", "title"], [(c["key"], c["title"]) for c in sorted(items, key=lambda c: c["title"].lower())])
        print(out.c(f"{len(items)} concepts · hdz concept show KEY", "grey"))
        return 0
    if a.concept_cmd == "search":
        t = a.text.lower()
        hits = []
        for k in concepts.keys():
            c = concepts.get(k, lang)
            score = (3 if t in c["title"].lower() else 0) + (2 if t in k else 0) + (1 if t in c["body"].lower() else 0)
            if score:
                hits.append((score, c))
        hits.sort(key=lambda x: -x[0])
        if a.json:
            out.emit([{"key": c["key"], "title": c["title"]} for _s, c in hits])
            return 0
        if not hits:
            out.warn(f"nothing found for {a.text!r}")
            return 1
        out.table(["key", "title"], [(c["key"], c["title"]) for _s, c in hits])
        return 0
    c = concepts.get(a.key, lang)
    if not c:
        out.err(f"unknown concept {a.key!r}; try: hdz concept search {a.key}")
        return 2
    if a.json:
        out.emit({**c, "body": plain(c["body"]), "simple": plain(c["simple"])})
        return 0
    out.title(c["title"])
    print(wrap(plain(c["simple"] if a.simple else c["body"], out.color_on())))
    if not a.simple and c["simple"]:
        print()
        print(out.c("  in plain words: ", "grey") + plain(c["simple"]))
    if c["see"]:
        print(out.c("  see also: " + ", ".join(c["see"]), "grey"))
    return 0


def cmd_quiz(a):
    from ..core import quiz
    from ..core.i18n import tr
    lang = a.content_lang
    ui = a.ui_lang
    qs = [q for q in quiz.Q if not a.topic or q["topic"] == a.topic]
    if a.list:
        if a.json:
            out.emit({t: sum(1 for q in quiz.Q if q["topic"] == t) for t in quiz.topics()})
        else:
            out.table(["topic", "questions"], [(t, sum(1 for q in quiz.Q if q["topic"] == t)) for t in quiz.topics()],
                      ["l", "r"])
        return 0
    if not qs:
        out.err(f"no questions for topic {a.topic!r}; see: hdz quiz --list")
        return 2
    rnd = random.Random(a.seed)
    rnd.shuffle(qs)
    qs = qs[: a.n] if a.n else qs
    score = 0
    out.title(f"hadronz quiz — {len(qs)} questions" + (f" ({a.topic})" if a.topic else ""))
    for i, q in enumerate(qs, 1):
        text, choices = q[lang] if lang in q else q["en"]
        print()
        print(out.c(f"{i}/{len(qs)}  ", "grey") + out.c(text, "bold"))
        for j, ch in enumerate(choices):
            print(f"   {out.c('abcd'[j], 'accent')}) {ch}")
        while True:
            try:
                ans = input("   > ").strip().lower()
            except EOFError:
                print()
                ans = "q"
            if ans in ("q", "quit", "exit"):
                print(out.c("\n" + tr(ui, "quiz_score", s=score, n=i - 1), "bold"))
                return 0
            if ans in ("a", "b", "c", "d", "1", "2", "3", "4"):
                k = "abcd".index(ans) if ans.isalpha() else int(ans) - 1
                if k < len(choices):
                    break
            print(out.c("   answer a, b, c or d (q to stop)", "grey"))
        if k == q["answer"]:
            score += 1
            out.ok(tr(ui, "quiz_right"))
        else:
            print(out.c("✗ ", "red") + tr(ui, "quiz_wrong", a=f"{'abcd'[q['answer']]}) {choices[q['answer']]}")
                  + out.c(f"   · hdz concept show {q['concept']}", "grey"))
        sys.stdout.flush()
    print()
    out.title(tr(ui, "quiz_done", s=score, n=len(qs)))
    return 0
