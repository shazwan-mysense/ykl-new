# -*- coding: utf-8 -*-
"""Builds the YKL Mac Fix Elementor build guide (HTML -> PDF).
   python3 guide.py           writes ../guide.html
   then headless Chrome --print-to-pdf makes the PDF."""
import io, os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
G    = os.path.join(HERE, "..")

N = [0]
def step(title, *body):
    N[0] += 1
    b = "".join(body)
    return f'<div class="st"><div class="sn">{N[0]}</div><div class="sb"><h4>{html.escape(title)}</h4>{b}</div></div>'
def p(t):    return f"<p>{t}</p>"
def ul(*xs): return "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
def note(t): return f'<div class="note">{t}</div>'
def shot(name, cap):
    import base64, os
    fp = os.path.join(G, "guide-build", "shots", name + ".png")
    if not os.path.exists(fp): return ""
    b64 = base64.b64encode(open(fp,'rb').read()).decode()
    return (f'<figure><img src="data:image/png;base64,{b64}" alt="">' 
            f'<figcaption>{cap}</figcaption></figure>')
def warn(t): return f'<div class="warn">{t}</div>'
def part(n, t, lead=""):
    return f'<section class="part"><div class="pt"><span>Part {n}</span><h2>{html.escape(t)}</h2></div>{p(lead) if lead else ""}'
