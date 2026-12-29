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
RAW_RESET = ('.ykl-raw,.ykl-raw *,.ykl-raw *::before,.ykl-raw *::after'
             '{margin:0;padding:0;box-sizing:border-box}\n')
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

# The converter's inline-style classes need MORE than the same lift. On the
# static page these were style="..." attributes, which beat every rule in a
# stylesheet. Turned into a class and doubled like the rest, .ys46.ys46 is
# (1,2,0) - and it lost to the design's own .abox.abox ul at (1,2,1), so a
# sidebar list came out 8px short on every page that has one. The widest real
# selector in the sheet carries four classes, so five wins outright without
# reaching for !important, which would also beat the design's !important rules
# and an inline style does not do that.
INLINE_LIFT = 5
INL = os.path.join(HERE, 'inline-styles.css')
if os.path.exists(INL):
    inl = io.open(INL, encoding='utf-8').read()
    ic = []
    inl = re.sub(r'/\*.*?\*/', lambda m: (ic.append(m.group(0)), '\x00C%d\x00' % (len(ic) - 1))[1], inl, flags=re.S)
    inl = scope_sheet(inl)
    inl = re.sub(r'(\.ys\d+)\1', lambda m: m.group(1) * INLINE_LIFT, inl)
    inl = re.sub(r'\x00C(\d+)\x00', lambda m: ic[int(m.group(1))], inl)
    io.open(os.path.join(HERE, 'wp-site.css'), 'w', encoding='utf-8').write(built + '\n' + inl)
    print('wp/wp-site.css:', len(built) + 1 + len(inl), 'bytes')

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
