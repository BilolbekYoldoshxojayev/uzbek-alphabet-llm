"""Turn a results summary written in Markdown into a PDF (through HTML and headless Edge or Chrome).

    python -X utf8 followup/scripts/make_report.py followup/results/2026-11-16/REPORT.md
Handles only what the summaries use: headings, paragraphs, bullet lists, tables, **bold**, `code`, [links](url).
"""
import html
import re
import subprocess
import sys
from pathlib import Path

BROWSERS = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Google\Chrome\Application\chrome.exe"]
CSS = """body{font:10.5pt/1.45 'Segoe UI',Arial,sans-serif;margin:0;color:#111}
h1{font-size:19pt;margin:0 0 4pt}h2{font-size:13.5pt;margin:18pt 0 5pt;border-bottom:1px solid #999;padding-bottom:2pt}
h3{font-size:11.5pt;margin:12pt 0 4pt}p{margin:5pt 0}ul{margin:4pt 0 4pt 16pt;padding:0}
table{border-collapse:collapse;margin:6pt 0;font-size:8.6pt;page-break-inside:avoid}
th,td{border:1px solid #888;padding:2.5pt 5pt;text-align:left;vertical-align:top}th{background:#eee}
code{font:9pt Consolas,monospace;background:#f2f2f2;padding:0 2pt}h2,h3{page-break-after:avoid}
@page{size:A4;margin:16mm 14mm}"""


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)


def to_html(md):
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
        elif ln.startswith("#"):
            n = len(ln) - len(ln.lstrip("#"))
            out.append(f"<h{n}>{inline(ln[n:].strip())}</h{n}>")
            i += 1
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            body = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[2:])
            out.append("<table><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr>" + body + "</table>")
        elif ln.startswith("- "):
            items = []
            while i < len(lines) and (lines[i].startswith("- ") or lines[i].startswith("  ")):
                if lines[i].startswith("- "):
                    items.append(lines[i][2:])
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|", "- ")):
                para.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(out)}</body></html>"


src = Path(sys.argv[1]).resolve()
page = src.with_suffix(".html")
page.write_text(to_html(src.read_text(encoding="utf-8")), encoding="utf-8")
browser = next(b for b in BROWSERS if Path(b).exists())
subprocess.run([browser, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={src.with_suffix('.pdf')}",
                page.as_uri()], check=True, capture_output=True)
page.unlink()
print(src.with_suffix(".pdf"))
