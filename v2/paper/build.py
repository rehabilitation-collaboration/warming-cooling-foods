"""Write manuscript.md from template.md and ../results/results.json, then manuscript.pdf.

In the template, {{key.path|format}} is a value of results.json (formats in FORMATS); a missing key stops the build.
In the manuscript, a line "[[Table N: path]]" or "[[Figure N: path]]" is replaced in the PDF by that file
(a Markdown table or an image), so tables and figures are never typed into the manuscript.

Usage (from the repository root): python -I v2/paper/build.py
"""
import json
import re
import sys
from pathlib import Path

import markdown
from weasyprint import HTML

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent / "results" / "results.json"
HOLE = re.compile(r"\{\{([A-Za-z0-9_.]+)\|([a-z0-9]+)\}\}")
INSERT = re.compile(r"^\[\[(Table|Figure) (\d+): (.+?)\]\]$", re.M)

FORMATS = {
    "n": lambda v: f"{int(v):,}",
    "r2": lambda v: f"{v:.2f}",
    "r3": lambda v: f"{v:.3f}",
    "f0": lambda v: f"{v:.0f}",
    "f1": lambda v: f"{v:.1f}",
    "pct0": lambda v: f"{100 * v:.0f}",
    "pct1": lambda v: f"{100 * v:.1f}",
    "peq": lambda v: "< 0.001" if v < 0.001 else f"= {v:.3f}",
    "none": lambda v: "none" if v == 0 else f"{int(v):,}",
    "s": str,
}

CSS = """
@page { size: A4; margin: 2.5cm; }  /* no page numbers: they would split sentences in the PDF text */
body { font-family: "Times New Roman", Times, serif; font-size: 11pt; line-height: 1.55; color: #000; }
h1 { font-size: 16pt; text-align: center; margin-bottom: 0.5em; }
h2 { font-size: 14pt; margin-top: 1.5em; }
h3 { font-size: 12pt; margin-top: 1.2em; }
h2, h3 { page-break-after: avoid; }
p { text-align: justify; margin-bottom: 0.8em; }
ol li { overflow-wrap: anywhere; margin-bottom: 0.3em; }
table { border-collapse: collapse; width: 100%; margin: 0.5em 0 1.2em; font-size: 9pt; line-height: 1.3; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #000; padding: 3px 5px; text-align: left; }
th { background-color: #f0f0f0; font-weight: bold; }
img { display: block; max-width: 100%; margin: 0.5em auto 1.2em; }
.keep { page-break-inside: avoid; }
"""


def lookup(data: dict, path: str):
    v = data
    for part in path.split("."):
        if isinstance(v, list) and part.isdigit() and int(part) < len(v):
            v = v[int(part)]
            continue
        if not isinstance(v, dict) or part not in v:
            raise KeyError(f"results.json has no {path}")
        v = v[part]
    return v


def fill(template: str, data: dict) -> str:
    def put(m):
        fmt = m.group(2)
        if fmt not in FORMATS:
            raise KeyError(f"unknown format {fmt} in {m.group(0)}")
        return FORMATS[fmt](lookup(data, m.group(1)))
    return HOLE.sub(put, template)


def insert_files(html: str, base: Path) -> str:
    def put(m):
        kind, path = m.group(1), base / m.group(3)
        if not path.exists():
            raise FileNotFoundError(f"{kind} {m.group(2)}: {path}")
        if kind == "Table":
            return markdown.markdown(path.read_text(encoding="utf-8"), extensions=["tables"])
        return f'<img src="{path.as_uri()}">'
    html = re.sub(r"<p>\[\[(Table|Figure) (\d+): (.+?)\]\]</p>", put, html)
    # a caption stays on the page of its table or figure
    return re.sub(r"(<p><strong>(?:Table|Figure) \d+\.</strong>.*?</p>\s*(?:<table>.*?</table>|<img [^>]*>))",
                  r'<div class="keep">\1</div>', html, flags=re.S)


def main() -> None:
    data = json.loads(RESULTS.read_text())
    text = fill((HERE / "template.md").read_text(encoding="utf-8"), data)
    left = re.findall(r"\{\{.*?\}\}", text)
    if left:
        raise ValueError(f"unfilled marks: {left[:3]}")
    (HERE / "manuscript.md").write_text(text, encoding="utf-8")
    body = markdown.markdown(text, extensions=["smarty"])
    body = insert_files(body, HERE)
    html = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'
    HTML(string=html, base_url=str(HERE)).write_pdf(HERE / "manuscript.pdf")
    print(f"wrote manuscript.md and manuscript.pdf in {HERE}")


if __name__ == "__main__":
    sys.exit(main())
