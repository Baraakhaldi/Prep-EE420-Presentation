"""Create a student's project folder with the standard layout and every template copied into place (Phase 0).

    python new_project.py "<parent folder>\\<Project folder name>" --topic "Railway monitoring" --name "Student Name"
        [--deck-name Railway_Monitoring] [--minutes 7] [--force]

Layout it creates (existing files are never overwritten unless --force):
    PROJECT.md                     running project file (answers, decisions, sources, checkpoints)
    <Topic> - Full Plan.md         from templates/plan/Full_Plan_template.md
    Deck/_build/slides.py          from templates/deck/slides_skeleton.py (DECK_NAME and footer filled in)
    Deck/_build/deck_kit.py, export.ps1, make_icons.py
    Deck/assets/                   logos, matrix patterns, icons/ (from assets/brand)
    Demos/demo.html                from templates/demo/demo_shell.html
    Demos/lib/three.min.js, Demos/assets/fonts.css (fonts embedded), Demos/assets/logo_negative.png
    Photos/                        the student's photos go here
    Videos/_shared/                created only when videos are chosen (Phase 7), not here
"""
import argparse, pathlib, re, shutil, subprocess, sys, datetime

SKILL = pathlib.Path(__file__).resolve().parents[1]
T = SKILL / "templates"


def copy(src, dst, force):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() and not force:
        print(f"  kept   {dst} (exists)"); return False
    if src.is_dir():
        shutil.copytree(src, dst, dirs_exist_ok=True)
    else:
        shutil.copy2(src, dst)
    print(f"  copied {dst}"); return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project"); ap.add_argument("--topic", required=True); ap.add_argument("--name", default="<Your name>")
    ap.add_argument("--deck-name"); ap.add_argument("--minutes", type=int, default=7); ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    P = pathlib.Path(a.project); P.mkdir(parents=True, exist_ok=True)
    deck = a.deck_name or re.sub(r"[^A-Za-z0-9]+", "_", a.topic).strip("_")
    print(f"Project: {P}")

    # project file + plan
    pm = P / "PROJECT.md"
    if not pm.exists() or a.force:
        t = (T / "plan" / "PROJECT_template.md").read_text(encoding="utf-8")
        t = t.replace("<Topic>", a.topic).replace("<Name>", a.name).replace("<minutes>", str(a.minutes)) \
             .replace("<date>", datetime.date.today().isoformat())
        pm.write_text(t, encoding="utf-8"); print(f"  wrote  {pm}")
    copy(T / "plan" / "Full_Plan_template.md", P / f"{a.topic} - Full Plan.md", a.force)

    # deck
    b = P / "Deck" / "_build"
    if copy(T / "deck" / "slides_skeleton.py", b / "slides.py", a.force):
        s = (b / "slides.py").read_text(encoding="utf-8")
        s = s.replace('DECK_NAME = "<Topic>_Deck"', f'DECK_NAME = "{deck}"') \
             .replace('FOOTER = "EE 420 · <Topic> · <Your name>"', f'FOOTER = "EE 420 · {a.topic} · {a.name}"')
        (b / "slides.py").write_text(s, encoding="utf-8")
    for f in ("deck_kit.py", "export.ps1", "make_icons.py"):
        copy(T / "deck" / f, b / f, a.force)
    for f in (SKILL / "assets" / "brand").iterdir():
        copy(f, P / "Deck" / "assets" / f.name, a.force)

    # demo
    copy(T / "demo" / "demo_shell.html", P / "Demos" / "demo.html", a.force)
    copy(SKILL / "assets" / "three.min.js", P / "Demos" / "lib" / "three.min.js", a.force)
    copy(SKILL / "assets" / "brand" / "logo_negative.png", P / "Demos" / "assets" / "logo_negative.png", a.force)
    if not (P / "Demos" / "assets" / "fonts.css").exists() or a.force:
        subprocess.run([sys.executable, str(T / "demo" / "make_fonts_css.py"), str(P / "Demos")], check=True)

    (P / "Photos").mkdir(exist_ok=True)
    print(f"\nDone. Deck: python \"{b / 'slides.py'}\" then export.ps1 -Deck \"{P / 'Deck' / (deck + '.pptx')}\"")
    print("Keep any .env (API keys) out of this folder if it is synced (Google Drive/OneDrive).")


if __name__ == "__main__":
    main()
