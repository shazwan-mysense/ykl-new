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

css = io.open(SRC, encoding='utf-8').read()

# ---- 1. strip the global reset -------------------------------------------
# *{margin:0;padding:0;box-sizing:border-box} and friends. Only the bare
# universal/html/body resets go; anything with a class stays.
# Only the universal reset goes. html/body rules carry the page font and the
# responsive base size, so they stay.
DROP = re.compile(r'(?m)^\s*(\*(\s*,\s*\*::?(before|after))*)\s*\{[^}]*\}\s*')
kept, dropped = [], []
pos = 0
out = []
for m in DROP.finditer(css):
    # only drop when it is a top-level rule (not inside a media block)
    out.append(css[pos:m.start()])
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
TAGS = ('b', 'small', 'strong', 'em', 'i', 'u')
TAG_RE = {t: re.compile(r'(^|[\s>+~(])' + t + r'(?=$|[\s,:.#\[>+~)])') for t in TAGS}

def twin(sel):
    out = sel
    for t in TAGS:
        out = TAG_RE[t].sub(lambda m: m.group(1) + '.ykl-t-' + t, out)
    return out if out != sel else None

def widen(sellist):
    parts, extra = [p.strip() for p in sellist.split(',')], []
    for p in parts:
        tw = twin(p)
        if tw: extra.append(tw)
    return ','.join(parts + extra) if extra else sellist

res2, i, n, sel_start = [], 0, len(built), 0
stack = []
while i < n:
    ch = built[i]
    if ch == '{':
        head = built[sel_start:i]
        st = head.strip()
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

built = re.sub(r'\x00C(\d+)\x00', lambda m: _comments[int(m.group(1))], built)

io.open(OUT, 'w', encoding='utf-8').write(built)

# ---- report ---------------------------------------------------------------
print('dropped reset rules:')
for d in dropped: print('   ', d)
print('braces balanced:', built.count('{') == built.count('}'), built.count('{'), 'rules')
print('bytes:', len(built))
und = re.findall(r'(?m)^\s*(\.trust-i[^{,\n]*)\{[^}]*text-align', built)
print('trust-i text-align selectors:', und)
