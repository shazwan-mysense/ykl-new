# -*- coding: utf-8 -*-
"""Rebuild 2-copy-text: every word of each page, in page order, header/footer stripped."""
import re, io, os, html as H
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT  = os.path.join(ROOT, "elementor-guide", "2-copy-text")

GROUPS = [
 ("1 Home",                 ["index.html"]),
 ("2 Mac Repair (services)",["services.html"]),
 ("3 Devices",              ["devices.html"]),
 ("4 About Us",             ["about.html"]),
 ("5 Contact",              ["contact.html"]),
 ("6 Blog list",            ["blog.html"]),
 ("7 Service pages",        ["mac-screen-repair.html","mac-battery-replacement.html",
   "mac-logicboard-repair.html","mac-water-damage-repair.html","mac-keyboard-trackpad-repair.html",
   "mac-ssd-ram-upgrade.html","mac-speaker-audio-repair.html","mac-charging-port-repair.html",
   "mac-touch-bar-repair.html","mac-touch-id-repair.html","ipad-iphone-repair.html",
   "apple-studio-display-repair.html","apple-watch-repair.html"]),
 ("8 Device pages",         ["imac-repair.html","ipad-repair.html","iphone-repair.html",
   "macbook-neo-repair.html"]),
 ("9 Area pages",           ["apple-repair-petaling-jaya.html","apple-repair-bangsar-south.html",
   "apple-repair-mont-kiara.html","apple-repair-kuala-lumpur.html","apple-repair-publika.html",
   "apple-repair-ampang.html"]),
 ("10 Blog articles",       ["blog-professional-mac-repair.html","blog-mac-battery-health.html",
   "blog-water-damage-first-hour.html"]),
]

class Walk(HTMLParser):
    SKIP = {"script","style","noscript","svg","path","head","header","footer","nav"}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out=[]; self.skip=0; self.tag=None; self.buf=""; self.href=None
    def handle_starttag(self, t, attrs):
        a=dict(attrs)
        if t in self.SKIP: self.skip+=1; return
        if self.skip: return
        if t in ("h1","h2","h3","h4","h5","p","li","a","button","summary","td","th","figcaption"):
            self.flush(); self.tag=t; self.href=a.get("href")
        if t=="br": self.buf+=" "
    def handle_endtag(self, t):
        if t in self.SKIP:
            self.skip=max(0,self.skip-1); return
        if self.skip: return
        if t==self.tag: self.flush()
    def handle_data(self, d):
        if self.skip: return
        self.buf += d
    def flush(self):
        txt = re.sub(r'\s+',' ', self.buf).strip()
        self.buf=""
        if not txt: self.tag=None; return
        t=self.tag; self.tag=None
        if   t=="h1": self.out.append(("h1",txt,None))
        elif t=="h2": self.out.append(("h2",txt,None))
        elif t in ("h3","h4","h5","summary"): self.out.append(("h3",txt,None))
        elif t=="li": self.out.append(("li",txt,None))
        elif t in ("a","button"): self.out.append(("btn",txt,self.href))
        elif t in ("td","th"): self.out.append(("cell",txt,None))
        else: self.out.append(("p",txt,None))

def meta(src, name, prop=False):
    k = 'property' if prop else 'name'
    m = re.search(rf'<meta\s+{k}=["\']{name}["\']\s+content=["\'](.*?)["\']', src, re.S|re.I) or \
        re.search(rf'<meta\s+content=["\'](.*?)["\']\s+{k}=["\']{name}["\']', src, re.S|re.I)
    return H.unescape(m.group(1)).strip() if m else ""

def render(page):
    src = io.open(os.path.join(ROOT,page), encoding='utf-8').read()
    title = re.search(r'<title>(.*?)</title>', src, re.S)
    body  = src[src.index('<body'):]
    w = Walk(); w.feed(body)
    L = [f"## {page}", ""]
    L += [f"**Search title:** {H.unescape(title.group(1)).strip() if title else ''}", ""]
    d = meta(src,'description')
    if d: L += [f"**Search description:** {d}", ""]
    L += ["---",""]
    cells=[]
    for kind, txt, href in w.out:
        if kind=="cell": cells.append(txt); continue
        if cells: L.append("| " + " | ".join(cells) + " |"); cells=[]
        if   kind=="h1":  L += ["", f"# {txt}", ""]
        elif kind=="h2":  L += ["", f"## {txt}", ""]
        elif kind=="h3":  L += ["", f"### {txt}", ""]
        elif kind=="li":  L.append(f"- {txt}")
        elif kind=="btn":
            link = f"  →  `{href}`" if href and not href.startswith('#') else ""
            L.append(f"- **Button / link:** {txt}{link}")
        else: L += ["", txt]
    if cells: L.append("| " + " | ".join(cells) + " |")
    return "\n".join(L)

os.makedirs(OUT, exist_ok=True)
for old in os.listdir(OUT):
    if old.endswith('.md') and old != 'Header and footer.md': os.remove(os.path.join(OUT,old))
for name, pages in GROUPS:
    parts = [f"# {name}", "",
             "Every word on these pages, in the order they appear. Copy straight down.",
             "The header and footer are not repeated here — they are in "
             "`Header and footer.md` and you build them once.", ""]
    for pg in pages:
        if os.path.exists(os.path.join(ROOT,pg)):
            parts += [render(pg), "", "---", ""]
    io.open(os.path.join(OUT, name + ".md"), "w", encoding="utf-8").write("\n".join(parts))
    print(f"  {name+'.md':34s} {os.path.getsize(os.path.join(OUT,name+'.md'))//1024:4d} KB  ({len(pages)} page{'s' if len(pages)>1 else ''})")
