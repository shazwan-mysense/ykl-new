#!/usr/bin/env python3
"""Build the WordPress copy of the site CSS.

Two jobs:
  1. drop the global reset, which strips the spacing Elementor relies on
  2. double the first class of every selector, so our rules outrank Elementor's

Run from the project root:  python3 wp/make_css.py
"""
import io, re, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC  = os.path.join(ROOT, 'assets', 'css', 'v2.css')
OUT  = os.path.join(ROOT, 'elementor-guide', '3-code', 'site-css.css')
HERE = os.path.join(ROOT, 'wp')

css = io.open(SRC, encoding='utf-8').read()
css_src_for_check = css

# ---- 0. give the layout back to the container settings --------------------
# The build writes each container's direction, gap, padding and width into its own
# Elementor settings, read from the measured static page. Those settings are how the
# left panel edits a page. A rule in this sheet sits at (1,2,1) or higher and would
# beat them, so where a rule only ever lands on an Elementor box, its layout
# declarations come out here and the settings are left to do the work.
#
# Which rules those are is not guessed: every selector is matched against the static
# pages themselves, and the converter has recorded what each element became. A rule
# that reaches inside a raw HTML widget keeps everything, because in there the markup
# is the static page's own and no setting can reach it.
import json
from bs4 import BeautifulSoup, Comment

KINDS = {}
_kp = os.path.join(HERE, '_element_kinds.json')
if os.path.exists(_kp): KINDS = json.load(open(_kp))

def _stamped_pages():
    pages = []
    for f in ('index.html', 'about.html', 'services.html', 'contact.html'):
        fp = os.path.join(ROOT, f)
        if not os.path.exists(fp): continue
        soup = BeautifulSoup(io.open(fp, encoding='utf-8').read(), 'html.parser')
        for c in soup.find_all(string=lambda x: isinstance(x, Comment)): c.extract()
        for pic in soup.find_all('picture'): pic.unwrap()
        n = 0
        for el in soup.body.find_all(True):
            if el.name in {'script','style','template','meta','link','title','head','br'}: continue
            n += 1
            el['data-ym'] = '%s:%d' % (f[:-5], n)
        pages.append(soup)
    return pages

PAGES_SOUP = _stamped_pages() if KINDS else []

# Layout, which a container setting now carries. height stays: a container has no
# height control, only a minimum. display:none stays too - that is not layout.
LAYOUT_PROPS = {
    'display', 'flex', 'flex-direction', 'flex-wrap', 'flex-flow', 'flex-basis',
    'justify-content', 'justify-items', 'align-items', 'align-content',
    'gap', 'row-gap', 'column-gap', 'grid-template-columns', 'grid-template-rows',
    'grid-auto-flow', 'grid-auto-rows', 'grid-auto-columns',
    'padding', 'padding-top', 'padding-right', 'padding-bottom', 'padding-left',
    'padding-inline', 'padding-block', 'padding-inline-start', 'padding-inline-end',
    'margin', 'margin-top', 'margin-right', 'margin-bottom', 'margin-left',
    'margin-inline', 'margin-block',
    'width', 'min-width', 'max-width', 'min-height',
}
# Typography, which a heading or text widget now carries.
TYPO_PROPS = {'font-size', 'font-weight', 'line-height', 'letter-spacing',
              'text-transform', 'font-family', 'font'}

PSEUDO = re.compile(r'::?(?:hover|focus|focus-visible|focus-within|active|visited|'
                    r'target|checked|disabled|placeholder|before|after|marker|selection|'
                    r'backdrop|first-line|first-letter|-webkit-[a-z-]+)\b(?:\([^)]*\))?')

def _match_kinds(sel):
    """What this selector lands on across the static pages, as the converter saw it."""
    probe = PSEUDO.sub('', sel).strip()
    if not probe or probe.startswith('@'): return None
    kinds = set()
    for soup in PAGES_SOUP:
        try:
            found = soup.select(probe)
        except Exception:
            return None                      # a selector soupsieve will not parse: leave it be
        for el in found:
            ym = el.get('data-ym')
            kinds.add(KINDS.get(ym, 'unknown') if ym else 'unknown')
    return kinds

_stripped = {'layout': 0, 'typo': 0, 'rules': 0}

