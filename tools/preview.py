"""Render the profile README roughly like GitHub does, for a local preview.

Handles only what the README uses: HTML blocks, ### headings, paragraphs,
bullet lists, tables, **bold**, `code` and [links](url).
Usage: python3 tools/preview.py . /tmp/preview/index.html   (then serve that folder with assets/ next to it)
"""
import html
import re
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
lines = (repo / "README.md").read_text().splitlines()


def inline(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', s)


parts, i = [], 0
while i < len(lines):
    line = lines[i]
    if not line.strip():
        i += 1
    elif line.startswith("<"):
        block = []
        while i < len(lines) and lines[i].strip():
            block.append(lines[i]); i += 1
        parts.append("\n".join(block))
    elif line.startswith("### "):
        parts.append(f"<h3>{inline(html.escape(line[4:]))}</h3>"); i += 1
    elif line.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            rows.append([c.strip() for c in lines[i].strip("|").split("|")]); i += 1
        head, body = rows[0], rows[2:]
        t = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
        t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
        parts.append(t + "</tbody></table>")
    elif line.startswith("- "):
        items = []
        while i < len(lines) and (lines[i].startswith("- ") or lines[i].startswith("  ")):
            if lines[i].startswith("- "):
                items.append(lines[i][2:])
            else:
                items[-1] += " " + lines[i].strip()
            i += 1
        parts.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
    else:
        para = []
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("<", "|", "- ", "### ")):
            para.append(lines[i]); i += 1
        parts.append(f"<p>{inline(' '.join(para))}</p>")

css = """
:root { --bg:#fff; --fg:#1f2328; --muted:#59636e; --border:#d1d9e0; --link:#0969da; --stripe:#f6f8fa; --page:#fff; }
@media (prefers-color-scheme: dark) { :root { --bg:#0d1117; --fg:#f0f6fc; --muted:#9198a1; --border:#3d444d; --link:#4493f8; --stripe:#151b23; --page:#0d1117; } }
body { margin:0; background:var(--page); color:var(--fg); font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif; }
.wrap { max-width:896px; margin:24px auto; border:1px solid var(--border); border-radius:6px; padding:16px 32px 32px; background:var(--bg); }
.wrap > .label { font-size:12px; color:var(--muted); margin:0 0 16px; font-family:ui-monospace,monospace; }
h3 { font-size:1.25em; font-weight:600; margin:24px 0 16px; }
p, ul, table { margin:0 0 16px; }
a { color:var(--link); text-decoration:none; }
table { border-collapse:collapse; display:block; width:max-content; max-width:100%; overflow:auto; }
th, td { padding:6px 13px; border:1px solid var(--border); }
th { font-weight:600; }
tbody tr:nth-child(2n) { background:var(--stripe); }
img { max-width:100%; }
sub { color:var(--fg); }
"""
out.write_text(f"""<!doctype html><html><head><meta charset="utf-8"><title>hashbou / README.md preview</title>
<meta name="viewport" content="width=device-width, initial-scale=1"><style>{css}</style></head>
<body><div class="wrap"><p class="label">hashbou / README.md</p>
{chr(10).join(parts)}
</div></body></html>
""")
print("wrote", out)
