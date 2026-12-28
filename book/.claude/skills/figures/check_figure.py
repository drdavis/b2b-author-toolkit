"""Print check for one book figure drawn as SVG.

Checks, at the printed width: type at least 8 pt, lines at least 0.75 pt,
black, white and grays only, no pictures or screenshots, no prices or menu
paths. With --chapter, it also lists every line of words on the figure that
can't be found in that chapter.

Usage: python3 -I check_figure.py "<figure.svg>" [--chapter "<draft.md>"] [--width 4.6]
       python3 -I check_figure.py --selftest
Prints a JSON list of problems on stdout; [] means none.

Sizes are read from attributes and style="" on each element and its groups.
ponytail: no <style> blocks, CSS classes, em units or scaling transforms; the
figure is drawn without them and the check flags them. Parse CSS if a figure
ever truly needs them.
"""
import json, math, os, re, sys, tempfile
import xml.etree.ElementTree as ET

SHAPES = {'line', 'polyline', 'polygon', 'path', 'rect', 'circle', 'ellipse'}
TEXTS = {'text', 'tspan', 'textPath'}
INHERITED = ('font-size', 'stroke', 'stroke-width', 'fill')
PRICE = re.compile(r'[$€£¥]\s?\d|\d\s?(?:USD|EUR|GBP)\b')
MENU = re.compile(r'\w\s*[>›»]\s*\w')


def tag(el):
    return el.tag.rsplit('}', 1)[-1]


def props(el):
    p = {k: v for k, v in el.attrib.items() if '}' not in k}
    for part in p.pop('style', '').split(';'):
        if ':' in part:
            k, v = part.split(':', 1)
            p[k.strip()] = v.strip()
    return p


def px(v):
    m = re.fullmatch(r'\s*(\d+(?:\.\d+)?|\.\d+)\s*(?:px)?\s*', v or '')
    return float(m.group(1)) if m else None


def gray(v):
    v = v.strip().lower()
    if v in ('', 'none', 'transparent', 'black', 'white', 'gray', 'grey', 'currentcolor', 'inherit') or v.startswith('url('):
        return True
    m = re.fullmatch(r'#([0-9a-f]{3}|[0-9a-f]{6})', v)
    if m:
        h = m.group(1)
        h = ''.join(c * 2 for c in h) if len(h) == 3 else h
        return h[0:2] == h[2:4] == h[4:6]
    m = re.fullmatch(r'rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,[^)]*)?\)', v)
    return bool(m) and m.group(1) == m.group(2) == m.group(3)


def norm(s):
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    s = s.replace('–', '-').replace('—', '-').replace(' ', ' ')
    s = re.sub(r'[*_`]', '', s.lower())
    return re.sub(r'\s+', ' ', s).strip()


