# -*- coding: utf-8 -*-
"""Turn YKL's static index.html into Elementor element trees.
   Emits header.json, footer.json, home.json next to this file.
   Each static element becomes one Elementor element carrying the same classes
   (+ t-<tag>), so the ported site CSS styles it unchanged.
   Run:  python3 wp/convert_ykl.py        (needs bs4; do NOT use -I)"""
import re, json, os, hashlib, sys, html as H
from bs4 import BeautifulSoup, NavigableString, Tag, Comment
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import native

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
M    = json.load(open(os.path.join(HERE, 'media.json')))
BASE, MAP = M['base'], M['map']

MISSING = set()

# The measurements of whichever static page is being converted, keyed by the id
# stamp() wrote. Set by emit(); empty means no measurement, and then nothing
# native is written rather than something invented.
MEAS = {}

# What each stamped element turned into. make_css.py needs this to know which CSS
# rules may lose their layout to the container settings and which may not: a rule
# that reaches inside a raw HTML widget still has to do all the work itself,
# because there is no Elementor box in there to carry a setting.
KIND = {}
def mark(el, kind):
    ym = el.get('data-ym') if isinstance(el, Tag) else None
    if ym: KIND[ym] = kind
    if kind == 'raw':
        for d in el.descendants:
            if isinstance(d, Tag) and d.get('data-ym'): KIND[d['data-ym']] = 'inside-raw'

NATIVE_ON  = os.environ.get('YKL_NATIVE', '1') != '0'
NATIVE_HIT = [0, 0]   # elements dressed from a measurement, elements without one

def native_for(el, kind):
    """The Elementor settings that carry this element's measured layout or type.

    kind is 'container', 'heading' or 'text'. Layout in the container's own
    settings is the rule for every SenseBuild build; this is where it comes from.
    """
    if not NATIVE_ON: return {}
    recs = MEAS.get(el.get('data-ym') or '')
    if not recs:
        NATIVE_HIT[1] += 1
        return {}
    NATIVE_HIT[0] += 1
    if kind == 'container':
        par = el.parent.get('data-ym') if isinstance(el.parent, Tag) else None
        # How many boxes share the row. A flex child's percentage is read against
        # the whole row, gaps and all, so the width can only be worked out once the
        # gaps between these siblings are known.
        sibs = sum(1 for sb in (el.parent.children if isinstance(el.parent, Tag) else [])
                   if isinstance(sb, Tag) and sb.get('data-ym'))
        return native.container(recs, MEAS.get(par or ''), max(sibs, 1))
    return native.widget(recs, 'heading' if kind == 'heading' else 'text')

# Elements the browser has no box for, so the measuring pass skips them and the
# numbering here has to skip exactly the same ones.
STAMP_SKIP = {'script','style','template','meta','link','title','head','br'}

def stamp(s, filename):
    """One id per element, in tree order, matching wp/measure.py exactly.

    The measuring pass reads the real computed layout of the static page and files
    it under these ids; this is how a converted element finds its own measurement.
    Shared code, not two copies, because a numbering that drifts by one would
    quietly dress every element in its neighbour's settings.
    """
    n = 0
    for el in s.body.find_all(True):
        if el.name in STAMP_SKIP: continue
        n += 1
        el['data-ym'] = '%s:%d' % (filename[:-5], n)
    return n

def load(filename):
    """Read one static page and get it ready: no comments, no <picture>, and every
       asset pointed at the WordPress upload instead of assets/img/."""
    s = BeautifulSoup(open(os.path.join(ROOT, filename), encoding='utf-8').read(), 'html.parser')
    for c in s.find_all(string=lambda x: isinstance(x, Comment)): c.extract()
    for p in s.find_all('picture'): p.unwrap()
    stamp(s, filename)
    for el in s.find_all(True):
        for a in ('src', 'data-img', 'poster'):
            v = el.get(a)
            if v and v.startswith('assets/img/'):
                f = v.split('/')[-1]
                if f in MAP: el[a] = BASE + f
                else: MISSING.add('%s: %s' % (filename, f))
    return s

soup = load('index.html')

_n = [0]
def eid():
    _n[0] += 1
    return hashlib.md5(('ykl%d' % _n[0]).encode()).hexdigest()[:7]

INLINE    = {'span','strong','b','em','small','br','mark','i','sup','sub','s','u','abbr','time',
             'svg','path','circle','rect','line','polyline','polygon','g','use','ellipse','defs'}
KEEP_TAGS = {'section','article','header','footer','aside','nav','main','a','ul','ol','li','figure'}
ATTR_SKIP = {'class','style','href','target','rel','type','hidden','src','srcset','alt',
             'width','height','loading','fetchpriority','id','novalidate','decoding',
             'data-ym'}