def strip_for(sellist, body):
    """Drop from one rule the declarations a native setting now carries."""
    if not PAGES_SOUP: return body
    kinds = set()
    for part in sellist.split(','):
        k = _match_kinds(part)
        if k is None: return body
        kinds |= k
    if not kinds or kinds == {'unknown'}: return body
    # Anything reaching into raw markup keeps the lot: there is no box in there.
    # 'flow' is a line of text with inline children. There is no Elementor control
    # for inline flow, so those rules keep their layout and go on doing the work.
    if kinds & {'raw', 'inside-raw', 'flow', 'unknown'}: return body
    drop = set()
    # Only a container has settings for layout, so only a container's rules give it
    # up. A heading or text widget has no control for display, gap or width, so its
    # layout stays here and keeps working - it is only the type that moves.
    if 'container' in kinds: drop |= LAYOUT_PROPS
    if kinds <= {'heading', 'text'}: drop |= TYPO_PROPS
    if not drop: return body
    keep, n_l, n_t = [], 0, 0
    for decl in body.split(';'):
        name = decl.split(':', 1)[0].strip().lower()
        val = decl.split(':', 1)[1].strip().lower() if ':' in decl else ''
        if name in drop and not (name == 'display' and val == 'none') and '!important' not in val:
            if name in TYPO_PROPS: n_t += 1
            else: n_l += 1
            continue
        keep.append(decl)
    if n_l or n_t:
        _stripped['layout'] += n_l; _stripped['typo'] += n_t; _stripped['rules'] += 1
    return ';'.join(keep)

# ---- 1. strip the global reset -------------------------------------------
# *{margin:0;padding:0;box-sizing:border-box} and friends. Only the bare
# universal/html/body resets go; anything with a class stays.
# Only the universal reset goes. html/body rules carry the page font and the
# responsive base size, so they stay.
DROP = re.compile(r'(?m)^\s*(\*(\s*,\s*\*::?(before|after))*)\s*\{[^}]*\}\s*')
kept, dropped = [], []
pos = 0
out = []
# Dropping it outright leaves one gap: a raw HTML widget (.ykl-raw) holds the
# static page's own markup, with none of Elementor's boxes, so inside one the
# reset is exactly right and its absence shows — a <p> keeps the theme's
# bottom margin, a form control keeps the browser's padding. Put the reset back
# scoped to .ykl-raw. Every rule in this sheet that sets spacing does so through
# a class, and step 2 doubles that class, so those rules still outrank this.
# The same gap opens inside a heading or text widget. Elementor wraps the page's
# own <p> or <h2> in its container, the theme gives that element a bottom margin,
# and the margin escapes the widget box: every one of them came out 14px taller
# than the static page, which had the universal reset to thank. Measured: the
# inner <p> was already right to the pixel, only the box around it was not.
RAW_RESET = ('.ykl-raw,.ykl-raw *,.ykl-raw *::before,.ykl-raw *::after'
             '{margin:0;padding:0;box-sizing:border-box}\n'
             # Elementor 4.4.3 drops the .elementor-widget-container wrapper, so the
             # page's own <p> or <h2> is a direct child of the widget box. That box is
             # a flex item, which makes it a block formatting context, so the child's
             # bottom margin cannot collapse out of it and every text widget came out
             # 12 to 15px taller than the static page. Both shapes are covered.
             # !important on purpose: the design's own spacing for a heading is
             # already carried by the marker-class twin, which lands on the widget
             # box where it belongs. The same rule also matches the tag inside the
             # box, at a higher specificity than this reset, and there it would be
             # counted a second time, inside the box's height.
             '.elementor-widget>p,.elementor-widget>h1,.elementor-widget>h2,'
             '.elementor-widget>h3,.elementor-widget>h4,.elementor-widget>h5,'
             '.elementor-widget>h6,.elementor-widget>ul,.elementor-widget>ol,'
             '.elementor-widget>figure,'
             '.elementor-widget-container>p,.elementor-widget-container>h1,'
             '.elementor-widget-container>h2,.elementor-widget-container>h3,'
             '.elementor-widget-container>h4,.elementor-widget-container>h5,'
             '.elementor-widget-container>h6,.elementor-widget-container>ul,'
             '.elementor-widget-container>ol,.elementor-widget-container>figure'
             '{margin:0!important}\n')
for m in DROP.finditer(css):
    # only drop when it is a top-level rule (not inside a media block)
    out.append(css[pos:m.start()])
    out.append(RAW_RESET)
    dropped.append(' '.join(m.group(0).split())[:70])
    pos = m.end()
out.append(css[pos:])
css = ''.join(out)

