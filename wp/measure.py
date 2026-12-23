# -*- coding: utf-8 -*-
"""Step 1 of the native build: stamp every element of a static page with an id,
   write the stamped copy somewhere a local server can reach, and say what to open.

   The browser then reads the real computed layout and typography at each width.
   Guessing those from the stylesheet is what the CSS-first build did; measuring
   them is what lets the converter write real Elementor settings instead.

   Run:  python3 wp/measure.py            (needs bs4; do NOT use -I)
"""
import os, sys, json, shutil, subprocess
from bs4 import BeautifulSoup, Comment

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SERVE = os.environ.get('YKL_SERVE', '/private/tmp/claude-501/s/508091467089/scratchpad/ykl-measure')

# Every page the build needs, in the order convert_ykl.py emits them.
PAGES = ['index.html', 'about.html', 'services.html', 'contact.html']

SKIP = {'script', 'style', 'template', 'meta', 'link', 'title', 'head', 'br'}


def stamp(filename):
    """Same preprocessing as the converter, then one id per element, in tree order."""
    s = BeautifulSoup(open(os.path.join(ROOT, filename), encoding='utf-8').read(), 'html.parser')
    for c in s.find_all(string=lambda x: isinstance(x, Comment)):
        c.extract()
    for p in s.find_all('picture'):
        p.unwrap()
    page = filename[:-5]
    n = 0
    for el in s.body.find_all(True):
        if el.name in SKIP:
            continue
        n += 1
        el['data-ym'] = '%s:%d' % (page, n)
    return s, n


def main():
    if os.path.isdir(SERVE):
        shutil.rmtree(SERVE)
    os.makedirs(SERVE)
    # the pages reference assets/ relatively, so the whole folder has to come along
    for d in ('assets',):
        if os.path.isdir(os.path.join(ROOT, d)):
            shutil.copytree(os.path.join(ROOT, d), os.path.join(SERVE, d))
    out = {}
    for f in PAGES:
        s, n = stamp(f)
        open(os.path.join(SERVE, f), 'w', encoding='utf-8').write(str(s))
        out[f] = n
        print('  %-16s %4d elements stamped' % (f, n))
    json.dump(out, open(os.path.join(HERE, 'measured-pages.json'), 'w'), indent=1)
    print('\nserve dir:', SERVE)
    print('total elements:', sum(out.values()))


if __name__ == '__main__':
    main()
