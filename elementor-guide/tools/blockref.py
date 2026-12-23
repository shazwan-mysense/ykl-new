# -*- coding: utf-8 -*-
"""Turn the measured design into the settings a person types into Elementor.

   The guide used to tell Adrian to put a CSS class on an empty container and let
   a stylesheet do the rest. That is why the left panel was dead. This reads the
   same measurements the converter uses and prints, for one block of the design,
   what actually goes in the Layout tab at each of the three widths - so the
   numbers in the guide and the numbers in the build come from one source.

   Run:  python3 elementor-guide/tools/blockref.py          (needs bs4)
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.dirname(HERE)
ROOT = os.path.dirname(GUIDE)
sys.path.insert(0, os.path.join(ROOT, 'wp'))

import native                                    # the emitter, reused as-is
from measure import stamp, PAGES                 # the same stamping

W = ['1440', '820', '390']

# ---------------------------------------------------------------- the pages
ELEM, PARENT, CLASSES, TAG = {}, {}, {}, {}

def read_pages():
    for fn in PAGES:
        soup, _ = stamp(fn)
        for el in soup.body.find_all(True):
            ym = el.get('data-ym')
            if not ym:
                continue
            ELEM[ym] = el
            CLASSES[ym] = el.get('class') or []
            TAG[ym] = el.name
            for kid in el.find_all(True, recursive=False):
                if kid.get('data-ym'):
                    PARENT[kid['data-ym']] = ym

MEAS = {}
def read_measurements():
    for fn in PAGES:
        page = fn[:-5]
        for w in W:
            p = os.path.join(ROOT, 'wp', 'measured', '%s-%s.json' % (page, w))
            if os.path.exists(p):
                MEAS.setdefault(w, {}).update(json.load(open(p)))

def recs_for(ym):
    return {w: MEAS.get(w, {}).get(ym) for w in W if MEAS.get(w, {}).get(ym)}

# ---------------------------------------------------------------- the panel
# Elementor setting name -> where it lives and what the box is called, in the
# words the panel itself uses. Anything not in here is not typed by hand.
PANEL = [
    ('content_width',        'Layout',   'Content Width'),
    ('boxed_width',          'Layout',   'Width'),
    ('width',                'Layout',   'Width'),
    ('min_height',           'Layout',   'Min Height'),
    ('flex_direction',       'Layout',   'Direction'),
    ('grid_columns_grid',    'Layout',   'Columns'),
    ('grid_rows_grid',       'Layout',   'Rows'),
    ('flex_justify_content', 'Layout',   'Justify Content'),
    ('flex_align_items',     'Layout',   'Align Items'),
    ('flex_gap',             'Layout',   'Gaps'),
    ('grid_gaps',            'Layout',   'Gaps'),
    ('flex_wrap',            'Layout',   'Wrap'),
    ('padding',              'Advanced', 'Padding'),
    ('margin',               'Advanced', 'Margin'),
    ('_flex_align_self',     'Advanced', 'Align Self'),
    ('align_self',           'Advanced', 'Align Self'),
    # widgets
    ('typography_font_size',      'Style', 'Size'),
    ('typography_font_weight',    'Style', 'Weight'),
    ('typography_line_height',    'Style', 'Line Height'),
    ('typography_letter_spacing', 'Style', 'Letter Spacing'),
    ('typography_text_transform', 'Style', 'Transform'),
    ('align',                     'Style', 'Alignment'),
    ('text_align',                'Style', 'Alignment'),
]
WORDS = {
    'row': 'Row', 'column': 'Column', 'row-reverse': 'Row reversed',
    'column-reverse': 'Column reversed', 'flex-start': 'Start', 'flex-end': 'End',
    'center': 'Centre', 'space-between': 'Space between', 'space-around': 'Space around',
    'stretch': 'Stretch', 'wrap': 'On', 'nowrap': 'Off', 'full': 'Full Width',
    'boxed': 'Boxed', 'uppercase': 'Uppercase', 'none': 'None',
    'left': 'Left', 'right': 'Right', 'justify': 'Justified',
}

def num(v):
    """A measured length as a person would type it: whole pixels, no .48."""
    if v in (None, ''):
        return '0'
    if isinstance(v, str) and not v.replace('.', '', 1).lstrip('-').isdigit():
        return v                                        # auto, and the like
    try:
        f = float(v)
    except (TypeError, ValueError):
        return str(v)
    return str(int(round(f)))


def show(key, v):
    """One setting value, as the panel shows it."""
    if isinstance(v, str):
        return WORDS.get(v, v)
    if isinstance(v, dict):
        if 'top' in v:                                   # four sides
            u = v.get('unit', 'px')
            sides = [num(v.get(k)) for k in ('top', 'right', 'bottom', 'left')]
            if len(set(sides)) == 1:
                return '%s%s all round' % (sides[0], u)
            return 'top %s, right %s, bottom %s, left %s' % tuple(sides)
        if 'column' in v or 'row' in v:                  # a gap
            c, r = num(v.get('column')), num(v.get('row'))
            return ('%spx' % c) if c == r else ('%spx across, %spx down' % (c, r))
        if 'size' in v:
            s = v.get('size')
            if s in (None, ''):
                return None
            if key.startswith('grid_columns') or key.startswith('grid_rows'):
                return num(s)                            # a count, not a length
            return '%s%s' % (num(s), v.get('unit', 'px'))
    if v in (None, ''):
        return None
    return str(v)

def rows_for(settings):
    """Panel rows: [(tab, box, desktop, tablet, mobile)], in panel order."""
    out = []
    for key, tab, box in PANEL:
        vals = []
        for suf in ('', '_tablet', '_mobile'):
            if key.startswith('_'):
                k = '_' + key[1:] + suf if suf else key
                k = key + suf
            else:
                k = key + suf
            vals.append(show(key, settings.get(k)) if k in settings else None)
        if not any(v is not None for v in vals):
            continue
        # a width that is only ever 100% is not worth a row
        if box == 'Width' and all(v in ('100%', None) for v in vals):
            continue
        d, t, m = vals
        t = t if (t is not None and t != d) else ''
        m = m if (m is not None and m != (vals[1] if vals[1] is not None else d)) else ''
        out.append((tab, box, d if d is not None else '\u2014', t, m))
    # Two controls can wear the same label - a container that is a flex row on
    # desktop and a grid lower down has both flex_gap and grid_gaps - so fold
    # rows with one label together rather than printing the box name twice.
    merged = []
    for row in out:
        for i, have in enumerate(merged):
            if have[0] == row[0] and have[1] == row[1]:
                merged[i] = (have[0], have[1]) + tuple(
                    (have[2 + j] or row[2 + j] or '') for j in range(3))
                break
        else:
            merged.append(row)
    return merged

# ---------------------------------------------------------------- the blocks
def within(ym, wanted):
    """Is this element inside a box carrying one of these classes?"""
    cur = PARENT.get(ym)
    while cur:
        if any(c in CLASSES.get(cur, []) for c in wanted):
            return True
        cur = PARENT.get(cur)
    return False


def find(cls, page=None, nth=0, inside=None):
    """The nth element carrying this class, in page order.

    The first match is often the wrong one to show: .wrap, for instance, is used
    by the utility bar at the very top of every page before any section uses it,
    and that one is 38px tall with its items pushed apart. Pass inside to pick a
    representative from the page body instead.
    """
    hits = [ym for ym in sorted(ELEM, key=lambda x: (x.split(':')[0], int(x.split(':')[1])))
            if cls in CLASSES[ym] and (page is None or ym.startswith(page + ':'))
            and (inside is None or within(ym, inside))]
    return hits[nth] if len(hits) > nth else None

def settings_for(ym):
    recs = recs_for(ym)
    if not recs:
        return None, None
    pym = PARENT.get(ym)
    precs = recs_for(pym) if pym else None
    sibs = 1
    if pym:
        sibs = max(1, len([k for k in ELEM[pym].find_all(True, recursive=False)
                           if k.get('data-ym')]))
    native.MEAS = MEAS
    return native.container(recs, precs, sibs), recs

def block(cls, page=None, nth=0, inside=None):
    ym = find(cls, page, nth, inside)
    if not ym:
        return None
    st, recs = settings_for(ym)
    if st is None:
        return None
    return {'ym': ym, 'tag': TAG[ym], 'classes': CLASSES[ym],
            'rows': rows_for(st),
            'size': {w: (recs[w].get('w'), recs[w].get('h')) for w in recs}}

# Blocks whose first use on a page is in the header or the top bar, not the body.
NESTED = {'wrap', 'ticks', 'abox'}

BLOCKS = [
    ('sec',              None, 0, 'A plain section'),
    ('sec--airy',        None, 0, 'A section with more air'),
    ('sec--tight',       None, 0, 'A tighter section'),
    ('sec--band',        None, 0, 'A dark band section'),
    ('phero',            None, 0, 'The page hero'),
    ('wrap',             None, 0, 'The inner width holder'),
    ('sec-head',         None, 0, 'A section heading block'),
    ('sec-head--center', None, 0, 'A centred section heading'),
    ('tiles',            None, 0, 'A grid of tiles'),
    ('tile',             None, 0, 'One tile'),
    ('proc',             None, 0, 'The numbered steps row'),
    ('proc-i',           None, 0, 'One numbered step'),
    ('abox',             None, 0, 'A bordered box'),
    ('faq-i',            None, 0, 'One FAQ row'),
    ('statrow',          None, 0, 'The figures row'),
    ('cta',              None, 0, 'The closing call to action'),
    ('split',            None, 0, 'A two-column split'),
    ('prose',            None, 0, 'A long body-copy column'),
    ('aside',            None, 0, 'The sidebar beside the copy'),
    ('ticks',            None, 0, 'A ticked list'),
]

def main():
    read_pages(); read_measurements()
    out = {}
    for cls, page, nth, what in BLOCKS:
        inside = ('sec', 'sec--airy', 'sec--tight', 'sec--band', 'phero') if cls in NESTED else None
        b = block(cls, page, nth, inside)
        if b:
            b['what'] = what
            out[cls] = b
        else:
            sys.stderr.write('no measurement for .%s\n' % cls)
    p = os.path.join(GUIDE, 'tools', 'blocks.json')
    json.dump(out, open(p, 'w'), indent=1)
    print('%s: %d blocks' % (os.path.relpath(p, ROOT), len(out)))
    for cls in ('sec', 'wrap', 'tiles', 'tile'):
        if cls in out:
            print('\n.%s  %s' % (cls, out[cls]['what']))
            for tab, box, d, t, m in out[cls]['rows']:
                print('   %-9s %-16s %-34s %-22s %s' % (tab, box, d, t, m))

if __name__ == '__main__':
    main()