# ---- 1b. stash comments ---------------------------------------------------
# A comment can sit between rules and become part of the next selector's text.
# Prose like "JavaScript adds .in." then looks like the first class and gets
# doubled instead of the real selector, silently dropping the rule.
_comments = []
def _stash(m):
    _comments.append(m.group(0))
    return '\x00C%d\x00' % (len(_comments) - 1)
css = re.sub(r'/\*.*?\*/', _stash, css, flags=re.S)

# ---- 1b. hand the layout over to the container settings -------------------
# Walk the sheet and let strip_for() decide, rule by rule, what a native setting
# now carries. Runs on the selectors as the static page wrote them, before the
# doubling, so they can still be matched against the page itself.
def hand_over(src):
    res, i, n, sel_start, stack = [], 0, len(src), 0, []
    while i < n:
        ch = src[i]
        if ch == '{':
            head = src[sel_start:i]
            st = re.sub(r'^(?:\x00C\d+\x00\s*)+', '', head.strip()).strip()
            if st.startswith('@'):
                stack.append(st.split()[0].lower()); res.append(head)
                res.append('{'); i += 1; sel_start = i; continue
            end = src.find('}', i)
            if end < 0: break
            body = src[i + 1:end]
            kf = any(a in ('@keyframes', '@-webkit-keyframes') for a in stack)
            res.append(head); res.append('{')
            res.append(body if kf else strip_for(st, body))
            res.append('}')
            i = end + 1; sel_start = i; continue
        if ch == '}':
            res.append(src[sel_start:i]); res.append('}')
            if stack: stack.pop()
            i += 1; sel_start = i; continue
        i += 1
    res.append(src[sel_start:])
    return ''.join(res)

css = hand_over(css)
print('handed to container settings: %d declarations of layout and %d of type, '
      'across %d rules' % (_stripped['layout'], _stripped['typo'], _stripped['rules']))

# ---- 2. double the first class of every selector -------------------------
FIRST_CLASS = re.compile(r'(?<![\w.#\-])\.(-?[_a-zA-Z][\w\-]*)')

def double_one(sel):
    sel = sel.strip()
    if not sel or sel.startswith('@') or sel.startswith('%'):
        return sel
    # :where()/:is() internals must not be doubled - they carry no specificity
    m = FIRST_CLASS.search(sel)
    if not m:
        return sel
    # skip if it is already doubled right there
    cls = m.group(1)
    after = sel[m.end():]
    if after.startswith('.' + cls) and not re.match(r'\.' + re.escape(cls) + r'[\w\-]', after):
        return sel
    return sel[:m.end()] + '.' + cls + after

def double_selector_list(sellist):
    # split on top-level commas only (commas inside :is(), :not(), etc. stay)
    parts, depth, cur = [], 0, ''
    for ch in sellist:
        if ch in '([': depth += 1
        elif ch in ')]': depth -= 1
        if ch == ',' and depth == 0:
            parts.append(cur); cur = ''
        else:
            cur += ch
    parts.append(cur)
    return ','.join(double_one(p) for p in parts)

# walk the stylesheet, rule by rule, respecting nesting
res, i, n = [], 0, len(css)
sel_start = 0
stack = []          # names of open at-rules
while i < n:
    ch = css[i]
    if ch == '{':
        head = css[sel_start:i]
        stripped = head.strip()
        if stripped.startswith('@'):
            at = stripped.split()[0].lower()
            stack.append(at)
            res.append(head)
        else:
            inside_kf = any(a in ('@keyframes', '@-webkit-keyframes') for a in stack)
            res.append(head if inside_kf else double_selector_list(head))
            stack.append(None)
        res.append('{'); i += 1; sel_start = i; continue
    if ch == '}':
        res.append(css[sel_start:i]); res.append('}')
        if stack: stack.pop()
        i += 1; sel_start = i; continue
    i += 1
res.append(css[sel_start:])
built = ''.join(res)

