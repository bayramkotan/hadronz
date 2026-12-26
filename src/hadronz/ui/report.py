"""PDF lesson report: the module's current view, every lesson step and the concepts it uses."""
import re
import time

from PySide6.QtCore import QMarginsF, QUrl
from PySide6.QtGui import QPageLayout, QPageSize, QPdfWriter, QTextDocument

from .. import __version__
from ..core import concepts, lessons
from ..core.i18n import content_lang, tr


def _plain(s):
    return re.sub(r"\[\[([^|\]]+)\|([^\]]+)\]\]", r"\2", s)


def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def html_for(page, lang):
    cl = content_lang(lang)
    parts = [f"<h1>{_esc(tr(lang, 'page_' + page.key))}</h1>",
             f"<p class='sub'>{_esc(tr(lang, 'sub_' + page.key))}</p>"]
    used = []
    for i, st in enumerate(page.steps()):
        title, body = lessons.text(st, cl)
        mark = " ◀" if i == page.step else ""
        parts.append(f"<h2>{i + 1}. {_esc(title)}{mark}</h2>")
        for para in _plain(body).split("\n"):
            if para.strip():
                parts.append(f"<p>{_esc(para)}</p>")
        for k in st.get("concepts", []):
            if k not in used:
                used.append(k)
    if used:
        parts.append(f"<h2>{_esc(tr(lang, 'page_glossary'))}</h2>")
        for k in used:
            c = concepts.get(k, cl)
            if c:
                parts.append(f"<p><b>{_esc(c['title'])}</b> — {_esc(_plain(c['simple'] or c['body']))}</p>")
    return "\n".join(parts)


CSS = """
body { font-family: 'Inter'; font-size: 10pt; color: #1b1f2a; }
h1 { font-family: 'Space Grotesk'; font-size: 20pt; color: #0b3d6b; margin: 0; }
h2 { font-family: 'Space Grotesk'; font-size: 13pt; color: #0b3d6b; margin-top: 14px; }
p { margin: 3px 0 5px 0; line-height: 130%; }
p.sub { color: #5a6275; font-size: 11pt; }
"""


def write(win, path):
    page = win.current
    lang = win.ctx.lang
    pdf = QPdfWriter(path)
    pdf.setPageLayout(QPageLayout(QPageSize(QPageSize.A4), QPageLayout.Portrait, QMarginsF(16, 16, 16, 16),
                                  QPageLayout.Millimeter))
    pdf.setResolution(150)
    pdf.setTitle(tr(lang, "report_title"))
    pdf.setCreator(f"hadronz {__version__}")
    doc = QTextDocument()
    doc.setDefaultStyleSheet(CSS)
    head = (f"<p class='sub'><b>hadronz {__version__}</b> · {_esc(tr(lang, 'report_title'))} · "
            f"{_esc(tr(lang, 'report_generated'))} {time.strftime('%Y-%m-%d %H:%M')}</p>")
    body = ""
    if page is not None:
        img = page.export_widget().grab().toImage()
        if not img.isNull():
            doc.addResource(QTextDocument.ImageResource, QUrl("hadronz://view"), img)
            w = 640
            h = int(w * img.height() / max(1, img.width()))
            if h > 520:
                w, h = int(w * 520 / h), 520
            body += f"<p align='center'><img src='hadronz://view' width='{w}' height='{h}'></p>"
        body += html_for(page, lang)
    direction = " dir='rtl'" if lang in ("ar", "fa") else ""
    doc.setHtml(f"<html><body{direction}>{head}{body}</body></html>")
    doc.print_(pdf)
    return path
