"""Turn a plan written in Markdown into a KFUPM-branded executive PDF (A4) with headless Chrome or Edge.

    python exec_plan_builder.py "<project>/<Topic> - Full Plan.md" --out "<project>/<Topic> - Executive Plan.pdf"
        [--title "..."] [--subtitle "EE 420 · Term 261 · <Name>"] [--html-only]

The Markdown supports what the plan template uses: #/##/### headings, paragraphs, **bold**, *italic*, `code`,
[links](url), - and 1. lists, > notes, | tables |, ``` code blocks ```, and --- rules.
A > note that starts with REAL, VENDOR CLAIM, OUR CALCULATION, CASE DESIGN, SIMULATION or AI ILLUSTRATION gets the
matching honesty colour. Fonts come from the skill's assets/fonts (embedded, so the PDF looks right anywhere).
"""
import argparse, base64, html, pathlib, re, shutil, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
FONTS = HERE.parents[1] / "assets" / "fonts"
LOGO = HERE.parents[1] / "assets" / "brand" / "logo_negative.png"
TAGS = {"REAL": "#009767", "VENDOR CLAIM": "#AA8C6D", "OUR CALCULATION": "#F0BA4F", "CASE DESIGN": "#71B8D4",
        "SIMULATION": "#115F66", "AI ILLUSTRATION": "#ADACAD"}


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![*\w])\*([^*]+)\*(?!\w)", r"<i>\1</i>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    return t