def check(svg_path, chapter_path=None, width_in=4.6):
    root = ET.parse(svg_path).getroot()
    vb = re.split(r'[\s,]+', root.get('viewBox', '').strip())
    w = float(vb[2]) if len(vb) == 4 else px(root.get('width'))
    if not w:
        return ['no viewBox or width in px on the <svg>: the print size can\'t be worked out']
    per_in = w / width_in
    min_font, min_line = 8 / 72 * per_in, 0.75 / 72 * per_in
    show = lambda x: f'{math.ceil(x * 10) / 10:g}px'
    problems, runs = [], []

    def walk(el, inh):
        t, p = tag(el), props(el)
        inh = dict(inh, **{k: p[k] for k in INHERITED if k in p})
        if t == 'style':
            problems.append('<style> block: set sizes and colors on the elements instead, so they can be checked')
        if t == 'image':
            problems.append('<image>: pictures and screenshots don\'t go in print; draw it instead')
        if re.search(r'scale|matrix', p.get('transform', '')):
            problems.append(f'<{t}> is scaled with transform="{p["transform"]}": draw it at full size instead')
        if 'class' in p:
            problems.append(f'<{t} class="{p["class"]}">: set sizes and colors on the element, not with CSS classes')
        for k in ('fill', 'stroke', 'stop-color', 'color'):
            if k in p and not gray(p[k]):
                problems.append(f'<{t}> {k}="{p[k]}": black, white and grays only')
        text = (el.text or '').strip()
        if t in TEXTS and text:
            size = px(inh.get('font-size'))
            if size is None:
                problems.append(f'text "{text}" has no font-size in px')
            elif size < min_font:
                problems.append(f'text "{text}" is {size:g}px; needs at least {show(min_font)} to print at 8 pt')
            if PRICE.search(text):
                problems.append(f'text "{text}" shows a price: prices date, keep them out of print')
            if MENU.search(text):
                problems.append(f'text "{text}" looks like a menu path: keep it out of print')
            runs.append(text)
        if t in SHAPES and inh.get('stroke', 'none').strip() not in ('none', ''):
            sw = px(inh.get('stroke-width', '1'))
            if sw is None or sw < min_line:
                problems.append(f'<{t}> line is {inh.get("stroke-width", "1")}px; needs at least {show(min_line)} to print at 0.75 pt')
        for child in el:
            walk(child, inh)

    walk(root, {})
    if chapter_path:
        chapter = norm(open(chapter_path, encoding='utf-8').read())
        for r in runs:
            key = norm(r).strip('.,:;!? ')
            # ponytail: runs with no letters (list numbers, single digits) are skipped
            if re.search(r'[a-z]', key) and key not in chapter:
                problems.append(f'not in the chapter: "{r}"')
    return list(dict.fromkeys(problems))


def selftest():
    d = tempfile.mkdtemp()
    ch = os.path.join(d, 'Ch03 v2.md')
    open(ch, 'w', encoding='utf-8').write('She wrote it on the card: *Three calls a week.* Then she drew the ladder.\n')
    good = os.path.join(d, 'good.svg')
    open(good, 'w', encoding='utf-8').write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 300">'
        '<g font-size="16" fill="#000"><text x="10" y="30">Three calls a week.</text>'
        '<text x="10" y="60"><tspan>The ladder</tspan></text><text x="10" y="90">1</text></g>'
        '<rect x="5" y="5" width="650" height="290" fill="none" stroke="black" stroke-width="1.5"/>'
        '<rect x="20" y="200" width="100" height="40" fill="#e6e6e6"/></svg>')
    bad = os.path.join(d, 'bad.svg')
    open(bad, 'w', encoding='utf-8').write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 300">'
        '<text x="10" y="30" font-size="12">Four calls a week</text>'
        '<text x="10" y="60" style="font-size:18px">Costs $49</text>'
        '<text x="10" y="90" font-size="18">File &gt; Export</text>'
        '<line x1="0" y1="0" x2="10" y2="10" stroke="#000"/>'
        '<circle cx="50" cy="50" r="5" fill="#1e90ff"/>'
        '<image href="shot.png" width="10" height="10"/></svg>')
    assert check(good, ch) == [], check(good, ch)
    found = ' | '.join(check(bad, ch))
    for want in ('is 12px; needs at least 16px', 'shows a price', 'menu path', 'line is 1px; needs at least 1.5px',
                 'fill="#1e90ff"', '<image>', 'not in the chapter: "Four calls a week"'):
        assert want in found, (want, found)
    assert check(good, width_in=3)[0].startswith('text "Three calls a week." is 16px; needs at least 24.5px')
    print('selftest ok')


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        selftest()
        sys.exit()
    args, opts = [], {}
    it = iter(sys.argv[1:])
    for a in it:
        if a in ('--chapter', '--width'):
            opts[a] = next(it, None)
        else:
            args.append(a)
    if not args:
        sys.exit(__doc__)
    print(json.dumps(check(args[0], opts.get('--chapter'), float(opts.get('--width') or 4.6)), indent=1, ensure_ascii=False))
