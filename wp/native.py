# -*- coding: utf-8 -*-
"""Turn a measured computed style into real Elementor settings.

   The CSS-first build put every size, gap and font in one stylesheet and added a
   container reset so it would win. The page then looked right and the left panel
   did nothing, because a reset beats the boxes Elementor writes from its own
   settings. This writes those settings instead, so the panel drives the page.

   Input is wp/measured/<page>-<width>.json, three widths per page, read from the
   real browser. Nothing here guesses: a value is either measured or left out.

   Setting names are checked against the list read out of a real install
   (MYSense Builder/check/names.json) - a wrong name does nothing and says nothing.
"""
import json, os, re

HERE  = os.path.dirname(os.path.abspath(__file__))
NAMES = json.load(open(os.path.join(
    os.path.dirname(os.path.dirname(HERE)), 'MYSense Builder', 'check', 'names.json')))
OK_CONTAINER = set(NAMES['elements']['container']) | set(NAMES['common'])
OK_HEADING   = set(NAMES['elements']['heading'])   | set(NAMES['common'])
OK_TEXT      = set(NAMES['elements']['text-editor']) | set(NAMES['common'])


def known(key, ok):
    """Is this a real setting name for this element?

    names.json was read from a live install, where a responsive control is
    declared once and Elementor makes padding_tablet and padding_mobile from it
    at run time. So the suffixed names are not in the list, and a plain
    membership test threw away every tablet and mobile value this emitter
    produced - the build came out desktop-only and nobody saw it, because the
    comparison runs were all at 1440.
    """
    if key in ok:
        return True
    for suf in ('_tablet', '_mobile', '_laptop', '_widescreen'):
        if key.endswith(suf) and key[:-len(suf)] in ok:
            return True
    return False
FONTS        = set(NAMES['fonts'])

W_DESK, W_TAB, W_MOB = '1440', '820', '390'
SUF = {W_DESK: '', W_TAB: '_tablet', W_MOB: '_mobile'}

# What the browser reports when nothing asked for it. The dump leaves these out,
# so an absent key means the CSS default, not "no value".
CSS_DEFAULT = {'d': 'block', 'fd': 'row', 'fw': 'nowrap', 'jc': 'normal',
               'ai': 'normal', 'ac': 'normal', 'rg': 'normal', 'cg': 'normal',
               'pt': '0px', 'pr': '0px', 'pb': '0px', 'pl': '0px',
               'mt': '0px', 'mr': '0px', 'mb': '0px', 'ml': '0px',
               'mh': 'auto', 'mw': 'none', 'fwt': '400', 'ta': 'start'}

def g(r, k):
    return r.get(k, CSS_DEFAULT.get(k)) if r else None

def px(v):
    if v in (None, 'auto', 'normal', 'none'): return None
    m = re.match(r'^(-?[\d.]+)px$', str(v))
    return float(m.group(1)) if m else None

def num(v):
    """A round number where the browser's float is one, so 23.996px reads as 24."""
    if v is None: return None
    return int(round(v)) if abs(v - round(v)) < 0.06 else round(v, 2)


# ---------- value shapes, exactly as a real install stores them ----------

def four(t, r, b, l, unit='px'):
    return {'unit': unit, 'top': _s(t), 'right': _s(r), 'bottom': _s(b), 'left': _s(l),
            'isLinked': len({t, r, b, l}) == 1}

def _s(v):
    return '' if v is None else str(num(v) if isinstance(v, float) else v)

def slider(v, unit='px'):
    return {'unit': unit, 'size': num(v) if isinstance(v, float) else v, 'sizes': []}

def gap(row, col):
    """flex_gap and grid_gaps need column and row as well, or the gap stays at zero."""
    row = num(row or 0); col = num(col or 0)
    return {'unit': 'px', 'size': col, 'column': str(col), 'row': str(row),
            'isLinked': row == col}


# ---------- containers ----------

JUSTIFY = {'flex-start': 'flex-start', 'start': 'flex-start', 'left': 'flex-start',
           'center': 'center', 'flex-end': 'flex-end', 'end': 'flex-end',
           'right': 'flex-end', 'space-between': 'space-between',
           'space-around': 'space-around', 'space-evenly': 'space-evenly'}