def md_to_html(md):
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```kpi"):                       # KPI cards: value | label | optional honesty tag
            j = i + 1; cards = []
            while j < len(lines) and not lines[j].startswith("```"):
                parts = [x.strip() for x in lines[j].split("|")] + ["", ""]
                if parts[0]:
                    col = TAGS.get(next((k for k in TAGS if parts[2].upper().startswith(k)), ""), "#115F66")
                    tag = f'<span class="kt" style="background:{col}">{html.escape(parts[2])}</span>' if parts[2] else ""
                    cards.append(f'<div class="kpi"><div class="kv">{inline(parts[0])}</div><div class="kl">{inline(parts[1])}</div>{tag}</div>')
                j += 1
            out.append('<div class="kpis">' + "".join(cards) + "</div>"); i = j + 1; continue
        if ln.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre>" + html.escape("\n".join(lines[i + 1:j])) + "</pre>"); i = j + 1; continue
        m = re.match(r"(#{1,4})\s+(.*)", ln)
        if m:
            n = len(m.group(1)); out.append(f"<h{n}>{inline(m.group(2))}</h{n}>"); i += 1; continue
        if re.match(r"^\s*(---|\*\*\*)\s*$", ln):
            out.append("<hr>"); i += 1; continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            body = [r for r in rows if not all(re.match(r"^:?-{2,}:?$", c) for c in r)]
            h = "".join(f"<th>{inline(c)}</th>" for c in body[0])
            b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body[1:])
            out.append(f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>"); continue
        if ln.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i][1:].strip()); i += 1
            txt = " ".join(buf); col = next((c for k, c in TAGS.items() if txt.upper().lstrip("*").startswith(k)), "#115F66")
            out.append(f'<div class="note" style="border-color:{col}">{inline(txt)}</div>'); continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", ln):
            tag = "ol" if re.match(r"^\s*\d+\.", ln) else "ul"; items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i])); i += 1
                while i < len(lines) and lines[i].startswith("   ") and lines[i].strip():
                    items[-1] += " " + lines[i].strip(); i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>"); continue
        if not ln.strip():
            i += 1; continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||>|```|\s*([-*]|\d+\.)\s)", lines[i]):
            buf.append(lines[i].strip()); i += 1
        txt = inline(buf[0])
        for x in buf[1:]:                                  # a line starting with **Label:** keeps its own line
            txt += ("<br>" if x.startswith("**") else " ") + inline(x)
        out.append("<p>" + txt + "</p>")
    return "\n".join(out)


def font_css():
    faces = [("KFUPM", 700, "KFUPM-Bold.otf"), ("KFUPM", 900, "KFUPM-Black.otf"),
             ("Plex", 400, "IBMPlexSansArabic-Regular.ttf"), ("Plex", 600, "IBMPlexSansArabic-SemiBold.ttf"),
             ("Plex", 700, "IBMPlexSansArabic-Bold.ttf")]
    css = []
    for fam, w, f in faces:
        p = FONTS / f
        if p.exists():
            fmt = "opentype" if p.suffix == ".otf" else "truetype"
            css.append(f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/{p.suffix[1:]};base64,"
                       f"{base64.b64encode(p.read_bytes()).decode()}) format('{fmt}');}}")
    return "\n".join(css)


def page(body, title, subtitle):
    logo = f'<img src="data:image/png;base64,{base64.b64encode(LOGO.read_bytes()).decode()}">' if LOGO.exists() else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{html.escape(title)}</title><style>
{font_css()}
@page {{ size: A4; margin: 16mm 16mm 18mm; }}
body {{ font-family: Plex, 'Segoe UI', sans-serif; font-size: 10.5pt; line-height: 1.5; color: #1E2A2B; margin: 0; }}
.cover {{ background: #115F66; color: #fff; padding: 22px 26px 20px; margin-bottom: 18px;
          clip-path: polygon(0 0, 100% 0, 98.5% 100%, 0 100%); }}
.cover img {{ height: 30px; }} .cover .k {{ color: #ECE0C7; letter-spacing: .12em; font-size: 8.5pt; margin-top: 14px; }}
.cover h1 {{ font-family: KFUPM; font-weight: 900; font-size: 25pt; line-height: 1.1; margin: 6px 0 4px; color: #fff; border: 0; }}
.cover .s {{ color: #ECE0C7; font-size: 11pt; }}
h1 {{ font-family: KFUPM; font-weight: 900; color: #115F66; font-size: 18pt; margin: 18px 0 6px; }}
h2 {{ font-family: KFUPM; font-weight: 700; color: #115F66; font-size: 14pt; margin: 18px 0 6px; padding-bottom: 3px;
      border-bottom: 2px solid #009767; break-after: avoid; }}
h3 {{ font-family: KFUPM; font-weight: 700; color: #009767; font-size: 11.5pt; margin: 12px 0 4px; break-after: avoid; }}
table {{ border-collapse: collapse; width: 100%; margin: 8px 0 12px; font-size: 9.5pt; break-inside: avoid; }}
th {{ background: #115F66; color: #fff; text-align: left; padding: 5px 7px; font-weight: 600; }}
td {{ padding: 4px 7px; border-bottom: 1px solid #E3DCCB; vertical-align: top; }}
tr:nth-child(even) td {{ background: #F6F1E6; }}
code, pre {{ font-family: Consolas, monospace; font-size: 9pt; background: #F6F1E6; }}
pre {{ padding: 8px 10px; white-space: pre-wrap; border-left: 3px solid #AA8C6D; }}
.note {{ border-left: 5px solid #115F66; background: #F6F1E6; padding: 7px 11px; margin: 9px 0; }}
.kpis {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin: 10px 0 12px; break-inside: avoid; }}
.kpi {{ background: #F6F1E6; border-top: 4px solid #009767; padding: 8px 10px; }}
.kv {{ font-family: KFUPM; font-weight: 900; font-size: 19pt; color: #115F66; line-height: 1.1; }}
.kl {{ font-size: 9pt; color: #1E2A2B; margin: 2px 0 4px; }}
.kt {{ display: inline-block; color: #fff; font-size: 7pt; font-weight: 600; padding: 1px 5px; letter-spacing: .04em; }}
a {{ color: #115F66; }} hr {{ border: 0; border-top: 1px solid #E3DCCB; margin: 14px 0; }}
ul, ol {{ padding-left: 20px; margin: 4px 0 10px; }} li {{ margin: 2px 0; }}
</style></head><body>
<div class="cover">{logo}<div class="k">EE 420 · OPTICAL FIBER COMMUNICATIONS · EXECUTIVE PLAN</div>
<h1>{html.escape(title)}</h1><div class="s">{html.escape(subtitle)}</div></div>
{body}</body></html>"""


def find_browser():
    for c in [shutil.which("chrome"), shutil.which("msedge"),
              r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", shutil.which("google-chrome")]:
        if c and pathlib.Path(c).exists():
            return c
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan"); ap.add_argument("--out"); ap.add_argument("--title"); ap.add_argument("--subtitle", default="")
    ap.add_argument("--html-only", action="store_true")
    a = ap.parse_args()
    src = pathlib.Path(a.plan)
    md = re.sub(r"<!--.*?-->\s*", "", src.read_text(encoding="utf-8"), flags=re.S)   # drop template comments
    m = re.match(r"#\s+(.*)\n", md)
    title = a.title or (m.group(1) if m else src.stem)
    title = re.sub(r"\s*[—–-]\s*(Full|Executive) Plan.*$", "", title)   # the cover already says EXECUTIVE PLAN
    if m:
        md = md[m.end():]                                  # the first heading becomes the cover title
    out = pathlib.Path(a.out) if a.out else src.with_name(src.stem.replace("Full Plan", "Executive Plan") + ".pdf")
    tmpdir = pathlib.Path(tempfile.mkdtemp())
    htm = tmpdir / "plan.html"; htm.write_text(page(md_to_html(md), title, a.subtitle), encoding="utf-8")
    if a.html_only:
        dst = out.with_suffix(".html"); shutil.copy(htm, dst); print("wrote", dst); return
    br = find_browser()
    if not br:
        dst = out.with_suffix(".html"); shutil.copy(htm, dst)
        print(f"No Chrome/Edge found. Wrote {dst}: open it in a browser and Print > Save as PDF."); return
    tmp_pdf = tmpdir / "plan.pdf"                          # write to temp first (a PDF open in a viewer blocks overwrite)
    subprocess.run([br, "--headless=new", "--disable-gpu", f"--user-data-dir={tmpdir / 'prof'}", "--no-pdf-header-footer",
                    f"--print-to-pdf={tmp_pdf}", htm.as_uri()], capture_output=True, timeout=120)
    if not tmp_pdf.exists():
        sys.exit("PDF export failed; try --html-only and print from the browser.")
    try:
        shutil.copy(tmp_pdf, out); print("wrote", out)
    except PermissionError:
        alt = out.with_name(out.stem + " (new).pdf"); shutil.copy(tmp_pdf, alt)
        print(f"{out.name} is open in a viewer; wrote {alt} instead.")


if __name__ == "__main__":
    main()