STYLES = {}
def style_class(st):
    if st not in STYLES: STYLES[st] = 'ys%d' % (len(STYLES)+1)
    return STYLES[st]

def classes(el):
    c = list(el.get('class') or [])
    c.append('t-' + el.name)
    if el.get('style'): c.append(style_class(el['style']))
    return ' '.join(dict.fromkeys(c))

# A build that keeps the measuring id on every element, so the WordPress page and
# the static page can be compared element by element and the first one that drifts
# can be found. Off for a real build: the id has no business on a live page.
DEBUG_YM = os.environ.get('YKL_DEBUG_YM') == '1'

def attrs(el):
    out = []
    if DEBUG_YM and el.get('data-ym'): out.append('data-ym|' + el['data-ym'])
    for k, v in el.attrs.items():
        if k in ATTR_SKIP: continue
        if isinstance(v, list): v = ' '.join(v)
        out.append('%s|%s' % (k, v))
    return '\n'.join(out)

def title_of(el):
    c = el.get('class') or []
    base = c[0] if c else el.name
    return base.replace('--',' ').replace('-',' ').strip().capitalize()[:40] or el.name

def base_settings(el, is_container):
    s = {('css_classes' if is_container else '_css_classes'): classes(el)}
    a = attrs(el)
    if a: s['_attributes'] = a
    if el.get('id'): s['_element_id'] = el['id']
    return s

def W(t, s, name=None):
    if name: s['_title'] = name
    return {'id': eid(), 'elType':'widget', 'widgetType': t, 'settings': s, 'elements': []}

def C(s, kids, name=None):
    s.setdefault('content_width','full')
    if name: s['_title'] = name
    return {'id': eid(), 'elType':'container', 'isInner': False, 'settings': s, 'elements': kids}

def html_widget(markup, name='Decoration'):
    return W('html', {'html': markup, '_css_classes': 'ykl-raw'}, name)

def text_of(el): return el.get_text().strip()
# The measuring ids go on every element so the browser can report that element's
# real layout, and they are read back out of the measurement file by id, never
# out of the page. A raw HTML block is serialised whole, though, so they have to
# come off here or they ship inside the markup.
RE_YM = re.compile(r'\s*data-ym="[^"]*"')


def strip_ym(markup):
    return RE_YM.sub('', markup)


def inner(el):   return strip_ym(el.decode_contents().strip())

def wp_href(h):
    """Turn a static site link into a WordPress one.

    The static pages are flat files (services.html, devices.html). Left alone,
    a browser reads "services.html" in a WP page as a hostname and the link
    goes to http://services.html. Map them onto WordPress paths instead.
    """
    h = (h or '#').strip()
    if not h or h.startswith(('#', 'http://', 'https://', '//', 'tel:',
                              'mailto:', 'javascript:', 'wa.me', '/')):
        return h or '#'
    h = h[2:] if h.startswith('./') else h
    m = re.match(r'^([A-Za-z0-9._\-/]+)\.html(.*)$', h)
    if not m:
        return h
    slug, rest = m.group(1), m.group(2)
    return ('/' + rest.lstrip('/')) if slug in ('index', 'home') else '/%s/%s' % (slug, rest.lstrip('/'))

def is_icon_only(el):
    return (isinstance(el, Tag) and not text_of(el)
            and not el.find('img') and el.name not in ('img','br','input','hr'))

def flows_inline(el):
    """True when the measurement says every child of this box sits in the line."""
    if el.name in ('ul','ol','table','form','section','header','footer','nav','main','figure'):
        return False
    kids = [k for k in el.children if isinstance(k, Tag) and k.get('data-ym')]
    if not kids or len(kids) > 12: return False
    mine = MEAS.get(el.get('data-ym') or '', {}).get('1440') or {}
    if (mine.get('d') or 'block') not in ('block', 'inline', 'list-item'): return False
    for k in kids:
        r = MEAS.get(k['data-ym'], {}).get('1440') or {}
        if (r.get('d') or 'block') not in ('inline', 'inline-block'): return False
    return True

def is_leaf(el):
    if not text_of(el): return False
    for d in el.descendants:
        if isinstance(d, Tag) and d.name not in INLINE: return False
    if el.name == 'h1': return True
    return not any(isinstance(ch, Tag) and is_icon_only(ch) for ch in el.children)

