# -*- coding: utf-8 -*-
"""Turn YKL's static index.html into Elementor element trees.
   Emits header.json, footer.json, home.json next to this file.
   Each static element becomes one Elementor element carrying the same classes
   (+ t-<tag>), so the ported site CSS styles it unchanged.
   Run:  python3 wp/convert_ykl.py        (needs bs4; do NOT use -I)"""
import re, json, os, hashlib, html as H
from bs4 import BeautifulSoup, NavigableString, Tag, Comment

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
M    = json.load(open(os.path.join(HERE, 'media.json')))
BASE, MAP = M['base'], M['map']

MISSING = set()

def load(filename):
    """Read one static page and get it ready: no comments, no <picture>, and every
       asset pointed at the WordPress upload instead of assets/img/."""
    s = BeautifulSoup(open(os.path.join(ROOT, filename), encoding='utf-8').read(), 'html.parser')
    for c in s.find_all(string=lambda x: isinstance(x, Comment)): c.extract()
    for p in s.find_all('picture'): p.unwrap()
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
             'width','height','loading','fetchpriority','id','novalidate','decoding'}
STYLES = {}
def style_class(st):
    if st not in STYLES: STYLES[st] = 'ys%d' % (len(STYLES)+1)
    return STYLES[st]

def classes(el):
    c = list(el.get('class') or [])
    c.append('t-' + el.name)
    if el.get('style'): c.append(style_class(el['style']))
    return ' '.join(dict.fromkeys(c))

def attrs(el):
    out = []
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
def inner(el):   return el.decode_contents().strip()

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

def is_leaf(el):
    if not text_of(el): return False
    for d in el.descendants:
        if isinstance(d, Tag) and d.name not in INLINE: return False
    if el.name == 'h1': return True
    return not any(isinstance(ch, Tag) and is_icon_only(ch) for ch in el.children)

def leaf_widget(el):
    s = base_settings(el, False); tag = el.name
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
    if el.name == 'svg': return [html_widget(str(el), 'Icon')]
    if el.name == 'img': return [image_widget(el)]
    # NOT an Elementor Button widget: that nests an <a> with Elementor's own green
    # chrome inside our .btn box. Keep the anchor itself, exactly like the static page.
    if el.name in ('a','button') and ('btn' in cls or 'fab' in cls):
        s = base_settings(el, True)
        s['html_tag'] = 'a' if el.name == 'a' else 'div'
        if el.name == 'a':
            s['link'] = {'url': wp_href(el.get('href')),
                         'is_external': 'on' if el.get('target')=='_blank' else '',
                         'nofollow':'', 'custom_attributes':''}
        kids = []
        for ch in el.children: kids += convert(ch)
        return [C(s, kids, ('Button: ' + text_of(el))[:40])]
    if el.name in ('form','input','select','textarea','details','dialog','table'):
        return [html_widget(str(el), title_of(el))]
    if el.get('aria-hidden') == 'true' or is_icon_only(el):
        return [html_widget(str(el), title_of(el))]
    if is_leaf(el) and el.name not in ('a','button'):
        return [leaf_widget(el)]
    s = base_settings(el, True)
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

def emit(name, nodes):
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
emit('header', [ubar, hdr, drawer])
emit('footer', [ft, fab])
emit('home',   secs)

# The inner pages. Header and footer come from the two SenseBuild templates, so only the
# sections are converted. They are done AFTER home on purpose: the ysN inline-style classes
# are numbered in the order they are first seen, and a page added here must never renumber
# the classes a page already on the website is using.
PAGES = [
    ('about',    'about.html'),
    ('services', 'services.html'),
    ('contact',  'contact.html'),
    # The six area pages. Layout B: hero, article plus the sidebar, service
    # cards, FAQ, closing CTA - no five-steps block.
    ('area-bangsar-south', 'apple-repair-bangsar-south.html'),
    ('area-petaling-jaya', 'apple-repair-petaling-jaya.html'),
    ('area-mont-kiara',    'apple-repair-mont-kiara.html'),
    ('area-kuala-lumpur',  'apple-repair-kuala-lumpur.html'),
    ('area-publika',       'apple-repair-publika.html'),
    ('area-ampang',        'apple-repair-ampang.html'),
]
for name, filename in PAGES:
    page = load(filename)
    emit(name, page.body.find_all('section', recursive=False))

if MISSING: print('  !! images not in the media map:', sorted(MISSING))
json.dump(STYLES, open(os.path.join(HERE,'_inline_styles.json'),'w'))
css = '\n'.join('.%s.%s{%s}' % (c, c, st.rstrip(';')) for st, c in STYLES.items())
io_p = os.path.join(HERE,'inline-styles.css')
open(io_p,'w',encoding='utf-8').write('/* YKL: rules that were inline style= on the static page */\n'+css+'\n')
print('  inline styles needing a class:', len(STYLES))
