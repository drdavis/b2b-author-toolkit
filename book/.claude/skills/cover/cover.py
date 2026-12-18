"""Plan a book cover before a designer starts. Python standard library only.

Run from the book folder:
  python3 -I .claude/skills/cover/cover.py sheet
  python3 -I .claude/skills/cover/cover.py specs PAGES [--paper cream|white] [--trim 6x9]

sheet  reads the properties of `Cover/Cover Brief.md` and writes `Cover/Shelf Test <date>.html`:
       a plain wireframe of the front (title, subtitle and author line in three bands, the
       author's colors, an empty box where the one image goes) and every image in
       `Cover/Concepts/`, each shown large, at store-page size, at search-result size and at
       postage-stamp size, then in a row with the covers saved in `Cover/Shelf/`, in color and
       in gray. It prints the word and character count of each line of cover text.
specs  prints the spine estimate, the full cover size and the printer and store numbers as
       Markdown, each with its source and the date it was checked.
"""
import argparse
import datetime
import html
import re
import sys
from pathlib import Path
from urllib.parse import quote

BRIEF = Path("Cover") / "Cover Brief.md"
IMAGES = (".png", ".jpg", ".jpeg", ".webp", ".gif")
SIZES = (("Large", 480), ("Store page", 240), ("Search results", 120), ("Postage stamp", 80))
SHELF_HEIGHT = 120
DEFAULTS = {"background": "#ffffff", "ink": "#000000", "accent": "#000000", "trim": "6x9"}


def props(text):
    """The `key: value` properties between a note's opening `---` lines, quotes removed."""
    m = re.match(r"\A---[ \t]*\n(.*?)\n---", text, re.S)
    out = {}
    for line in (m[1].splitlines() if m else []):
        kv = re.match(r"([A-Za-z_]+):[ \t]*(.*)$", line)
        if kv and kv[2].strip():
            v = kv[2].strip()
            out[kv[1]] = v[1:-1] if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'" else v
    return out


def trim_of(s):
    m = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*x\s*(\d+(?:\.\d+)?)\s*", s or "")
    if not m:
        raise SystemExit(f"The trim should look like 6x9 (inches, width by height), not {s!r}.")
    return float(m[1]), float(m[2])


def counts(p):
    """(label, text, words, characters) for each line of front-cover text."""
    return [(label, p[k], len(p[k].split()), len(p[k]))
            for label, k in (("Title", "title"), ("Subtitle", "subtitle"), ("Author line", "cover_author")) if p.get(k)]


def images(folder):
    return sorted(f for f in folder.glob("*") if f.suffix.lower() in IMAGES) if folder.is_dir() else []


def wireframe(p, height):
    e = lambda k: html.escape(p.get(k, ""))
    sub = e("subtitle")
    if p.get("emphasis") and html.escape(p["emphasis"]) in sub:
        sub = sub.replace(html.escape(p["emphasis"]), f'<span class="em">{html.escape(p["emphasis"])}</span>', 1)
    return (f'<div class="cover wf" style="height:{height}px"><div class="in"><div class="title">{e("title")}</div>'
            f'<div class="sub">{sub}</div><div class="img"><span>{e("image") or "image"}</span></div>'
            f'<div class="author">{e("cover_author")}</div></div></div>')


def picture(src, height, name):
    return f'<img class="cover" style="height:{height}px" src="{quote(src)}" alt="{html.escape(name)}">'


def sheet(book):
    brief = book / BRIEF
    if not brief.is_file():
        raise SystemExit(f"There is no {BRIEF} yet. Write the brief first; the sheet reads its properties.")
    p = {**DEFAULTS, **props(brief.read_text(encoding="utf-8"))}
    if not p.get("title"):
        raise SystemExit(f"{BRIEF} has no title property. Add the final title first.")
    w, h = trim_of(p["trim"])
    concepts = images(book / "Cover" / "Concepts")
    shelf = images(book / "Cover" / "Shelf")
    ours = [("Wireframe", lambda ht: wireframe(p, ht))] + [
        (f.stem, lambda ht, f=f: picture(f"Concepts/{f.name}", ht, f.stem)) for f in concepts]

    rows = []
    for name, draw in ours:
        cells = "".join(f'<figure>{draw(ht)}<figcaption>{label}, {ht} px tall</figcaption></figure>' for label, ht in SIZES)
        rows.append(f"<h2>{html.escape(name)}</h2><div class=row>{cells}</div>")
    mid = len(shelf) // 2   # ponytail: ours sit mid-shelf, where a shopper's eye would meet them among the rest
    line = ([picture(f"Shelf/{f.name}", SHELF_HEIGHT, f.stem) for f in shelf[:mid]]
            + [draw(SHELF_HEIGHT) for _, draw in ours]
            + [picture(f"Shelf/{f.name}", SHELF_HEIGHT, f.stem) for f in shelf[mid:]])
    shelf_note = "" if shelf else "<p>No shelf covers yet. Save screenshots of the covers on your shelf into <code>Cover/Shelf/</code> and run the sheet again.</p>"
    text = "".join(f"<li><b>{label}:</b> {n} words, {c} characters</li>" for label, _, n, c in counts(p))

    page = TEMPLATE.format(
        title=html.escape(p["title"]), bg=p["background"], ink=p["ink"], accent=p["accent"], ratio=f"{w}/{h}",
        text=text, rows="".join(rows), line="".join(line), shelf_note=shelf_note, shelf_px=SHELF_HEIGHT)
    out = book / "Cover" / f"Shelf Test {datetime.date.today().isoformat()}.html"
    out.write_text(page, encoding="utf-8")   # ponytail: a same-day rerun replaces the sheet; it is rebuilt from the brief and images
    for label, _, n, c in counts(p):
        print(f"{label}: {n} words, {c} characters.")
    print(f"Wrote {out.relative_to(book)} with the wireframe, {len(concepts)} concept(s) and {len(shelf)} shelf cover(s). Open it in a browser.")
    return out