# Elementor writes a heading's type on the <h1> inside the widget, not on the box
# the design's classes land on. That box keeps the default 16px, and every length
# the sheet states in ch or em - "max-width:16ch" on a hero heading - is then
# worked out against 16px instead of 56px, so the heading comes out a quarter of
# its width. The box gets its measured size back through one of these classes.
FS_CLASSES = {}
def fs_class(el):
    recs = MEAS.get(el.get('data-ym') or '') or {}
    out = []
    for wkey, tag in (('1440', ''), ('820', 't'), ('390', 'm')):
        fs = (recs.get(wkey) or {}).get('fs')
        if not fs: continue
        n = fs[:-2].replace('.', '_')
        c = 'ykl-fs%s-%s' % ('-' + tag if tag else '', n)
        FS_CLASSES[c] = (wkey, fs)
        out.append(c)
    return out

def leaf_widget(el):
    s = base_settings(el, False); tag = el.name
    s.update(native_for(el, 'text' if tag == 'p' and len(text_of(el)) > 90 else 'heading'))
    s['_css_classes'] = ' '.join(filter(None, [s.get('_css_classes', '')] + fs_class(el))).strip()
    if tag in ('h1','h2','h3','h4','h5','h6'):
        s.update(title=inner(el), header_size=tag)
        return W('heading', s, title_of(el))
    if tag == 'p' and len(text_of(el)) > 90:
        s.update(editor='<p>' + inner(el) + '</p>')
        return W('text-editor', s, title_of(el))
    # Elementor can only render h1-h6, p, div and span, so <b>, <small> and the
    # rest lose their tag. Leave a marker class behind; make_css.py teaches the
    # ported CSS to match it wherever the stylesheet selects on the tag.
    s.update(title=inner(el),
             header_size='p' if tag=='p' else ('span' if tag in INLINE else 'div'))
    if tag not in ('p', 'div', 'span'):
        s['_css_classes'] = (s.get('_css_classes', '') + ' ykl-t-' + tag).strip()
    return W('heading', s, title_of(el))

def text_run(t):
    return W('heading', {'title': H.escape(t.strip()), 'header_size':'span',
                         '_css_classes':'t-text'}, 'Text')

def button_widget(el):
    s = {'_css_classes': ' '.join(el.get('class') or []), 'size':'sm'}
    sp = el.find('span')
    s['text'] = (sp.get_text().strip() if sp else text_of(el))
    s['link'] = {'url': wp_href(el.get('href')),
                 'is_external': 'on' if el.get('target')=='_blank' else '',
                 'nofollow':'', 'custom_attributes':''}
    a = attrs(el)
    if a: s['_attributes'] = a
    return W('button', s, ('Button: ' + s['text'])[:40])

def image_widget(el):
    src = el.get('src') or ''
    f = src.split('/')[-1]
    s = base_settings(el, False)
    s['image'] = {'url': src, 'id': MAP.get(f, ''), 'alt': el.get('alt') or '',
                  'source':'library', 'size':''}
    s['image_size'] = 'full'
    return W('image', s, ('Image: ' + (el.get('alt') or f))[:40])

def convert(el):
    if isinstance(el, NavigableString):
        return [text_run(el)] if el.strip() else []
    if not isinstance(el, Tag): return []
    cls = set(el.get('class') or [])
    if el.name in ('script','style','template'): return []
    if el.name == 'svg': mark(el, 'raw'); return [html_widget(strip_ym(str(el)), 'Icon')]
    if el.name == 'img': mark(el, 'image'); return [image_widget(el)]
    # NOT an Elementor Button widget: that nests an <a> with Elementor's own green
    # chrome inside our .btn box. Keep the anchor itself, exactly like the static page.
    if el.name in ('a','button') and ('btn' in cls or 'fab' in cls):
        mark(el, 'container')
        s = base_settings(el, True)
        s.update(native_for(el, 'container'))
        s['html_tag'] = 'a' if el.name == 'a' else 'div'
        if el.name == 'a':
            s['link'] = {'url': wp_href(el.get('href')),
                         'is_external': 'on' if el.get('target')=='_blank' else '',
                         'nofollow':'', 'custom_attributes':''}
        kids = []
        for ch in el.children: kids += convert(ch)
        return [C(s, kids, ('Button: ' + text_of(el))[:40])]
    if el.name in ('form','input','select','textarea','details','dialog','table'):
        mark(el, 'raw'); return [html_widget(strip_ym(str(el)), title_of(el))]
    if el.get('aria-hidden') == 'true' or is_icon_only(el):
        mark(el, 'raw'); return [html_widget(strip_ym(str(el)), title_of(el))]
    # A box whose children all sit in the line, not under one another: a breadcrumb,
    # a sentence with a link in it, a price with its currency. An Elementor container
    # is always flex or grid, so built as one every child becomes its own row and the
    # line turns into a column three times as tall. Kept as one text widget instead,
    # so the line stays a line and the team still edits it as text.
    if flows_inline(el):
        mark(el, 'flow')
        w = base_settings(el, False)
        w['_css_classes'] = ' '.join(filter(None, [w.get('_css_classes', '')] + fs_class(el))).strip()
        w['editor'] = inner(el)
        return [W('text-editor', w, title_of(el))]
    if is_leaf(el) and el.name not in ('a','button'):
        mark(el, 'text' if el.name == 'p' and len(text_of(el)) > 90 else 'heading')
        return [leaf_widget(el)]
    mark(el, 'container')
    s = base_settings(el, True)
    s.update(native_for(el, 'container'))
    s['html_tag'] = el.name if el.name in KEEP_TAGS else 'div'
    if el.name == 'a':
        s['link'] = {'url': wp_href(el.get('href')),
                     'is_external': 'on' if el.get('target')=='_blank' else '',
                     'nofollow':'', 'custom_attributes':''}
    kids = []
    for ch in el.children: kids += convert(ch)
    return [C(s, kids, title_of(el))]

