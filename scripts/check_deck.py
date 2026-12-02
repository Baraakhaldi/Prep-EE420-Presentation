"""Check a built deck, or diff the student's saved deck against your last build.

    python check_deck.py Deck.pptx
        slide count, hidden slides, titles, speaker-notes presence, hyperlinks (and whether relative targets exist),
        embedded fonts, pictures, and missing brand fonts in text runs.
    python check_deck.py Their.pptx --diff MyBuild.pptx
        per slide: shapes added/removed, text changed, moved/resized shapes (> 0.05"), notes changed.
        Use before rebuilding when the student may have edited the deck in PowerPoint (carry their edits into slides.py).
Needs `pip install python-pptx`.
"""
import argparse, pathlib, re, sys, zipfile
from pptx import Presentation
from pptx.util import Emu

BRAND = {"KFUPM", "KFUPM Black", "IBM Plex Sans Arabic", "IBM Plex Sans Arabic SemiBold", "IBM Plex Sans Arabic Medium",
         "Cambria Math"}   # Cambria Math: deck_kit uses it only for Greek/math symbols the brand fonts lack


def hidden(slide):
    return slide._element.get("show") == "0"


def title_of(slide):
    for sh in slide.shapes:                     # deck_kit names the title box "title"
        if sh.name == "title" and sh.has_text_frame and sh.text_frame.text.strip():
            return sh.text_frame.text.strip().splitlines()[0][:60]
    for sh in slide.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            return sh.text_frame.text.strip().splitlines()[0][:60]
    return "(no text)"


def embedded_fonts(path):
    with zipfile.ZipFile(path) as z:
        x = z.read("ppt/presentation.xml").decode("utf-8", "ignore")
    return sorted(set(re.findall(r'<p:embeddedFont><p:font typeface="([^"]+)"', x)))


def walk(shapes):
    for sh in shapes:
        yield sh
        if sh.shape_type == 6:          # group
            yield from walk(sh.shapes)


def check(path):
    prs = Presentation(path); base = pathlib.Path(path).resolve().parent; problems = []
    print(f"{path}\n  slides: {len(prs.slides)}  ({sum(hidden(s) for s in prs.slides)} hidden)")
    fonts_used = set()
    for i, s in enumerate(prs.slides, 1):
        notes = s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip()
        links, pics = [], 0
        for sh in walk(s.shapes):
            pics += sh.shape_type == 13
            try:
                a = sh.click_action.hyperlink.address
            except Exception:  # noqa: BLE001
                a = None
            if a:
                links.append(a)
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if r.font.name:
                            fonts_used.add(r.font.name)
                        if r.hyperlink.address:
                            links.append(r.hyperlink.address)
        flag = " [hidden]" if hidden(s) else ""
        print(f"  {i:2d}{flag} {title_of(s)} · notes: {'yes' if notes else 'NO'} · pictures: {pics}")
        if not notes and not hidden(s):
            problems.append(f"slide {i}: no speaker notes")
        for a in links:
            ok = a.startswith(("http", "mailto")) or (base / a).exists()
            later = not ok and "Demos" in a and not (base / a).parent.exists()   # demo not built yet (Phase 6)
            note = "" if ok else ("   (demo not built yet: expected before Phase 6)" if later else "   ✗ target not found from " + str(base))
            print(f"       link → {a}{note}")
            if not ok and not later:
                problems.append(f"slide {i}: link target missing: {a}")
    emb = embedded_fonts(path)
    print(f"  embedded fonts: {', '.join(emb) if emb else 'NONE (run export.ps1 to embed)'}")
    other = sorted(f for f in fonts_used if f not in BRAND)
    if other:
        print(f"  non-brand fonts in runs: {', '.join(other)}")
    if not emb:
        problems.append("fonts are not embedded")
    print("  problems: " + ("; ".join(problems) if problems else "none"))
    return not problems


def shape_map(slide):
    m = {}
    for sh in walk(slide.shapes):
        key = sh.name; k = 2
        while key in m:
            key = f"{sh.name}#{k}"; k += 1
        m[key] = (sh.text_frame.text if sh.has_text_frame else None, sh.left, sh.top, sh.width, sh.height)
    return m


def diff(theirs, mine):
    a, b = Presentation(theirs), Presentation(mine); n = max(len(a.slides), len(b.slides)); found = 0
    tol = Emu(int(0.05 * 914400))
    print(f"diff: {theirs} (theirs)  vs  {mine} (build)")
    if len(a.slides) != len(b.slides):
        print(f"  slide count differs: theirs {len(a.slides)}, build {len(b.slides)}"); found += 1
    for i in range(n):
        if i >= len(a.slides) or i >= len(b.slides):
            continue
        sa, sb = a.slides[i], b.slides[i]; out = []
        ma, mb = shape_map(sa), shape_map(sb)
        for k in ma.keys() - mb.keys():
            out.append(f"added by them: {k!r} {('“' + (ma[k][0] or '')[:60] + '”') if ma[k][0] else ''}")
        for k in mb.keys() - ma.keys():
            out.append(f"deleted by them: {k!r}")
        for k in ma.keys() & mb.keys():
            ta, tb = ma[k], mb[k]
            if ta[0] != tb[0]:
                out.append(f"text {k!r}: build “{(tb[0] or '')[:70]}” → theirs “{(ta[0] or '')[:70]}”")
            if any(None not in (x, y) and abs(x - y) > tol for x, y in zip(ta[1:], tb[1:])):
                out.append(f"moved/resized {k!r}")
        na = sa.has_notes_slide and sa.notes_slide.notes_text_frame.text
        nb = sb.has_notes_slide and sb.notes_slide.notes_text_frame.text
        if (na or "") != (nb or ""):
            out.append("speaker notes changed")
        if hidden(sa) != hidden(sb):
            out.append(f"hidden: build {hidden(sb)} → theirs {hidden(sa)}")
        if out:
            found += len(out); print(f"  slide {i + 1} ({title_of(sa)}):")
            for o in out:
                print("    - " + o)
    print("  no differences" if not found else f"  {found} difference(s): carry them into slides.py before rebuilding")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("pptx"); ap.add_argument("--diff", metavar="BUILD_PPTX")
    a = ap.parse_args()
    if a.diff:
        diff(a.pptx, a.diff)
    else:
        sys.exit(0 if check(a.pptx) else 1)