ALIGN   = {'flex-start': 'flex-start', 'start': 'flex-start', 'center': 'center',
           'flex-end': 'flex-end', 'end': 'flex-end', 'stretch': 'stretch',
           'baseline': 'baseline', 'normal': ''}


def even_tracks(r):
    """True when every column of this grid is the same width.

    Elementor's grid control is a number of columns, so it can only make equal
    ones. A grid whose tracks differ - 1.1fr .9fr, or an icon column beside a text
    column - cannot be said in that control, and asking for "2 columns" quietly
    halves the row. Those are built as a flex row instead, where each child
    carries its own measured width and the panel can still edit every part of it.
    """
    t = [float(x[:-2]) for x in (r.get('gtc') or '').split() if x.endswith('px')]
    return bool(t) and max(t) - min(t) < 1.5


def effective(r):
    """What this container really is, once a grid Elementor cannot express is
       counted as the flex row it will be built as."""
    if r is None: return ('block', 'row')
    d = g(r, 'd')
    if d == 'grid':
        return ('grid', 'row') if even_tracks(r) else ('flex', 'row')
    return (d, g(r, 'fd') if d in ('flex', 'inline-flex') else 'row')


def _layout(r, parent=None):
    """One width's worth of layout for one container."""
    if r is None: return {}
    d, out = g(r, 'd'), {}

    if d == 'grid' and not even_tracks(r):
        # Tracks of different widths: built as a flex row, each child measured.
        out['flex_direction'] = 'row'
        out['flex_wrap'] = 'nowrap'
        if JUSTIFY.get(g(r, 'jc')): out['flex_justify_content'] = JUSTIFY[g(r, 'jc')]
        if ALIGN.get(g(r, 'ai')):   out['flex_align_items']     = ALIGN[g(r, 'ai')]
        out['flex_gap'] = gap(px(g(r, 'rg')), px(g(r, 'cg')))
    elif d == 'grid':
        out['container_type'] = 'grid'
        cols = r.get('gtc', '')
        n = len(cols.split()) if cols and cols != 'none' else 1
        out['grid_columns_grid'] = slider(n, 'fr')
        out['grid_gaps'] = gap(px(g(r, 'rg')), px(g(r, 'cg')))
        if ALIGN.get(g(r, 'ai')): out['grid_align_items'] = ALIGN[g(r, 'ai')]
        if JUSTIFY.get(g(r, 'jc')): out['grid_justify_content'] = JUSTIFY[g(r, 'jc')]
    elif d in ('flex', 'inline-flex'):
        fd = g(r, 'fd')
        out['flex_direction'] = fd if fd in ('row', 'column', 'row-reverse', 'column-reverse') else 'row'
        out['flex_wrap'] = g(r, 'fw')
        if JUSTIFY.get(g(r, 'jc')): out['flex_justify_content'] = JUSTIFY[g(r, 'jc')]
        if ALIGN.get(g(r, 'ai')):   out['flex_align_items']     = ALIGN[g(r, 'ai')]
        if ALIGN.get(g(r, 'ac')):   out['flex_align_content']   = ALIGN[g(r, 'ac')]
        out['flex_gap'] = gap(px(g(r, 'rg')), px(g(r, 'cg')))
    else:
        # Block, list-item, inline-block. A column flex with no gap stacks these the
        # same way, and it is the only shape an Elementor container has.
        out['flex_direction'] = 'column'
        out['flex_gap'] = gap(0, 0)
        if JUSTIFY.get(g(r, 'jc')): out['flex_justify_content'] = JUSTIFY[g(r, 'jc')]
        if ALIGN.get(g(r, 'ai')):   out['flex_align_items']     = ALIGN[g(r, 'ai')]

    # Always written, both of them: left out, the padding is 10px and the gap is not zero.
    out['padding'] = four(px(g(r, 'pt')) or 0, px(g(r, 'pr')) or 0,
                          px(g(r, 'pb')) or 0, px(g(r, 'pl')) or 0)
    mt, mr, mb, ml = (px(g(r, k)) for k in ('mt', 'mr', 'mb', 'ml'))
    if any(v for v in (mt, mr, mb, ml)):
        out['margin'] = four(mt or 0, mr or 0, mb or 0, ml or 0)
    mh = px(g(r, 'mh'))
    if mh: out['min_height'] = slider(mh)
    return out


