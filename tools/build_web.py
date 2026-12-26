"""Build the web edition: one self-contained web/dist/index.html from the npm core and web/app.js.

Usage: python tools/build_web.py [output_dir]
"""
import base64
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def b64(path):
    return base64.b64encode(path.read_bytes()).decode("ascii")


def build(out_dir):
    data = ROOT / "src" / "hadronz" / "data"
    tpl = (ROOT / "web" / "index.template.html").read_text(encoding="utf-8")
    core = (ROOT / "js" / "hadronz.js").read_text(encoding="utf-8")
    app = (ROOT / "web" / "app.js").read_text(encoding="utf-8")
    version = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"]
    compact = lambda p: json.dumps(json.loads(p.read_text(encoding="utf-8")), ensure_ascii=False,
                                   separators=(",", ":"))
    parts = {
        "{{ICON}}": b64(data / "icon.png"),
        "{{FONT_HEAD}}": b64(data / "fonts" / "SpaceGrotesk.ttf"),
        "{{FONT_MONO}}": b64(data / "fonts" / "JetBrainsMono.ttf"),
        "{{PARTICLES}}": compact(data / "particles.json"),
        "{{HIGGS}}": compact(data / "higgs_channels.json"),
        "{{VERSION}}": json.dumps(version),
        "{{CORE}}": core.replace("</script", "<\\/script"),
        "{{APP}}": app.replace("</script", "<\\/script"),
    }
    html = tpl
    for k, v in parts.items():
        html = html.replace(k, v)
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    return out / "index.html"


if __name__ == "__main__":
    p = build(sys.argv[1] if len(sys.argv) > 1 else ROOT / "web" / "dist")
    print(f"{p} ({p.stat().st_size // 1024} KB)")