def tbl(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'
def path(*xs): return " <b>&rsaquo;</b> ".join(f"<kbd>{x}</kbd>" for x in xs)

SERVICE_PAGES = [
 ("mac-screen-repair","Mac and iPad screen replacement"),
 ("mac-battery-replacement","MacBook battery replacement"),
 ("mac-logicboard-repair","MacBook logic board repair"),
 ("mac-water-damage-repair","MacBook water damage repair"),
 ("mac-keyboard-trackpad-repair","MacBook keyboard and trackpad replacement"),
 ("mac-ssd-ram-upgrade","MacBook SSD and RAM upgrade"),
 ("mac-speaker-audio-repair","MacBook speaker replacement"),
 ("mac-charging-port-repair","MacBook charging port repair"),
 ("mac-touch-bar-repair","MacBook Touch Bar replacement"),
 ("mac-touch-id-repair","MacBook Touch ID repair"),
 ("ipad-iphone-repair","iPad and iPhone repair"),
 ("apple-studio-display-repair","Apple Studio Display repair"),
 ("apple-watch-repair","Apple Watch repair"),
]
AREA_PAGES = [("apple-repair-petaling-jaya","Petaling Jaya"),("apple-repair-bangsar-south","Bangsar South"),
 ("apple-repair-mont-kiara","Mont Kiara"),("apple-repair-kuala-lumpur","Kuala Lumpur"),
 ("apple-repair-publika","Publika"),("apple-repair-ampang","Ampang")]
DEVICE_PAGES = [("imac-repair","iMac repair"),("ipad-repair","iPad repair"),
 ("iphone-repair","iPhone repair"),("macbook-neo-repair","MacBook Neo repair")]
BLOG_PAGES = [("blog-professional-mac-repair","Why a specialist Mac repair shop"),
 ("blog-mac-battery-health","MacBook battery health"),
 ("blog-water-damage-first-hour","Water damage: the first hour")]

# =====================================================================  PARTS
BODY = []

BODY.append(part(1, "Set the site up",
  "Everything here is done once. Do it in order: the later parts assume the colours, "
  "fonts and CSS from this part are already in."))
BODY.append(step("Check what you have been given",
  p("Open the folder that came with this guide. Four things are in it:"),
  tbl(["Folder","What it is","Used in"],
      [["<code>1-upload-images</code>","84 pictures. Upload all of them and keep the file names exactly as they are.","Step 4"],
       ["<code>2-copy-text</code>","Every word on the site, one file per page, in the order you build them. Search titles and descriptions are at the top of each page's part.","Parts 4 to 6"],
       ["<code>3-code/</code>","The look of the site as CSS, plus one small script for the rotating headline.","Steps 6 and 15"],
       ["<code>Reference</code>","The finished site. Open it beside you while you build.","Throughout"]]),
  note("The finished site is live at <b>shazwan-mysense.github.io/ykl-new</b>. Keep it open in a "
       "second tab the whole time. If anything in this guide is unclear, that page is the answer.")))
BODY.append(step("Install the plugins",
  p("Go to " + path("Plugins","Add New Plugin") + " and install these, then activate each one:"),
  ul("<b>Elementor</b> (free)","<b>Elementor Pro</b> — needed for the Header, Footer and Popup templates",
     "<b>Rank Math SEO</b> — for the search titles and descriptions in Part 7"),
  warn("Do not install any other page builder, and do not install an extra CSS or animation plugin. "
       "Everything this site needs is in the CSS file you paste in Step 6.")))
BODY.append(step("Set the theme to a blank one",
  p("Go to " + path("Appearance","Themes") + " and use <b>Hello Elementor</b>. "
    "If it is not there, add it from " + path("Appearance","Themes","Add New") + "."),
  p("Then " + path("Appearance","Customize","Hello Theme Settings") + " and switch <b>off</b> the theme header and the theme footer. "
    "You are building both yourself in Part 2.")))
BODY.append(step("Upload the pictures",
  p("Go to " + path("Media","Add New Media File") + ", drag in <b>everything</b> from <code>1-upload-images</code>, and wait for all 84 to finish."),
  warn("Do not rename the files and do not let WordPress rename them. If a file uploads as "
       "<code>ykl-work-1-1.jpg</code> instead of <code>ykl-work-1.jpg</code>, delete it, empty the media trash, "
       "and upload it again. The guide calls every picture by its exact name.")))
BODY.append(step("Set the colours and the fonts",
  p("Open any page with Elementor, then " + path("hamburger menu","Site Settings") + "."),
  p("<b>Global Colors</b> — set these four and delete the rest:"),
  tbl(["Name","Value","Used for"],
      [["Primary","<code>#0171FD</code>","links, the blue in headings, the Book a Repair button"],
       ["Secondary","<code>#101828</code>","all body headings and dark panels"],
       ["Text","<code>#475467</code>","paragraphs"],
       ["Accent","<code>#01BA47</code>","the green WhatsApp buttons"]]),
  p("<b>Global Fonts</b> — the site uses two Google fonts:"),
  tbl(["Name","Font","Weights"],
      [["Primary","Inter","400, 500, 600, 700, 800"],
       ["Secondary","Inter","400, 500, 600"],
       ["Text","Inter","400, 500"],
       ["Accent","Caveat","500, 600, 700"]]),
  note("Caveat is the handwriting used for the small notes beside photos, for example "
       "<i>two service centres, one standard</i> on the About page. It is only used there.")))
BODY.append(step("Paste in the site CSS",
  p("Still in Site Settings, open <b>Custom CSS</b>. Open <code>3-code/site-css.css</code> in a plain text editor, "
    "select all, copy, and paste the whole thing in. Click <b>Update</b>."),
  warn("Every class in that file is written twice on purpose, like <code>.svc.svc</code>. That is what makes it "
       "beat Elementor's own styling. Do not tidy it up, and do not reformat the file."),
  note("<b>About the fade-in animations.</b> On the reference site the sections slide up as you scroll. "
       "That is driven by the site's own JavaScript, which is not part of this build. The CSS is written so "
       "everything is simply visible without it, so nothing disappears. If you want the movement back, use "
       "Elementor's own <b>Motion Effects &rsaquo; Entrance Animation</b> on the containers - Fade In Up, "
       "duration Normal. Do not add an animation plugin."),
  p("This is the step that does most of the work. From here on, when the guide tells you to put a "
    "<b>CSS Class</b> on a container, that class is what pulls the design in. Get the class wrong and the "
    "section will look like plain Elementor.")))
BODY.append(step("Set the layout width",
  p(path("Site Settings","Layout") + " and set:"),
  ul("<b>Content Width</b> — <code>1240</code> px",
     "<b>Widgets Space</b> — <code>0</code>",
     "<b>Page Layout</b> — Full Width"),
  p("The CSS handles the real widths. This just stops Elementor fighting it.")))
BODY.append("</section>")

# ---------------------------------------------------------------- Part 2
BODY.append(part(2, "The header and the footer",
  "Two Elementor Pro templates. Build them once and every page on the site gets them."))
BODY.append(step("Make the header template",
  p(path("Templates","Theme Builder","Header") + " &rarr; <b>Add New Header</b>. Name it <code>Site header</code>, "
    "close the library popup, and start from a blank canvas."),
  p("Build it as one container, CSS Class <code>hdr</code>, holding one inner container with CSS Class <code>wrap</code>. "
    "Inside <code>wrap</code>, three things side by side:"),
  tbl(["Part","Widget","Settings"],
      [["Logo","Site Logo","Link to Home. Width 132px. Add the small line under it as a Text Editor with CSS Class <code>brand-row</code> — the words are in <code>Header and footer.md</code>."],
       ["Menu","Nav Menu","The menu you make in Step 33. Layout Horizontal, Pointer None, Submenu Indicator None."],
       ["Buttons","Button &times;2","First: <i>WhatsApp us</i>, CSS Class <code>btn btn--wa</code>, link <code>https://wa.me/60374959092</code>, opens in a new tab. Second: <i>Book a Repair</i>, CSS Class <code>btn</code>, link to Contact."]]),
  p("Set the whole thing to show on <b>Entire Site</b> when you publish."),
  note("The top strip above the logo — <i>Free diagnosis, no fix no charge</i> and the phone number — is a "
       "separate container above <code>hdr</code>, CSS Class <code>utility</code>. Its words are in the copy file.")))
BODY.append(step("Add the Mac Repair dropdown",
  p("The Mac Repair item in the menu opens a wide panel, not a normal dropdown. In the Nav Menu widget "
    "that is a <b>Mega Menu</b> item, so build its contents as a saved section:"),
  p(path("Templates","Saved Templates","Add New","Section") + ", name it <code>Mega menu</code>."),
  p("One container, CSS Class <code>mega-grid</code>, with six columns inside, each CSS Class <code>mega-col</code>. "
    "Column headings use CSS Class <code>mega-top</code>, the link lists use <code>mega-list</code>. "
    "The Mac Repair column has twelve links, so give that one container the extra class "
    "<code>mega-col--split</code> and it will run in two columns by itself."),
  p("All the link names and where each one goes are in <code>Header and footer.md</code>.")))
BODY.append(step("Make the footer template",
  p(path("Templates","Theme Builder","Footer") + " &rarr; <b>Add New Footer</b>. Name it <code>Site footer</code>."),
  shot("footer","The footer. The branch phone numbers are <code>tel:</code> links."),
  p("One container, CSS Class <code>ft</code>, inner container CSS Class <code>wrap</code>. Inside that, "
    "a first block with the logo and the one-line description, then four link columns:"),
  tbl(["Column","Heading","Contents"],
      [["1","Repairs","Four service links"],["2","Company","About, Devices, Blog, Contact"],
       ["3","Areas we cover","The six area pages"],
       ["4","Branches","Two blocks, each CSS Class <code>ft-branch</code>: the branch name in bold, the phone number under it as a <code>tel:</code> link"]]),
  p("Under the columns, one more container CSS Class <code>ft-base</code> with the copyright line on the left "
    "and the small Apple disclaimer on the right. Both are in the copy file."),
  p("Publish and set the display condition to <b>Entire Site</b>.")))
BODY.append("</section>")

# ---------------------------------------------------------------- Part 3
BODY.append(part(3, "Two blocks you build once and reuse",
  "These two appear at the bottom of almost every page. Save them now and you place them with two clicks "
  "for the rest of the build, instead of rebuilding them 30 times."))
BODY.append(step("Build the five steps block",
  p(path("Templates","Saved Templates","Add New","Section") + ", name it <code>5 easy steps</code>."),
  p("One container CSS Class <code>sec</code>, inner container CSS Class <code>wrap</code>. Inside:"),
  shot("proc","Five columns. The connecting line is drawn by the CSS."),
  ul("A Heading, <i>5 easy steps to get your device fixed</i>, CSS Class <code>h2</code>",
     "A Text Editor under it with the lead line, CSS Class <code>lead</code>",
     "A container CSS Class <code>proc</code> holding <b>five</b> equal columns, each CSS Class <code>proc-i</code>"),
  p("Each of the five columns holds an Icon widget (CSS Class <code>proc-ic</code>), a Heading, and a Text Editor. "
    "The thin blue line that joins them is drawn by the CSS — you do not build it."),
  p("The five headings and their text are in <code>1 Home.md</code>."),
  note("Set the container CSS Class to exactly <code>proc</code> with five children. If you use four or six "
       "columns the connecting line will not line up, because the CSS spaces it for five.")))
BODY.append(step("Build the closing call-to-action block",
  p("Another saved section, name it <code>Closing CTA</code>."),
  shot("cta","The closing CTA, used at the bottom of every page."),
  p("One container CSS Class <code>cta</code>, holding a Heading (<i>Send us a photo. Get a price today.</i>), "
    "a Text Editor, and two Buttons: <i>WhatsApp us</i> with CSS Class <code>btn btn--wa</code> and "
    "<i>Book a repair</i> with CSS Class <code>btn btn--ghost</code>."),
  p("The dark background and the rounded corners come from the CSS.")))
BODY.append("</section>")

# ---------------------------------------------------------------- Part 4
BODY.append(part(4, "The home page",
  "The only page on the site with its own shape. Everything else reuses one of the four layouts in Part 5."))
BODY.append(step("Make the page",
  p(path("Pages","Add New Page") + ", title <code>Home</code>, template <b>Elementor Full Width</b>, then Edit with Elementor. "
    "When it is finished, set it as the front page under " + path("Settings","Reading") + ".")))
BODY.append(step("Hero",
  shot("hero","The finished hero. The blue words are a span with CSS Class <code>grad</code>."),
  p("Container CSS Class <code>hero hero--air</code>. Inside, in this order:"),
  ul("Text Editor, CSS Class <code>eyebrow</code> — <i>Based in Petaling Jaya</i>",
     "Heading H1, CSS Class <code>h1</code>. See step 15 — the blue words rotate, so this one is not a plain heading",
     "Text Editor, CSS Class <code>lead</code>",
     "A container CSS Class <code>hero-cta</code> with the two buttons",
     "A container CSS Class <code>trust</code> with the four small claims across the bottom"),
  p("Then the product photo below, CSS Class <code>hero-shot</code>."),
  warn("The H1 must stay one H1. Do not add a second one anywhere on this page.")))
BODY.append(step("The rotating words in the headline",
  p("The blue part of the homepage H1 cycles through four phrases every three seconds: "
    "<i>Real Expertise.</i>, <i>Same-Day Speed.</i>, <i>3-Year Warranty.</i>, <i>Board-Level Skill.</i> "
    "No Elementor widget does this, so it is built as markup plus one small script."),
  p("<b>1.</b> Set the Heading widget's HTML Tag to H1, then switch its text field to the code view and put in exactly:"),
  p('<code>Mac Repair Backed by&lt;br&gt;&lt;span class="grad-text rotator"&gt;&lt;span class="word" '
    'data-rotate=\'["Real Expertise.","Same-Day Speed.","3-Year Warranty.","Board-Level Skill."]\'&gt;'
    'Real Expertise.&lt;/span&gt;&lt;/span&gt;</code>'),
  p("<b>2.</b> Open " + path("Elementor","Custom Code","Add New Code") + ", name it <code>Hero rotator</code>, "
    "set Location to <b>Body - End</b>, and paste in <code>3-code/hero-rotator.js</code>. "
    "Publish it with the condition <b>Entire Site</b>."),
  p("<b>3.</b> Load the homepage and watch it for ten seconds. The words should change four times and come back round."),
  warn("If the words sit still, the script did not load or the markup is wrong. Check in this order: the inner "
       "span has class <code>word</code>; the <code>data-rotate</code> value is wrapped in single quotes, because "
       "the phrases themselves use double quotes; the Custom Code entry is published and set to Entire Site."),
  note("The animation is switched off for anyone who has turned on reduce motion in their system settings. "
       "That is deliberate - leave that part of the script alone.")))

BODY.append(step("What we fix",
  shot("svc","Six blocks in one <code>svc</code> container. The hairlines between them are the gap, not borders."),
  p("Container CSS Class <code>sec sec--band</code>, inner <code>wrap</code>. A Heading and lead, then a container "
    "CSS Class <code>svc</code> holding <b>six</b> link blocks."),
  p("Each block is a container with CSS Class <code>svc-i</code>: an Icon, a Heading, a Text Editor, and a link. "
    "The thin dividing lines between them are a 1px gap in the CSS, not borders you draw.")))
BODY.append(step("Devices we repair",
  p("Container CSS Class <code>dev-row</code> with eight small blocks, each CSS Class <code>dev</code>: "
    "a picture (CSS Class <code>dev-ph</code>), the device name, and a one-line description. "
    "Each one links to its anchor on the Devices page, for example <code>/devices/#imac</code>.")))
BODY.append(step("Why choose YKL Mac Fix",
  shot("why","Six rows on the left, the tagline panel on the right."),
  p("Container CSS Class <code>why-split</code>, two columns."),
  ul("Left: Heading, lead, then six rows each CSS Class <code>rows-i</code> — an icon, a bold line, a sentence",
     "Right: container CSS Class <code>why-art</code> holding the tagline panel"),
  p("The tagline panel is a container CSS Class <code>tagline</code> with one Heading inside, CSS Class "
    "<code>tagline-t</code>, reading <i>WE FIX,</i> then <i>YOU RELAX.</i> on a second line. Wrap the second "
    "line in <code>&lt;em&gt;</code> and the CSS turns it pale blue. Under it a Text Editor, CSS Class "
    "<code>tagline-s</code>."),
  note("Under the panel sits the handwritten note <i>on every bench, both branches</i> — a Text Editor with "
       "CSS Class <code>script why-script</code>, using the Caveat font.")))
BODY.append(step("Numbers, socials, reviews and FAQ",
  shot("statrow","Four counters and the social row under them."), shot("revs","The reviews. These are real Google reviews - do not reword them."),
  ul("Container CSS Class <code>statrow</code> — four Counter widgets. Set them to <b>1300</b>, <b>13341</b>, <b>2</b> and <b>3</b>, each with its label underneath",
     "Container CSS Class <code>socialrow</code> — five links: Facebook, Instagram, TikTok, YouTube, Threads, all <code>@yklmacfix</code>",
     "The reviews block, CSS Class <code>revs</code>",
     "An FAQ container CSS Class <code>faq</code>, built from Elementor Toggle widgets, one per question"),
  p("Finish the page with the two saved sections from Part 3: <b>5 easy steps</b>, then <b>Closing CTA</b>.")))
BODY.append("</section>")

# ---------------------------------------------------------------- Part 5
BODY.append(part(5, "The four layouts that cover 26 pages",
  "Build each layout once as a real page, check it, then duplicate it and swap the words. "
  "This is where the time is saved: 26 of the 32 pages are one of these four."))

BODY.append(step("Layout A — a service page (13 pages)",
  shot("phero","The page hero every inside page uses."), shot("sym","The symptom chips."), shot("prose_aside","The article and the three sidebar boxes."), shot("faq","The FAQ block."),
  p("Build <b>Mac and iPad screen replacement</b> first and get it right. The other twelve are the same shape."),
  tbl(["Order","Container CSS Class","What goes in it"],
   [["1","<code>phero</code>","Breadcrumb, H1, lead, two buttons, and the photo on the right"],
    ["2","<code>sym</code>","A row of pill-shaped chips, one per symptom. Each is a Text Editor with CSS Class <code>chip</code>"],
    ["3","<code>rich</code>","Two columns: the article on the left, CSS Class <code>prose</code>, and the sidebar on the right, CSS Class <code>aside</code>"],
    ["4","<code>faq</code>","Toggle widgets, one per question"],
    ["5","—","The saved <b>5 easy steps</b> section"],
    ["6","—","The saved <b>Closing CTA</b> section"]]),
  p("The sidebar has three boxes, each CSS Class <code>abox</code>: a dark <i>Free diagnosis, then a price</i> box "
    "(add <code>abox--dark</code>), a <i>What is included</i> list, and an <i>Other repairs</i> link list. "
    "It is the same on all twelve pages, so build it once here and copy it over."),
  p("<b>The thirteen pages:</b>"),
  tbl(["Page title","URL"], [[t, f"/{s}/"] for s,t in SERVICE_PAGES]),
  note("Two of these have one extra block. <b>MacBook battery replacement</b> and <b>iPhone repair</b> each carry a "
       "before-and-after pair — see Step 30.")))

BODY.append(step("Layout B — an area page (6 pages)",
  p("Same as Layout A but with no symptom chips, and a block of service cards instead:"),
  tbl(["Order","Container CSS Class","What goes in it"],
   [["1","<code>phero</code>","Breadcrumb, H1, lead, buttons"],
    ["2","<code>rich</code>","Article plus the same sidebar"],
    ["3","<code>tiles</code>","Three service cards, each a container CSS Class <code>tile</code>"],
    ["4","<code>faq</code>","Toggles"],
    ["5","—","Closing CTA. These pages do <b>not</b> get the five steps block."]]),
  p("<b>The six pages:</b>"),
  tbl(["Area","URL"], [[t, f"/{s}/"] for s,t in AREA_PAGES]),
  warn("Only Petaling Jaya is a walk-in branch. The other five say plainly that there is no shopfront and "
       "point the reader at the PJ workshop or the free pickup. Do not reword that — it is deliberate.")))

BODY.append(step("Layout C — a device page (4 pages)",
  tbl(["Order","Container CSS Class","What goes in it"],
   [["1","<code>phero</code>","Breadcrumb, H1, lead, buttons, photo"],
    ["2","<code>rich</code>","Article plus sidebar"],
    ["3","<code>mtable</code>","The model support table — see Step 29"],
    ["4","—","5 easy steps, then Closing CTA"]]),
  tbl(["Page","URL"], [[t, f"/{s}/"] for s,t in DEVICE_PAGES])))

BODY.append(step("Layout D — a blog article (3 pages)",
  p("The simplest one: <code>phero</code>, then <code>rich</code> with the article and sidebar, then the Closing CTA."),
  tbl(["Article","URL"], [[t, f"/{s}/"] for s,t in BLOG_PAGES])))

BODY.append(step("Duplicating a layout",
  p("Once a layout is finished and checked, do not build the next one from scratch:"),
  ul("Go to " + path("Pages") + ", hover the finished page, click <b>Duplicate</b>",
     "Rename it and fix the URL slug",
     "Open it with Elementor and replace the words from the copy file",
     "Change the hero photo",
     "Set the search title and description (Part 7)"),
  note("Everything in <code>2-copy-text</code> is in the same order as these layouts, so you can work "
       "straight down the file.")))
BODY.append("</section>")

# ---------------------------------------------------------------- Part 6
BODY.append(part(6, "The six one-off pages",
  "These do not fit a layout. Build them after the repeatable ones, when you are quick with the containers."))
BODY.append(step("Mac Repair — the services page",
  shot("tiles","The services page cards."),
  p("<code>phero</code>, then a container CSS Class <code>tiles</code> holding <b>eleven</b> cards "
    "(each a container CSS Class <code>tile</code>: picture, heading, one sentence, a <i>Learn more</i> link), "
    "then <code>sym</code> chips, then the five steps and the CTA."),
  warn("Eleven, not twelve. The lead line says <i>Eleven of the jobs we handle most</i>. "
       "Touch ID repair has its own page and is reachable from the menu, but it is deliberately not a card here.")))
BODY.append(step("Devices we repair",
  shot("devblock","One device block with its model table under it."),
  p("A <code>phero</code>, then <b>eight</b> device blocks, each a container CSS Class <code>dev-block</code> "
    "with an id so the home page can link to it: <code>#macbook-air</code>, <code>#macbook-pro</code>, "
    "<code>#macbook-neo</code>, <code>#imac</code>, <code>#mac-mini</code>, <code>#ipad</code>, "
    "<code>#iphone</code>, <code>#studio-display</code>."),
  p("Each block is two columns: the product picture on the left (CSS Class <code>dev-block-art</code>) and, on the "
    "right, a heading, a paragraph, a row of chips and two links. Under each block sits that device's model table.")))
BODY.append(step("The model tables",
  shot("mtable","A model table."),
  p("Each table lists Model, Years and Model numbers. There are 152 rows across the eight devices, "
    "and they are already written out in <code>3 Devices.md</code>."),
  p("Build each one as a Text Editor widget. Switch the editor to the <b>Text</b> tab and paste the table HTML "
    "from the copy file. Put the widget in a container with CSS Class <code>mtable</code> and the styling arrives."),
  note("Where a device has more than six models the extra rows sit behind a <i>Show all …</i> toggle. "
       "That is a plain HTML <code>&lt;details&gt;</code> block, already in the copy file. Paste it as-is.")))
BODY.append(step("Before-and-after pairs",
  p("Two pages carry one: <b>MacBook battery replacement</b> and <b>iPhone repair</b>."),
  shot("ba","Two photographs, side by side and labelled."),
  p("Inside the article, a container CSS Class <code>ba</code> with two columns. Each column is an Image widget "
    "with a caption, inside a container CSS Class <code>ba-i</code>. Add a Text Editor on top of each picture "
    "with CSS Class <code>ba-tag</code> for the <i>Before</i> label; the <i>After</i> one gets "
    "<code>ba-tag ba-tag--a</code> so it comes out green."),
  tbl(["Page","Before picture","After picture"],
      [["MacBook battery replacement","<code>ba-battery-mac-before.jpg</code>","<code>ba-battery-mac-after.jpg</code>"],
       ["iPhone repair","<code>ba-battery-iphone-before.jpg</code>","<code>ba-battery-iphone-after.jpg</code>"]]),
  warn("Never swap these for a slider that wipes one picture over the other. They are two separate "
       "photographs and sliding them implies a single shot. Side by side and labelled is the honest way.")))
BODY.append(step("About Us",
  shot("tagline","The About hero with the tagline panel."), shot("team","The team grid and the note about the Publika branch."),
  p("<code>phero</code> with the tagline panel on the right instead of a photo (same build as Step 18), then:"),
  ul("<code>statrow</code> — the same four counters as the home page",
     "<code>rich</code> — the story, two paragraphs, plus the sidebar",
     "<code>team-grid</code> — six team cards, each a picture, a name and a role",
     "A Text Editor under the grid, CSS Class <code>team-note</code>, naming the Publika branch",
     "<code>tiles</code> — four place cards: PJ entrance, parts store, service counter, KL Mac Solutions Publika",
     "5 easy steps, then Closing CTA"),
  note("Six team members, not seven. Han's card goes last.")))
BODY.append(step("Contact",
  p("<code>phero</code>, then a container CSS Class <code>loc</code> with two columns: "
    "the branch details on the left (CSS Class <code>nap</code>) and a Google Map on the right (CSS Class <code>map</code>)."),
  p("<b>The booking form.</b> On the reference site this is a mockup and sends nothing. In WordPress build it "
    "with the Elementor Pro <b>Form</b> widget, in a container CSS Class <code>bookform</code>, with these fields:"),
  tbl(["Field","Type","Options"],
   [["Your name","Text","required"],["Phone / WhatsApp","Tel","required"],["Email","Email",""],
    ["Device","Select","MacBook Air, MacBook Pro, iMac, Mac mini, Mac Pro, iPad, iPhone, Something else"],
    ["Branch","Select","YKL Mac Fix Petaling Jaya, KL Mac Solutions Publika, Arrange a pickup"],
    ["Service needed","Select","Screen replacement, Battery replacement, Logic board repair, Water damage recovery, Keyboard or trackpad, SSD or RAM upgrade, Not sure yet"],
    ["What is it doing?","Textarea",""]]),
  p("Submit button reads <i>Send my request</i>. Under Actions After Submit add <b>Email</b> and send it to "
    "<code>yklonehour@gmail.com</code>. Test it once and confirm the mail arrives before you call the page done."),
  warn("Remove the grey line that says the form is a demo. That belongs to the mockup, not the live site."),
  p("Use the <b>Google Maps</b> widget, not an embed. Then a container CSS Class <code>dirs</code> with three "
    "<i>getting here</i> cards, then the four place cards, then the CTA."),
  tbl(["Branch","Address","Phone","Hours"],
   [["YKL Mac Fix, Petaling Jaya","No 16, 3rd &amp; 4th Floor, Jalan 14/20, Section 14, 46100 Petaling Jaya","+60 3-7495 9092","Mon&ndash;Fri 10:30am&ndash;7:30pm &middot; Sat 10:30am&ndash;6:00pm &middot; Sun closed"],
    ["KL Mac Solutions, Publika","B2-1-1, 1 Jalan Dutamas, Kuala Lumpur","+60 12-755 5416","Mon&ndash;Sun 11:00am&ndash;7:00pm"]]),
  warn("The two branches keep different hours. PJ is closed on Sunday; Publika is not. Do not make them match.")))
BODY.append(step("Blog list",
  p("<code>phero</code>, then a container CSS Class <code>posts</code> holding three cards, each CSS Class "
    "<code>post</code>: picture, category, read time, title, one-line summary. Then the CTA."),
  p("Build these as plain containers, not a Posts widget. There are only three and they never change.")))
BODY.append("</section>")

# ---------------------------------------------------------------- Part 7
BODY.append(part(7, "Menus, search settings and the checks before you hand it over"))
BODY.append(step("Build the menu",
  p(path("Appearance","Menus") + ", create one called <code>Main</code>, and add, in this order:"),
  ul("Home","About us","Mac Repair — with the twelve service pages under it",
     "Devices — with the eight device anchors under it","Blog","Contact"),
  p("Then go back to the header template and point the Nav Menu widget at it.")))
BODY.append(step("Search titles and descriptions",
  p("Every page's title and description are at the top of its part in the copy files. "
    "Put them in with Rank Math, in the box under the Elementor editor on each page."),
  warn("These are written to length. Do not shorten them and do not let Rank Math rewrite them.")))
BODY.append(step("Check every page before you say it is done",
  p("Open the live reference site beside your build and go through this list on <b>every</b> page:"),
  ul("One H1 per page, and it matches the reference",
     "No picture is missing or stretched",
     "Every button and link goes somewhere, and the WhatsApp ones open <code>wa.me/60374959092</code>",
     "The page looks right at 1440px wide and on a phone",
     "Nothing runs off the right edge on a phone",
     "The search title and description are filled in"),
  note("Quickest way to catch a missing CSS Class: if a section looks like plain Elementor — square corners, "
       "wrong spacing, no colour — the class on its container is wrong or missing. Check it against this guide "
       "before changing anything else.")))
BODY.append(step("Facts that must not drift",
  p("These are the client's own corrections. If anything on your build says otherwise, it is wrong:"),
  tbl(["Fact","Correct value"],
   [["Branches","Two. Petaling Jaya and KL Mac Solutions at Publika. There is no Kuantan branch."],
    ["Warranty","Up to 3 years on selected SSD upgrades. Not 5."],
    ["Google reviews","1,300+"],["Devices repaired","13,341"],
    ["Instalments","BNPL or a credit card plan. Not SPay Later only."],
    ["Free pickup","Across the Klang Valley. No minimum spend."],
    ["Water damage warranty","Up to 90 days, confirmed by the technician after the diagnosis. Not automatic."],
    ["Legal name","YKL Mac Fix Trading"],
    ["Homepage reviews","Real Google reviews, copied word for word. Do not reword, shorten or invent more."],
    ["Tagline","WE FIX, YOU RELAX."]])))
BODY.append("</section>")

# =====================================================================  PAGE
CSS = """
@page { size: A4; margin: 15mm 14mm 16mm; }
*{box-sizing:border-box}
body{font:14px/1.62 -apple-system,'Helvetica Neue',Arial,sans-serif;color:#101828;margin:0}
h1{font-size:34px;line-height:1.1;letter-spacing:-.025em;margin:0 0 6px}
h2{font-size:23px;line-height:1.15;letter-spacing:-.02em;margin:0}
h4{font-size:15.5px;margin:0 0 7px;letter-spacing:-.01em}
p{margin:0 0 9px}
ul{margin:0 0 9px 0;padding-left:18px} li{margin:0 0 4px}
kbd{font:600 12.5px/1 -apple-system,Arial,sans-serif;background:#EEF2F7;border:1px solid #DFE5EE;
    border-radius:5px;padding:2px 6px;white-space:nowrap}
code{font:12.5px/1.4 ui-monospace,Menlo,monospace;background:#F3F6FA;border-radius:4px;padding:1px 5px}
.cover{height:252mm;display:flex;flex-direction:column;justify-content:center;page-break-after:always}
.cover .k{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#0171FD;font-weight:700;margin-bottom:14px}
.cover h1{font-size:46px}
.cover .sub{font-size:17px;color:#475467;max-width:30em;margin-top:10px}
.cover .meta{margin-top:34px;font-size:13px;color:#667085;border-top:1px solid #E4E9F0;padding-top:14px}
.toc{page-break-after:always}
.toc h2{margin-bottom:14px}
.toc ol{padding-left:20px} .toc li{margin:0 0 7px;font-size:14.5px}
.part{page-break-before:always}
.pt{border-top:3px solid #101828;padding-top:9px;margin:0 0 16px}
.pt span{display:block;font-size:11.5px;letter-spacing:.13em;text-transform:uppercase;color:#0171FD;font-weight:700;margin-bottom:3px}
.st{display:flex;gap:13px;margin:0 0 17px}
.sn{flex:0 0 27px;height:27px;border-radius:50%;background:#101828;color:#fff;font-weight:700;
    font-size:13px;display:flex;align-items:center;justify-content:center;margin-top:1px}
.sb{flex:1;min-width:0}
table{border-collapse:collapse;width:100%;margin:8px 0 10px;font-size:12.8px}
th{text-align:left;background:#F5F7F9;border-bottom:1.5px solid #E4E9F0;padding:6px 8px;font-weight:700}
td{border-bottom:1px solid #EDF1F6;padding:6px 8px;vertical-align:top}
figure{margin:10px 0 12px;page-break-inside:avoid;text-align:center}
figure img{max-width:100%;max-height:95mm;width:auto;height:auto;
  border:1px solid #E4E9F0;border-radius:7px;display:inline-block;object-fit:contain}
figcaption{font-size:12px;color:#667085;margin-top:5px;text-align:left}
.note,.warn{border-left:3px solid #0171FD;background:#F4F8FF;padding:8px 11px;margin:9px 0;font-size:13px;border-radius:0 6px 6px 0}
.warn{border-left-color:#D9480F;background:#FFF5F0}
.note b,.warn b{font-weight:700}
"""
HTML = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>YKL Mac Fix - Elementor build guide</title><style>{CSS}</style></head><body>
<div class="cover">
  <div class="k">Build guide</div>
  <h1>YKL Mac Fix</h1>
  <h1 style="font-size:30px;color:#475467;font-weight:600">Full site, 32 pages, in Elementor</h1>
  <p class="sub">Everything needed to rebuild the approved design in WordPress. Work straight through:
     the site setup first, then the header and footer, then the pages.</p>
  <div class="meta">
     Reference build: <b>shazwan-mysense.github.io/ykl-new</b><br>
     Prepared for Adrian &middot; MYSense &middot; December 2026
  </div>
</div>
<div class="toc">
  <h2>What is in here</h2>
  <ol>
    <li><b>Set the site up</b> — plugins, theme, colours, fonts, the CSS file, the pictures</li>
    <li><b>The header and the footer</b> — two templates that cover all 32 pages</li>
    <li><b>Two blocks you build once and reuse</b> — the five steps, and the closing CTA</li>
    <li><b>The home page</b> — the only page with its own shape</li>
    <li><b>The four layouts that cover 26 pages</b> — service, area, device, blog article</li>
    <li><b>The six one-off pages</b> — services, devices, about, contact, blog list</li>
    <li><b>Menus, search settings and the checks before you hand it over</b></li>
  </ol>
  <div class="note"><b>Read this first.</b> 32 pages sounds like a lot. It is not: 26 of them are one of
  four layouts, so you build four pages carefully and then duplicate. The slowest part is Part 1, and
  everything afterwards depends on getting it right, so do not rush it.</div>
</div>
{''.join(BODY)}
</body></html>"""
io.open(os.path.join(G, "guide.html"), "w", encoding="utf-8").write(HTML)
print("guide.html written -", N[0], "steps")