def _width(recs, parent_recs, sibs=1):
    """How wide this container is, in the terms Elementor stores.

    A percentage is not measured against the same box everywhere, which is the
    trap here:
      - a grid item is sized by its track, and a percentage on it is read against
        that track, so 23% of the row came out as 23% of one column. A grid child
        gets no width at all; grid_columns_grid on the parent already placed it.
      - a flex item's percentage is read against the whole row, gaps included, so
        the children of a row with gaps add up to more than the row and it wraps.
        Those get the calc form, with the gaps taken out first.
      - everything else is read against the parent's content box, where a plain
        percentage is right.

    Three measured widths then say whether the box keeps its pixels (a fixed one),
    its share (a proportional one), or fills until a cap (a .wrap).
    """
    at, free = {}, []
    for wkey in (W_DESK, W_TAB, W_MOB):
        r, pr = recs.get(wkey), (parent_recs or {}).get(wkey)
        if not r: continue
        w, pw = r.get('w'), r.get('pw')
        if not w or not pw or pw <= 0: continue
        pd, pdir = effective(pr)
        # An even grid's track already sets the width, and a width here would be
        # read against that track instead of the row. This is decided per width:
        # the same box is often two columns at 1440 and one at 820, and reading
        # the narrow one as "needs nothing" used to cancel the wide one as well.
        if pd == 'grid' or w >= pw * 0.985:
            free.append(wkey); continue
        at[wkey] = (w / pw, w, pd, pdir, (px(g(pr, 'cg')) or 0) if pr else 0)

    if not at: return {}

    d = at.get(W_DESK) or next(iter(at.values()))
    in_a_row = d[2] in ('flex', 'inline-flex') and d[3] in ('row', 'row-reverse')
    widths = [v[1] for v in at.values()]
    same_px = len(widths) > 1 and max(widths) - min(widths) < 1.5

    # A capped box: held at one width where the viewport is wide, free where it is narrow.
    if not in_a_row and (same_px or (len(widths) == 1 and W_DESK in at and free)):
        return {'content_width': 'boxed', 'boxed_width': slider(widths[0])}

    out = {}
    for wkey, (share, w, pd, pdir, pgap) in at.items():
        suf = SUF[wkey]
        if same_px:
            out['width' + suf] = slider(w)
        elif pd in ('flex', 'inline-flex') and pdir in ('row', 'row-reverse'):
            gaps = pgap * max(sibs - 1, 0)
            room = (recs[wkey].get('pw') or 0) - gaps
            out['width' + suf] = ({'unit': 'custom',
                                   'size': 'calc((100%% - %spx) * %s)' % (num(gaps), round(w / room, 4)),
                                   'sizes': []} if room > 0 else slider(round(share * 100, 3), '%'))
        else:
            out['width' + suf] = slider(round(share * 100, 3), '%')
    # Below the width where the box is held, it is full again - said out loud,
    # because Elementor would otherwise carry the wide value down.
    for wkey in (W_TAB, W_MOB):
        if wkey in free and any(k in at for k in (W_DESK, W_TAB)):
            out['width' + SUF[wkey]] = slider(100, '%')
    return out


def _self_align(out, recs, parent_recs):
    """Say so when a box does not stretch to the height of its row.

    A row of boxes stretches its children to the tallest by default, in flex and in
    grid alike. The design often does not want that - a short sidebar next to a long
    article stays short - and the static page says so with align-self on the child or
    align-items on the row. Read back from the measurement: a child shorter than the
    row it sits in was never stretched, so it is pinned to the start.
    """
    for wkey in (W_DESK, W_TAB, W_MOB):
        r, pr = recs.get(wkey), (parent_recs or {}).get(wkey)
        if not r or not pr: continue
        pd, pdir = effective(pr)
        if pd not in ('flex', 'inline-flex', 'grid') or pdir not in ('row', 'row-reverse'):
            continue
        inside = (pr.get('h') or 0) - (px(g(pr, 'pt')) or 0) - (px(g(pr, 'pb')) or 0)
        if inside > 2 and (r.get('h') or 0) < inside - 2:
            out['_flex_align_self' + SUF[wkey]] = 'flex-start'