def count(n): return 1 + sum(count(k) for k in n['elements'])
def tally(n, d):
    if n['elType']=='widget': d[n['widgetType']] = d.get(n['widgetType'],0)+1
    for k in n['elements']: tally(k, d)

def emit(name, nodes, measured=None):
    global MEAS
    MEAS = native.load_measurements(measured or name)
    out = []
    for nd in nodes:
        if nd is None: continue
        out += convert(nd)
    p = os.path.join(HERE, name + '.json')
    json.dump(out, open(p,'w',encoding='utf-8'), ensure_ascii=False)
    d = {}
    for n in out: tally(n, d)
    print('  %-8s %3d top-level, %4d elements  %s' % (name, len(out), sum(count(n) for n in out), d))
    return out

body  = soup.body
ubar  = body.find('div', class_='ubar')
hdr   = body.find('header', class_='hdr')
drawer= body.find('nav', class_='drawer')
ft    = body.find('footer', class_='ft')
fab   = body.find('a', class_='fab')
secs  = [s for s in body.find_all('section', recursive=False)]

print('converting:')
emit('header', [ubar, hdr, drawer], 'index')
emit('footer', [ft, fab],                 'index')
emit('home',   secs,                      'index')

# The inner pages. Header and footer come from the two SenseBuild templates, so only the
# sections are converted. They are done AFTER home on purpose: the ysN inline-style classes
# are numbered in the order they are first seen, and a page added here must never renumber
# the classes a page already on the website is using.
PAGES = [
    ('about',    'about.html'),
    ('services', 'services.html'),
    ('contact',  'contact.html'),
]
for name, filename in PAGES:
    page = load(filename)
    emit(name, page.body.find_all('section', recursive=False), filename[:-5])

print('  measured %d elements, %d without a measurement' % tuple(NATIVE_HIT))
if MISSING: print('  !! images not in the media map:', sorted(MISSING))
# The sheet that gives each widget box the font size its own ch and em lengths
# are worked out against. Nothing here is visible: the box holds only the heading.
BP = {'1440': None, '820': 1024, '390': 767}
lines, med = [], {}
for c, (wkey, fs) in sorted(FS_CLASSES.items()):
    rule = '.%s.%s{font-size:%s}' % (c, c, fs)
    if BP[wkey] is None: lines.append(rule)
    else: med.setdefault(BP[wkey], []).append(rule)
for w in sorted(med, reverse=True):
    lines.append('@media(max-width:%dpx){%s}' % (w, ''.join(med[w])))
open(os.path.join(HERE, 'widget-font-size.css'), 'w', encoding='utf-8').write(
    '/* YKL: the font size each widget box needs so its own ch and em lengths\n'
    '   come out right. Elementor puts the type on the heading inside the box. */\n'
    + '\n'.join(lines) + '\n')
print('  widget font-size classes:', len(FS_CLASSES))
json.dump(KIND, open(os.path.join(HERE,'_element_kinds.json'),'w'))
print('  what each element became:', {k: sum(1 for v in KIND.values() if v==k)
      for k in ('container','heading','text','image','raw','inside-raw')})
json.dump(STYLES, open(os.path.join(HERE,'_inline_styles.json'),'w'))
css = '\n'.join('.%s.%s{%s}' % (c, c, st.rstrip(';')) for st, c in STYLES.items())
io_p = os.path.join(HERE,'inline-styles.css')
open(io_p,'w',encoding='utf-8').write('/* YKL: rules that were inline style= on the static page */\n'+css+'\n')
print('  inline styles needing a class:', len(STYLES))