# Every number below was read on the platform's own page on CHECKED. When one moves, change it
# here and the date with it. ponytail: hand-kept table; no platform publishes these as data.
CHECKED = "2026-12-18"
KDP_SPINE = "https://kdp.amazon.com/en_US/help/topic/G201953020"
KDP_BARCODE = "https://kdp.amazon.com/en_US/help/topic/G5HDYGP4BXLX4RUW"
KDP_EBOOK = "https://kdp.amazon.com/en_US/help/topic/G6GTK3T3NUHKLEFX"
INGRAM = "https://www.ingramspark.com/hubfs/downloads/file-creation-guide.pdf (guide dated 2026-08-24)"
INGRAM_TEMPLATE = "https://myaccount.ingramspark.com/Portal/Tools/CoverTemplateGenerator"
ACX = "https://www.acx.com/help/article/cover-art-requirements"
INAUDIO = "https://voicessupport.inaudio.com/en/articles/3219584"
PER_PAGE = {"white": 0.002252, "cream": 0.0025}   # KDP, black ink; inches per page
BLEED = 0.125


def specs(pages, paper="cream", trim="6x9"):
    """The spine estimate and the cover numbers, as Markdown lines."""
    if pages < 1:
        raise SystemExit("The page count has to be a positive number.")
    if paper not in PER_PAGE:
        raise SystemExit("Paper has to be cream or white.")
    w, h = trim_of(trim)
    even = pages + pages % 2
    spine = even * PER_PAGE[paper]
    wide, tall = 2 * w + spine + 2 * BLEED, h + 2 * BLEED
    note = (f"{pages} pages is odd. Printed books run in pairs of pages and IngramSpark's templates "
            f"use an even count, so these numbers use {even}." if pages % 2 else "")
    rows = [
        ("**Print, both printers**", "", ""),
        ("Spine (estimate)", f"{spine:.3f} in ({even} pages x {PER_PAGE[paper]} in, black ink on {paper} paper)", KDP_SPINE),
        ("Full cover, flat", f"{wide:.3f} x {tall:.3f} in (back + spine + front, with {BLEED} in bleed on the outside edges)", KDP_SPINE),
        ("Trim", f"{w:g} x {h:g} in", "the book's Interior Style"),
        ("**Amazon KDP paperback**", "", ""),
        ("Spine text", "Only with 80 pages or more (the page says 79 in one place and 80 in another); at least 0.0625 in from each spine edge" + ("" if even >= 80 else ". **This book is too thin for spine text.**"), KDP_SPINE),
        ("Front and back text", "At least 0.125 in inside the trim; 7 pt or larger", KDP_SPINE),
        ("Barcode", "Amazon adds one if you leave it off. Suggested area 2 x 1.2 in, at least 0.25 in from the spine and the trim, black on white", KDP_BARCODE),
        ("File", "One PDF holding back, spine and front; CMYK; images 300 DPI or more", KDP_SPINE),
        ("**IngramSpark paperback**", "", ""),
        ("Spine", "No published formula: the final width comes from the Cover Template Generator once the page count is final", INGRAM_TEMPLATE),
        ("Spine text", "Only with 48 pages or more; 0.0625 in from each spine edge on spines 0.35 in or wider, 0.03125 in on narrower ones" + ("" if even >= 48 else ". **This book is too thin for spine text.**"), INGRAM),
        ("Front and back text", "0.25 in inside the trim recommended", INGRAM),
        ("Barcode", "Required; leave at least 1.75 x 1 in clear on the back if you don't supply one", INGRAM),
        ("File", "PDF/X-1a:2001 or PDF/X-3:2002 on IngramSpark's template; CMYK; 300 ppi; total ink no more than 240%", INGRAM),
        ("**Ebook front (Kindle)**", "", ""),
        ("Size", "2,560 x 1,600 px (tall x wide); JPEG preferred; RGB; 50 MB or less", KDP_EBOOK),
        ("**Audiobook (Audible through ACX, and Voices by INaudio)**", "", ""),
        ("Size", "Square, at least 2,400 x 2,400 px; JPG, PNG or TIF; no borders. ACX adds: RGB, 8 MB or less, no barcode", f"{ACX}; {INAUDIO}"),
    ]
    out = [f"Checked {CHECKED}. The spine is an estimate: the designer builds on the printer's own template once the page count is final.", ""]
    if note:
        out += [note, ""]
    out += ["| Item | Value | Source |", "| --- | --- | --- |"]
    out += [f"| {a} | {b} | {c} |" for a, b, c in rows]
    return "\n".join(out)