def _recentre(out, recs, parent_recs):
    """Put back the "auto" that the browser reported as pixels.

    A centred box is written `margin: 0 auto`, and getComputedStyle answers with the
    offset it worked out for the width it was measured at - 49.5px at 1440. Stored as
    those pixels, the box stops being centred the moment anything around it changes.
    Where the measurement shows equal side margins on a box narrower than its parent,
    the side is written back as auto and Elementor centres it itself.
    """
    for wkey in (W_DESK, W_TAB, W_MOB):
        key = 'margin' + SUF[wkey]
        if key not in out: continue
        r, pr = recs.get(wkey), (parent_recs or {}).get(wkey)
        if not r: continue
        ml, mr = px(g(r, 'ml')), px(g(r, 'mr'))
        w, pw = r.get('w'), r.get('pw')
        if (ml and mr and abs(ml - mr) < 1.5 and w and pw and w < pw * 0.985):
            out[key] = dict(out[key], left='auto', right='auto', isLinked=False)


def container(recs, parent_recs=None, sibs=1):
    """Every native setting for one container, desktop plus what changes below it."""
    base = _layout(recs.get(W_DESK), parent_recs)
    out = dict(base)
    out.setdefault('content_width', 'full')
    for wkey in (W_TAB, W_MOB):
        step = _layout(recs.get(wkey), parent_recs)
        wider = base if wkey == W_TAB else _layout(recs.get(W_TAB), parent_recs) or base
        for k, v in step.items():
            if wider.get(k) != v:          # Elementor inherits downwards; only state a change
                out[k + SUF[wkey]] = v
    out.update(_width(recs, parent_recs, sibs))
    _recentre(out, recs, parent_recs)
    _self_align(out, recs, parent_recs)
    return {k: v for k, v in out.items() if known(k, OK_CONTAINER)}


# ---------- widgets ----------

def _font_family(ff):
    """The first family the browser reports, if Elementor has it in its list."""
    if not ff: return None
    first = ff.split(',')[0].strip().strip('"\'')
    return first if first in FONTS else None


def _typo(r):
    if r is None: return {}
    out = {}
    fs = px(r.get('fs'))
    if fs: out['typography_font_size'] = slider(fs)
    fam = _font_family(r.get('ff'))
    if fam: out['typography_font_family'] = fam
    fwt = g(r, 'fwt')
    if fwt and fwt != '400': out['typography_font_weight'] = str(fwt)
    lh = px(r.get('lh'))
    if lh and fs: out['typography_line_height'] = slider(round(lh / fs, 2), 'em')
    ls = px(r.get('ls'))
    if ls: out['typography_letter_spacing'] = slider(ls)
    if r.get('tt'): out['typography_text_transform'] = r['tt']
    return out


def widget(recs, kind='heading'):
    """Typography and colour for a heading or text widget, at all three widths."""
    base = _typo(recs.get(W_DESK))
    out = dict(base)
    if out: out['typography_typography'] = 'custom'   # without this none of it applies
    for wkey in (W_TAB, W_MOB):
        step = _typo(recs.get(wkey))
        wider = base if wkey == W_TAB else (_typo(recs.get(W_TAB)) or base)
        for k, v in step.items():
            if wider.get(k) != v:
                out[k + SUF[wkey]] = v
    r = recs.get(W_DESK) or {}
    if r.get('col'):
        out['title_color' if kind == 'heading' else 'text_color'] = r['col']
    if g(r, 'ta') not in (None, 'start'):
        out['align'] = {'left': 'left', 'center': 'center', 'right': 'right',
                        'justify': 'justify'}.get(r.get('ta'), '')
    ok = OK_HEADING if kind == 'heading' else OK_TEXT
    return {k: v for k, v in out.items() if known(k, ok) and v not in ('', None)}


# ---------- loading the measurements ----------

def load_measurements(page):
    out = {}
    d = os.path.join(HERE, 'measured')
    for wkey in (W_DESK, W_TAB, W_MOB):
        p = os.path.join(d, '%s-%s.json' % (page, wkey))
        if os.path.exists(p):
            for ym, rec in json.load(open(p)).items():
                out.setdefault(ym, {})[wkey] = rec
    return out
