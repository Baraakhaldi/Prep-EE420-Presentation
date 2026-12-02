"""Print clickable image-search links (Markdown) for photo slots.

    python search_links.py "TTRA water pipeline Taif" "fiber optic cable trench pipeline" --arabic "خط مياه الطائف"
    python search_links.py --slot "Slide 2 · the real line" "query 1" "query 2"

Each query gets: Google Images filtered to large photos, a Creative-Commons-only link ("free"), and Wikimedia
Commons. Keep it to 1–3 queries per photo slot (more overwhelms the student). Arabic queries search with hl=ar.
"""
import argparse, urllib.parse


def links(q, arabic=False):
    e = urllib.parse.quote_plus(q)
    hl = "&hl=ar" if arabic else ""
    big = f"https://www.google.com/search?tbm=isch&tbs=isz:l{hl}&q={e}"
    free = f"https://www.google.com/search?tbm=isch&tbs=il:cl,isz:l{hl}&q={e}"
    wiki = f"https://commons.wikimedia.org/w/index.php?search={e}&title=Special:MediaSearch&type=image"
    return f"- {q} · [large]({big}) · [free to reuse]({free}) · [Wikimedia]({wiki})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("queries", nargs="*")
    ap.add_argument("--arabic", nargs="*", default=[])
    ap.add_argument("--slot", help="heading for this photo slot")
    a = ap.parse_args()
    if a.slot:
        print(f"**{a.slot}**")
    for q in a.queries:
        print(links(q))
    for q in a.arabic:
        print(links(q, arabic=True) + " (Arabic)")


if __name__ == "__main__":
    main()