# ---- 3. teach tag selectors to match the marker classes -------------------
# <b>, <small> and friends cannot survive as Elementor widgets, so the
# converter leaves a .ykl-t-b / .ykl-t-small class in their place. Any rule
# that selects on one of those tags gets a twin selector for the class.
# Elementor renders a widget as h1-h6, p, div or span, and a container as one
# of div/header/footer/main/article/section/aside/nav/a. Every other tag the
# stylesheet selects on is gone in the WordPress build. The converter stamps
# every element with .t-<tag>, so each such selector gets a twin matching that
# class instead. A selector naming two lost tags needs all the combinations, because one
# of them may survive on a page built by hand.
# h1-h6, p and span are in the list too. Elementor does render those tags, but
# it renders them INSIDE the widget: <div class="... t-h2"><h2
# class="elementor-heading-title">. The box our CSS means to style is the
# wrapper, not the inner element, so a rule that sets display, position or
# padding has to reach the wrapper. The reset gives the inner element
# display:contents so there is only ever one box, as on the static page.
TAGS = ('b', 'small', 'strong', 'em', 'i', 'u', 'sup', 'sub', 'mark', 'code',
        'figcaption', 'summary', 'address', 'blockquote', 'dl', 'dt', 'dd',
        'table', 'thead', 'tbody', 'tr', 'th', 'td',
        'textarea', 'input', 'select', 'label', 'button', 'iframe', 'w',
        # A <li> with only text in it becomes a Heading widget, so it loses its tag;
        # one holding a link or an icon stays an <li>. The twin covers the first case.
        'li',
        'p', 'span', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6')
TAG_RE = {t: re.compile(r'(^|[\s>+~(])' + t + r'(?=$|[\s,:.#\[>+~)])') for t in TAGS}

def twins(sel):
    """Every combination of swapping a lost tag for its marker class."""
    out = [sel]
    for t in TAGS:
        if not TAG_RE[t].search(sel):
            continue
        grown = []
        for v in out:
            sw = TAG_RE[t].sub(lambda m: m.group(1) + '.t-' + t, v)
            grown.append(v)
            if sw != v:
                grown.append(sw)
        out = grown
    return out[1:]

# Elementor renders a heading as <div class="... t-h2"><h2 class="elementor-heading-title">,
# so any <b>, <span> or other inline tag the static page had inside that heading ends up a
# GRANDCHILD of the box our classes land on. The reset gives the inner box display:contents,
# which hides it from layout but not from selectors, so a rule that asks for a direct child
# ("li:has(> b)") stops matching. Relax that one step: ask for a descendant instead.
HAS_CHILD = re.compile(r':has\(\s*>\s*('
                       r'b|strong|em|i|u|s|small|span|mark|sup|sub|code|abbr|time|br'
                       r')(?![\w-])')

def reach_through(sel):
    """A twin that reaches past the box Elementor puts around a heading's own text."""
    out = HAS_CHILD.sub(lambda m: ':has(' + m.group(1), sel)
    return [out] if out != sel else []

def widen(sellist):
    parts, extra = [p.strip() for p in sellist.split(',')], []
    for p in parts:
        extra += twins(p)
        extra += reach_through(p)
        for t in twins(p):
            extra += reach_through(t)
    # keep it sane: a selector naming many lost tags would explode
    if len(extra) > 24:
        extra = extra[:24]
    return ','.join(parts + extra) if extra else sellist

res2, i, n, sel_start = [], 0, len(built), 0
stack = []
while i < n:
    ch = built[i]
    if ch == '{':
        head = built[sel_start:i]
        st = re.sub(r'^(?:\x00C\d+\x00\s*)+', '', head.strip()).strip()
        if st.startswith('@'):
            stack.append(st.split()[0].lower()); res2.append(head)
        else:
            kf = any(a in ('@keyframes', '@-webkit-keyframes') for a in stack)
            stack.append(None); res2.append(head if kf else widen(head))
        res2.append('{'); i += 1; sel_start = i; continue
    if ch == '}':
        res2.append(built[sel_start:i]); res2.append('}')
        if stack: stack.pop()
        i += 1; sel_start = i; continue
    i += 1
res2.append(built[sel_start:])
built = ''.join(res2)

# ---- 4. lift the whole sheet above Elementor -----------------------------
# Doubling a class gives (0,2,0). Elementor ships rules like
# ".elementor.elementor .e-con > .elementor-widget" at (0,4,0), which beat it
# and reinstated max-width:100% on anything we had capped. Prefixing every
# selector with html:not(#_) adds (1,0,1) to all of them at once, so Elementor
# can never win and our own cascade order is left exactly as it was.
SCOPE = 'html:not(#_)'

def scope_one(sel):
    sel = sel.strip()
    if not sel or sel.startswith('@'):
        return sel
    # A comment stashed between two rules rides on the front of the next
    # selector. Prefixing in front of it would push the scope outside the
    # real selector: "html:not(#_) /*c*/ :root" reads as a DESCENDANT :root,
    # which matches nothing and would take every custom property with it.
    lead = ''
    while True:
        m = re.match(r'^(\x00C\d+\x00\s*)', sel)
        if not m:
            break
        lead += m.group(1)
        sel = sel[m.end():]
    if not sel or sel.startswith('@'):
        return lead + sel
    low = sel.lower()
    if low.startswith('html') or low.startswith(':root'):
        # keep it rooted: html{...} -> html:not(#_){...}
        # :root is html, so cap it in place rather than nesting under it
        if low.startswith(':root'):
            return lead + ':root:not(#_)' + sel[5:]
        for i, ch in enumerate(sel):
            if ch in ' >+~,:[.#' and i > 0:
                return lead + sel[:i] + ':not(#_)' + sel[i:]
        return lead + sel + ':not(#_)'
    return lead + SCOPE + ' ' + sel

def scope_list(sellist):
    parts, depth, cur = [], 0, ''
    for ch in sellist:
        if ch in '([': depth += 1
        elif ch in ')]': depth -= 1
        if ch == ',' and depth == 0:
            parts.append(cur); cur = ''
        else:
            cur += ch
    parts.append(cur)
    return ','.join(scope_one(p) for p in parts)

def scope_sheet(src):
    res3, i, n, sel_start = [], 0, len(src), 0
    stack = []
    while i < n:
        ch = src[i]
        if ch == '{':
            head = src[sel_start:i]
            # A comment stashed between rules rides on the front of the next
            # head, so test what follows it: otherwise an @media preceded by a
            # comment is read as a selector and prefixed, which voids the whole
            # block and silently drops every rule inside it.
            st = re.sub(r'^(?:\x00C\d+\x00\s*)+', '', head.strip()).strip()
            if st.startswith('@'):
                stack.append(st.split()[0].lower()); res3.append(head)
            else:
                kf = any(a in ('@keyframes', '@-webkit-keyframes') for a in stack)
                stack.append(None); res3.append(head if kf else scope_list(head))
            res3.append('{'); i += 1; sel_start = i; continue
        if ch == '}':
            res3.append(src[sel_start:i]); res3.append('}')
            if stack: stack.pop()
            i += 1; sel_start = i; continue
        i += 1
    res3.append(src[sel_start:])
    return ''.join(res3)

built = scope_sheet(built)

built = re.sub(r'\x00C(\d+)\x00', lambda m: _comments[int(m.group(1))], built)

io.open(OUT, 'w', encoding='utf-8').write(built)

# The converter's inline-style classes need the same lift, or Elementor's
# (0,4,0) rules beat them too. Build the single file the staging site gets.
INL = os.path.join(HERE, 'inline-styles.css')
if os.path.exists(INL):
    inl = io.open(INL, encoding='utf-8').read()
    ic = []
    inl = re.sub(r'/\*.*?\*/', lambda m: (ic.append(m.group(0)), '\x00C%d\x00' % (len(ic) - 1))[1], inl, flags=re.S)
    inl = scope_sheet(inl)
    inl = re.sub(r'\x00C(\d+)\x00', lambda m: ic[int(m.group(1))], inl)
    fsp = os.path.join(HERE, 'widget-font-size.css')
    fs = io.open(fsp, encoding='utf-8').read() if os.path.exists(fsp) else ''
    io.open(os.path.join(HERE, 'wp-site.css'), 'w', encoding='utf-8').write(
        built + '\n' + inl + '\n' + fs)
    print('wp/wp-site.css:', len(built) + len(inl) + len(fs) + 2, 'bytes')

# ---- report ---------------------------------------------------------------
print('dropped reset rules:')
for d in dropped: print('   ', d)
print('braces balanced:', built.count('{') == built.count('}'), built.count('{'), 'rules')
print('bytes:', len(built))
# ---- sanity: the scope step must not touch at-rules or :root -------------
bad_at = re.findall(r'html:not\(#_\)\s*@', built)
src_media = len(re.findall(r'@media', css_src_for_check))
out_media = len(re.findall(r'@media', built))
problems = []
if bad_at:
    problems.append('%d at-rules got the scope prefix (the whole block is void)' % len(bad_at))
if src_media != out_media:
    problems.append('@media count %d -> %d' % (src_media, out_media))
if re.search(r'html:not\(#_\)\s+:root', built):
    problems.append(':root turned into a descendant selector (all custom properties lost)')
if built.count('{') != built.count('}'):
    problems.append('unbalanced braces')
print('checks:', 'OK' if not problems else 'FAILED')
for pr in problems:
    print('   !!', pr)
if problems:
    sys.exit(1)