TEMPLATE = """<!doctype html><html lang="en"><meta charset="utf-8"><title>Shelf test: {title}</title>
<style>
body{{font:15px/1.45 -apple-system,"Segoe UI",Helvetica,Arial,sans-serif;margin:32px;color:#111;background:#fff}}
h1{{font-size:22px;margin:0 0 4px}} h2{{font-size:16px;margin:32px 0 8px}} p,li{{max-width:46em}}
.row{{display:flex;align-items:flex-end;gap:24px;flex-wrap:wrap}} figure{{margin:0}}
figcaption,.px{{font-size:12px;color:#555;margin-top:4px}}
.shelf{{display:flex;align-items:flex-end;gap:14px;flex-wrap:wrap;padding:16px;background:#f4f4f4}}
.gray{{filter:grayscale(1)}}
.cover{{display:block;aspect-ratio:{ratio};box-shadow:0 0 0 1px #ccc;flex:none}}
.wf{{container-type:inline-size;background:{bg};color:{ink};overflow:hidden;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif}}
.wf .in{{box-sizing:border-box;height:100%;padding:7cqw;display:grid;grid-template-rows:auto auto 1fr auto;gap:3cqw}}
.wf .title{{font-weight:800;line-height:1.02;text-transform:uppercase;letter-spacing:-.01em}}
.wf .sub{{line-height:1.2}} .wf .em{{color:{accent};font-weight:700}}
.wf .img{{border:.6cqw dashed {accent};display:flex;align-items:center;justify-content:center;text-align:center;
  font-size:4cqw;color:{accent};padding:4cqw;margin:4cqw 6cqw;opacity:.9}}
.wf .author{{font-weight:700;text-align:center}}
</style>
<h1>Shelf test: {title}</h1>
<p>A cover is an advertisement. It has to work at the size of a postage stamp, in a row of other books, in about three seconds. The wireframe sets the cover's words as large as the front allows, in plain type, so it is the best case: if a line can't be read here at a size, no design will make it readable at that size. It is not a design; the designer draws the cover.</p>
<ul>{text}</ul>
<p>Under each size: how tall the capital letters of each line come out, in screen pixels. Sizes vary by store and screen; compare them with what your store shows.</p>
{rows}
<h2>On the shelf, {shelf_px} px tall</h2>
{shelf_note}
<div class="shelf">{line}</div>
<h2>On the shelf, in gray</h2>
<div class="shelf gray">{line}</div>
<h2>The three-second test</h2>
<p>Show the shelf row to someone who matches your reader for three seconds, then look away. Ask: which one would you click? What is it about? Who is it for? Write down their words. Ten people is enough to see a pattern.</p>
<script>
// Fit each line of the wireframe to its band, then print the height of its capitals.
const fit = (el, maxH, max) => {{
  let lo = 1, hi = max;
  for (let i = 0; i < 18; i++) {{
    const m = (lo + hi) / 2; el.style.fontSize = m + "cqw";
    (el.scrollWidth <= el.clientWidth + 1 && el.offsetHeight <= maxH) ? lo = m : hi = m;
  }}
  el.style.fontSize = lo + "cqw";
  return parseFloat(getComputedStyle(el).fontSize);
}};
document.querySelectorAll(".row .wf").forEach(c => {{
  const H = c.clientHeight;
  const px = [["title", fit(c.querySelector(".title"), H * .34, 30)],
              ["subtitle", fit(c.querySelector(".sub"), H * .16, 9)],
              ["author", fit(c.querySelector(".author"), H * .07, 7)]];
  const note = document.createElement("div"); note.className = "px";
  note.textContent = "Capitals: " + px.map(([k, v]) => k + " " + (v * .72).toFixed(1) + " px").join(", ");
  c.closest("figure").appendChild(note);
}});
document.querySelectorAll(".shelf .wf").forEach(c => {{
  const H = c.clientHeight;
  fit(c.querySelector(".title"), H * .34, 30); fit(c.querySelector(".sub"), H * .16, 9); fit(c.querySelector(".author"), H * .07, 7);
}});
</script>
</html>
"""


def main(argv=None):
    ap = argparse.ArgumentParser(prog="cover.py", description="Plan a book cover before a designer starts.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("sheet", help="write the shelf test page from Cover/Cover Brief.md")
    sp = sub.add_parser("specs", help="print the spine estimate and the printer and store numbers")
    sp.add_argument("pages", type=int)
    sp.add_argument("--paper", default="cream", choices=sorted(PER_PAGE))
    sp.add_argument("--trim", default="6x9")
    a = ap.parse_args(argv)
    if a.cmd == "sheet":
        sheet(Path.cwd())
    else:
        print(specs(a.pages, a.paper, a.trim))


if __name__ == "__main__":
    sys.exit(main())
