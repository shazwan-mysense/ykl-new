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

# ---------------------------------------------------------------- Part 1
BODY.append(part(1, "What is already built",
  "The site setup, the header, the footer and the home page are done and live on the staging site. "
  "Read this part so you know what is there before you add anything. Do not rebuild any of it."))

BODY.append(step("The staging site, as it stands today",
  p("Everything below is already in place at "
    "<code>wordpress-1418972-6848036.cloudwaysapps.com</code>."),
  tbl(["What","Where it is","Leave it alone?"],
   [["Theme","Hello Elementor, theme header and footer switched off","Yes"],
    ["Plugins","Elementor (free), SenseBuild, Breeze, Object Cache Pro","Yes"],
    ["Colours and fonts","Site Settings. Inter everywhere, Caveat for the handwritten notes","Yes"],
    ["<b>57</b> YKL site styles","Custom code &mdash; the whole design as CSS, plus the Google Fonts links","<b>Never edit</b>"],
    ["<b>61</b> YKL Elementor container reset","Custom code &mdash; makes Elementor stop fighting that CSS","<b>Never edit</b>"],
    ["<b>81</b> YKL motion guard","Custom code &mdash; stops a flash of hidden sections before the script loads","<b>Never edit</b>"],
    ["<b>82</b> YKL site script","Custom code &mdash; smooth scrolling, the FAQ, the rotating headline","<b>Never edit</b>"],
    ["<b>58</b> Main header","SenseBuild template, shows on the whole site","Yes"],
    ["<b>63</b> Main footer","SenseBuild template, shows on the whole site","Yes"],
    ["<b>67</b> Home","The home page, set as the front page","Yes"],
    ["Pictures","All 84 are in the media library already","Yes"]]),
  warn("The four Custom code entries are the design. If you edit one, every page on the site changes at once, "
       "including the ones that were signed off. If something looks wrong, it is almost never these &mdash; "
       "it is a CSS Class on your container. Read Part 2 before you touch anything."),
  note("There are a few leftover pages from the install &mdash; <i>Sample Page</i>, <i>Privacy Policy</i>, "
       "<i>Elementor #7</i> and <i>#11</i>. Ignore them, or move them to Trash. They are not part of the site.")))

BODY.append(step("Open the two sites side by side",
  p("Before you build anything, put these in two windows and keep them there all day:"),
  ul("The finished design: <b>shazwan-mysense.github.io/ykl-new</b>",
     "The staging site you are building on"),
  p("The home page is finished, and it matches the design to the pixel. That makes it your worked example: "
    "when you are unsure how a block is put together, open the home page in Elementor and look at how the "
    "same block was done there."),
  note("Every page you build has to match the design the same way. Not close &mdash; the same.")))

BODY.append(step("Clear the cache after every change",
  p("The design and the script are served at the end of each page, and Breeze keeps a saved copy of pages. "
    "So a page can keep showing you the old version after you have already fixed it."),
  p("After saving anything, clear the cache from the black bar at the top: "
    + path("Breeze cache", "Purge all cache") + ", then reload with " + path("Shift", "Reload") + "."),
  warn("If a change does not show, clear the cache before you assume you did it wrong. This catches people out "
       "every single time.")))
BODY.append("</section>")

# ---------------------------------------------------------------- Part 2
BODY.append(part(2, "How these pages are put together",
  "This is the most important part of the guide. The way this site is built is not the way Elementor normally "
  "works, and if you build a page the normal way it will come out wrong. Ten minutes here saves you a day."))

BODY.append(step("The design comes from the CSS Class box, not the left panel",
  p("Normally in Elementor you set a container's layout in the left panel &mdash; direction, gap, padding, "
    "width. <b>On this site those boxes do nothing.</b> The design is held in the CSS file (entry 57), and it "
    "finds each block by the <b>CSS Class</b> on its container."),
  p("So building a section is really just two things:"),
  ul("Make the containers in the right order, nested the right way",
     "Put the right <b>CSS Class</b> on each one &mdash; " + path("Advanced", "CSS Classes")),
  tbl(["If you...","What happens"],
   [["Put the right class on","The block arrives finished &mdash; spacing, colour, corners, the lot"],
    ["Put the wrong class on, or none","You get plain Elementor: square corners, grey text, wrong spacing"],
    ["Change padding or gap in the left panel","Nothing happens. The CSS is stronger"],
    ["Try to fix it with your own CSS","It fights the design. Do not. Find the wrong class instead"]]),
  warn("<b>Almost every problem you will have on this build is a wrong or missing CSS Class.</b> "
       "When a section looks like plain Elementor, do not start adjusting settings &mdash; check the class "
       "against this guide first. That one habit will save you most of your debugging."),
  note("This also means the team cannot restyle these pages from the editor later. That is a known trade-off "
       "and it was accepted for this build, because it is what makes the pages match the design exactly.")))

BODY.append(step("The five things every page is made of",
  p("The whole home page &mdash; all of it &mdash; is built from five element types. You will not need "
    "anything else, and most of them are not available anyway, because this site runs Elementor free "
    "with no Pro:"),
  tbl(["Element","Used for","How many on the home page"],
   [["<b>Container</b>","Every section, row, column and card. This is what carries the CSS Class","193"],
    ["<b>Heading</b>","Every heading, and also short lines of text that the design styles on their own","123"],
    ["<b>Image</b>","Photographs and logos","41"],
    ["<b>HTML</b>","Anything a widget cannot produce &mdash; see the next step","44"],
    ["<b>Text Editor</b>","Paragraphs and lead lines","20"]]),
  warn("Do not reach for a Toggle, Accordion, Counter, Icon, Icon Box, Form, Posts or Nav Menu widget. "
       "Some are Elementor Pro and are not installed; the rest do not produce the markup the design expects, "
       "so the CSS will not find them. The home page uses none of them.")))

BODY.append(step("When to use an HTML widget",
  p("Several parts of this design are markup no Elementor widget makes. For those, drop in an <b>HTML</b> "
    "widget and paste the markup from the copy file. The CSS does the rest."),
  tbl(["Part of the design","Why it is an HTML widget"],
   [["The FAQ questions","They open and close by the site's own script, not an Elementor Accordion"],
    ["The model tables","152 rows of real table markup, already written out in <code>3 Devices.md</code>"],
    ["The symptom chips","A plain row of tagged words"],
    ["The counters (1,300+ and so on)","Plain numbers the CSS sizes &mdash; not a Counter widget"],
    ["The rotating words in the home page headline","Needs a <code>data-rotate</code> attribute on a span"],
    ["Any <code>&lt;details&gt;</code> &ldquo;Show all&rdquo; block","Opens and closes with no script at all"]]),
  p("All of this markup is already written for you in the copy files. Paste it in exactly &mdash; do not "
    "retype it and do not let the editor reformat it."),
  note("In the HTML widget, paste into the code box as-is. If you paste markup into a <b>Text Editor</b> "
       "instead, switch that widget to its <b>Text</b> tab first, or WordPress will show your tags as words.")))

BODY.append(step("Five things that will catch you out",
  p("These all came up while the home page was being built. Each one looks like a different problem than it is."),
  tbl(["What you see","What it actually is","What to do"],
   [["A section looks like plain Elementor","Wrong or missing CSS Class","Check the class against this guide"],
    ["Your change does not show on the live page","Breeze served a saved copy of the page","Purge all cache, then Shift-Reload"],
    ["Text is in the wrong typeface, and lines wrap in the wrong places","A widget is using Elementor's own font instead of Inter","Tell Shazwan. Do not fix it on the page &mdash; it is a site-wide setting"],
    ["A heading sits a few pixels too low, or too tall","Elementor puts a second box inside every heading","Tell Shazwan. Same reason: it is fixed site-wide, not per page"],
    ["A word or a link that should sit inside a sentence is on its own line","It was given its own widget, so it became its own block","Put it back in the same Text Editor as the sentence around it"]]),
  warn("The last three are fixed in the site-wide CSS, not on your page. If you hit one, say so rather than "
       "working around it &mdash; a workaround on one page will not match the other thirty-one.")))

BODY.append(step("Before you call a page done",
  p("Run this on the published page, not in the editor. The editor does not load the design, so a page can "
    "look right there and be wrong to visitors."),
  ul("Purge the cache, then open the page in a normal tab",
     "Put it beside the same page on the reference site and compare the blocks top to bottom",
     "Look at it at <b>1440px</b> wide, at <b>820px</b>, and on a phone",
     "Check nothing runs off the right edge on the phone",
     "One H1 only, and it says what the reference says",
     "Every button and link goes somewhere. The WhatsApp ones open <code>wa.me/60374959092</code>",
     "No picture missing or stretched"),
  note("There is also a checker that reads a published page and reports layout problems, wrong setting names, "
       "missing fonts and sideways scroll. Ask Shazwan to run it on your first finished page of each layout "
       "&mdash; it catches things the eye does not.")))
BODY.append("</section>")

# ---------------------------------------------------------------- Part 3
BODY.append(part(3, "Two blocks you build once and reuse",
  "These two sit at the bottom of almost every page. Build each once, save it, and you place it with two "
  "clicks for the rest of the build instead of rebuilding it thirty times."))
BODY.append(step("Build the five steps block",
  p("Build it on your first page, then right-click the container and choose <b>Save as Template</b>. "
    "Name it <code>5 easy steps</code>."),
  shot("proc","Five columns. The connecting line is drawn by the CSS."),
  p("One container CSS Class <code>sec</code>, inner container CSS Class <code>wrap</code>. Inside:"),
  ul("A Heading, <i>5 easy steps to get your device fixed</i>, CSS Class <code>h2</code>",
     "A Text Editor under it with the lead line, CSS Class <code>lead</code>",
     "A container CSS Class <code>proc</code> holding <b>five</b> containers, each CSS Class <code>proc-i</code>"),
  p("Each of the five holds its icon (an HTML widget, CSS Class <code>proc-ic</code>), a Heading and a Text "
    "Editor. The thin blue line joining them is drawn by the CSS &mdash; you do not build it."),
  p("The five headings and their text are in <code>1 Home.md</code>."),
  note("It has to be exactly five. The CSS spaces the connecting line for five, so with four or six it will "
       "not line up.")))
BODY.append(step("Build the closing call-to-action block",
  p("Same again, saved as <code>Closing CTA</code>."),
  shot("cta","The closing CTA, used at the bottom of every page."),
  p("One container CSS Class <code>cta</code> holding a Heading (<i>Send us a photo. Get a price today.</i>), "
    "a Text Editor, and two links: <i>WhatsApp us</i> with CSS Class <code>btn btn--wa</code> and "
    "<i>Book a repair</i> with CSS Class <code>btn btn--ghost</code>."),
  p("The dark background and the rounded corners come from the CSS."),
  note("The buttons are links, not Button widgets &mdash; same reason as everything else: the CSS is looking "
       "for an <code>&lt;a&gt;</code> with those classes.")))
BODY.append("</section>")

# ---------------------------------------------------------------- Part 4
BODY.append(part(4, "The four layouts that cover 26 pages",
  "This is where the time is saved. Build each layout once as a real page, check it properly, then duplicate "
  "it and swap the words. 26 of the 31 pages left are one of these four."))

BODY.append(step("Layout A &mdash; a service page (13 pages)",
  shot("phero","The page hero every inside page uses."), shot("sym","The symptom chips."),
  shot("prose_aside","The article and the three sidebar boxes."), shot("faq","The FAQ block."),
  p("Build <b>Mac and iPad screen replacement</b> first and get it right. The other twelve are the same shape, "
    "so every minute you spend on this one pays back twelve times."),
  tbl(["Order","Container CSS Class","What goes in it"],
   [["1","<code>phero</code>","Breadcrumb, H1, lead, two links, and the photo on the right"],
    ["2","<code>sym</code>","The row of chips, as one HTML widget from the copy file"],
    ["3","<code>rich</code>","Two containers: the article, CSS Class <code>prose</code>, and the sidebar, CSS Class <code>aside</code>"],
    ["4","<code>faq</code>","One HTML widget holding all the questions"],
    ["5","&mdash;","The saved <b>5 easy steps</b> block"],
    ["6","&mdash;","The saved <b>Closing CTA</b> block"]]),
  p("The sidebar has three boxes, each CSS Class <code>abox</code>: a dark <i>Free diagnosis, then a price</i> "
    "box (add <code>abox--dark</code>), a <i>What is included</i> list, and an <i>Other repairs</i> link list. "
    "It is the same on all thirteen pages, so build it once here and copy the container over."),
  p("<b>The thirteen pages:</b>"),
  tbl(["Page title","URL"], [[t, f"/{s}/"] for s,t in SERVICE_PAGES]),
  note("Two of these carry one extra block. <b>MacBook battery replacement</b> and <b>iPhone repair</b> each "
       "have a before-and-after pair &mdash; see Step 19.")))

BODY.append(step("Layout B &mdash; an area page (6 pages)",
  p("Same as Layout A but with no symptom chips, and a block of service cards instead:"),
  tbl(["Order","Container CSS Class","What goes in it"],
   [["1","<code>phero</code>","Breadcrumb, H1, lead, links"],
    ["2","<code>rich</code>","Article plus the same sidebar"],
    ["3","<code>tiles</code>","Three service cards, each a container CSS Class <code>tile</code>"],
    ["4","<code>faq</code>","The questions"],
    ["5","&mdash;","Closing CTA. These pages do <b>not</b> get the five steps block."]]),
  p("<b>The six pages:</b>"),
  tbl(["Area","URL"], [[t, f"/{s}/"] for s,t in AREA_PAGES]),
  warn("Only Petaling Jaya is a walk-in branch. The other five say plainly that there is no shopfront and "
       "point the reader at the PJ workshop or the free pickup. Do not soften that &mdash; it is deliberate, "
       "and saying otherwise would be a claim the client cannot stand behind.")))

BODY.append(step("Layout C &mdash; a device page (4 pages)",
  tbl(["Order","Container CSS Class","What goes in it"],
   [["1","<code>phero</code>","Breadcrumb, H1, lead, links, photo"],
    ["2","<code>rich</code>","Article plus sidebar"],
    ["3","<code>mtable</code>","The model support table &mdash; see Step 18"],
    ["4","&mdash;","5 easy steps, then Closing CTA"]]),
  tbl(["Page","URL"], [[t, f"/{s}/"] for s,t in DEVICE_PAGES])))

BODY.append(step("Layout D &mdash; a blog article (3 pages)",
  p("The simplest one: <code>phero</code>, then <code>rich</code> with the article and sidebar, then the "
    "Closing CTA."),
  tbl(["Article","URL"], [[t, f"/{s}/"] for s,t in BLOG_PAGES])))

BODY.append(step("Duplicating a layout",
  p("Once a layout is finished and <b>checked on the published page</b>, do not build the next one from scratch:"),
  ul("Go to " + path("Pages") + ", hover the finished page, click <b>Duplicate</b>",
     "Rename it and fix the URL slug &mdash; the slug has to match the table above exactly",
     "Open it with Elementor and replace the words from the copy file",
     "Change the hero photo",
     "Write the search title and description (Step 22)",
     "Purge the cache and check it"),
  warn("Get the slug right. There are 117 links across the site already pointing at these addresses, in the "
       "header, the footer and inside the articles. A slug that does not match leaves dead links on pages that "
       "are already signed off."),
  note("Everything in <code>2-copy-text</code> is in the same order as these layouts, so you can work straight "
       "down the file.")))
BODY.append("</section>")

# ---------------------------------------------------------------- Part 5
BODY.append(part(5, "The six one-off pages",
  "These do not fit a layout. Build them after the repeatable ones, when you are quick with the containers."))
BODY.append(step("Mac Repair &mdash; the services page",
  shot("tiles","The services page cards."),
  p("<code>phero</code>, then a container CSS Class <code>tiles</code> holding <b>eleven</b> cards "
    "(each a container CSS Class <code>tile</code>: picture, heading, one sentence, a <i>Learn more</i> link), "
    "then the <code>sym</code> chips, then the five steps and the CTA."),
  warn("Eleven, not twelve. The lead line says <i>Eleven of the jobs we handle most</i>. Touch ID repair has "
       "its own page and is reachable from the menu, but it is deliberately not a card here.")))
BODY.append(step("Devices we repair",
  shot("devblock","One device block with its model table under it."),
  p("A <code>phero</code>, then <b>eight</b> device blocks, each a container CSS Class <code>dev-block</code> "
    "with an id so the home page can link to it: <code>#macbook-air</code>, <code>#macbook-pro</code>, "
    "<code>#macbook-neo</code>, <code>#imac</code>, <code>#mac-mini</code>, <code>#ipad</code>, "
    "<code>#iphone</code>, <code>#studio-display</code>."),
  p("The id goes in " + path("Advanced", "CSS ID") + ", without the <code>#</code>."),
  p("Each block is two containers: the product picture on the left (CSS Class <code>dev-block-art</code>) and, "
    "on the right, a heading, a paragraph, a row of chips and two links. Under each block sits that device's "
    "model table."),
  warn("The home page already links to all eight of these ids. If you misspell one, that link on the signed-off "
       "home page stops working.")))
BODY.append(step("The model tables",
  shot("mtable","A model table."),
  p("Each table lists Model, Years and Model numbers. There are 152 rows across the eight devices and they are "
    "already written out in <code>3 Devices.md</code>."),
  p("Build each one as an <b>HTML</b> widget and paste the table markup straight from the copy file. Put the "
    "widget in a container with CSS Class <code>mtable</code> and the styling arrives."),
  note("Where a device has more than six models, the extra rows sit behind a <i>Show all&hellip;</i> toggle. "
       "That is a plain <code>&lt;details&gt;</code> block, already in the copy file. Paste it as-is &mdash; it "
       "needs no script.")))
BODY.append(step("Before-and-after pairs",
  p("Two pages carry one: <b>MacBook battery replacement</b> and <b>iPhone repair</b>."),
  shot("ba","Two photographs, side by side and labelled."),
  p("Inside the article, a container CSS Class <code>ba</code> with two containers. Each holds an Image widget "
    "with its caption, inside a container CSS Class <code>ba-i</code>. The <i>Before</i> label is a Heading with "
    "CSS Class <code>ba-tag</code>; the <i>After</i> one gets <code>ba-tag ba-tag--a</code> so it comes out green."),
  tbl(["Page","Before picture","After picture"],
      [["MacBook battery replacement","<code>ba-battery-mac-before.jpg</code>","<code>ba-battery-mac-after.jpg</code>"],
       ["iPhone repair","<code>ba-battery-iphone-before.jpg</code>","<code>ba-battery-iphone-after.jpg</code>"]]),
  warn("Never swap these for a slider that wipes one picture over the other. They are two separate photographs, "
       "and sliding them implies a single shot. Side by side and labelled is the honest way to show it.")))
BODY.append(step("About Us",
  shot("tagline","The About hero with the tagline panel."),
  shot("team","The team grid and the note about the Publika branch."),
  p("<code>phero</code> with the tagline panel on the right instead of a photo, then:"),
  ul("<code>statrow</code> &mdash; the same four numbers as the home page",
     "<code>rich</code> &mdash; the story, two paragraphs, plus the sidebar",
     "<code>team-grid</code> &mdash; six team cards, each a picture, a name and a role",
     "A Text Editor under the grid, CSS Class <code>team-note</code>, naming the Publika branch",
     "<code>tiles</code> &mdash; four place cards: PJ entrance, parts store, service counter, KL Mac Solutions Publika",
     "5 easy steps, then Closing CTA"),
  p("The tagline panel is a container CSS Class <code>tagline</code> with one Heading inside, CSS Class "
    "<code>tagline-t</code>, reading <i>WE FIX,</i> then <i>YOU RELAX.</i> on a second line. Wrap the second "
    "line in <code>&lt;em&gt;</code> and the CSS turns it pale blue. Under it a Text Editor, CSS Class "
    "<code>tagline-s</code>."),
  note("Six team members, not seven. Han's card goes last. Under the panel sits the handwritten note "
       "<i>two service centres, one standard</i> &mdash; a Text Editor with CSS Class <code>script</code>, "
       "which is where the Caveat font is used.")))
BODY.append(step("Contact",
  p("<code>phero</code>, then a container CSS Class <code>loc</code> with two containers: the branch details "
    "on the left (CSS Class <code>nap</code>) and the map on the right (CSS Class <code>map</code>)."),
  p("<b>The booking form.</b> On the reference site this is a mockup and sends nothing. Build it here with the "
    "SenseBuild <b>Form</b> widget, in a container CSS Class <code>bookform</code>, with these fields:"),
  tbl(["Field","Type","Options"],
   [["Your name","Text","required"],["Phone / WhatsApp","Tel","required"],["Email","Email",""],
    ["Device","Select","MacBook Air, MacBook Pro, iMac, Mac mini, Mac Pro, iPad, iPhone, Something else"],
    ["Branch","Select","YKL Mac Fix Petaling Jaya, KL Mac Solutions Publika, Arrange a pickup"],
    ["Service needed","Select","Screen replacement, Battery replacement, Logic board repair, Water damage recovery, Keyboard or trackpad, SSD or RAM upgrade, Not sure yet"],
    ["What is it doing?","Textarea",""]]),
  p("Submit button reads <i>Send my request</i>. Send the entry to <code>yklonehour@gmail.com</code>. "
    "<b>Send yourself one test enquiry and confirm the mail arrives</b> before you call this page done. "
    "Entries also land under " + path("SenseBuild", "Form entries") + "."),
  warn("Remove the grey line that says the form is a demo. That belongs to the mockup, not to a site that is "
       "going to take real enquiries."),
  p("Then a container CSS Class <code>dirs</code> with three <i>getting here</i> cards, then the four place "
    "cards, then the CTA."),
  tbl(["Branch","Address","Phone","Hours"],
   [["YKL Mac Fix, Petaling Jaya","No 16, 3rd &amp; 4th Floor, Jalan 14/20, Section 14, 46100 Petaling Jaya","+60 3-7495 9092","Mon&ndash;Fri 10:30am&ndash;7:30pm &middot; Sat 10:30am&ndash;6:00pm &middot; Sun closed"],
    ["KL Mac Solutions, Publika","B2-1-1, 1 Jalan Dutamas, Kuala Lumpur","+60 12-755 5416","Mon&ndash;Sun 11:00am&ndash;7:00pm"]]),
  warn("The two branches keep different hours. PJ is closed on Sunday; Publika is not. Do not make them match.")))
BODY.append(step("Blog list",
  p("<code>phero</code>, then a container CSS Class <code>posts</code> holding three cards, each CSS Class "
    "<code>post</code>: picture, category, read time, title, one-line summary. Then the CTA."),
  p("Build these as plain containers, not a Posts widget. There are only three and they never change.")))
BODY.append("</section>")

# ---------------------------------------------------------------- Part 6
BODY.append(part(6, "The menu, the search settings and the hand-over"))
BODY.append(step("Build the menu",
  p(path("Appearance","Menus") + ", create one called <code>Main</code>, and add, in this order:"),
  ul("Home","About us","Mac Repair &mdash; with the thirteen service pages under it",
     "Devices &mdash; with the eight device anchors under it","Blog","Contact"),
  p("The header template (58) already has a SenseBuild <b>Nav</b> widget in it, pointed at a menu called "
    "<code>Main</code>. Once you create the menu with that name the header picks it up. You should not need to "
    "open the header template at all."),
  note("The Mac Repair item opens a wide panel rather than a normal dropdown. That panel is already built into "
       "the header template. You are only filling the menu it reads from.")))
BODY.append(step("Search titles and descriptions",
  p("Every page's search title and description is written for you, at the top of that page's part in the copy "
    "files. They are written to length."),
  warn("<b>There is no SEO plugin on this site yet.</b> Rank Math or Yoast has to be installed before these can "
       "go in, and installing a plugin on a client's site is not your call &mdash; ask Shazwan first. "
       "Build the pages without it; the titles and descriptions go in afterwards in one pass."),
  p("Until then, at least set each page's <b>title</b> correctly in WordPress, since that is what the browser "
    "tab and the menu use.")))
BODY.append(step("What is still open with the client",
  p("Two things in the copy are not confirmed. They are written as the client last described them, and they are "
    "flagged here so nobody treats them as settled:"),
  ul("<b>Which banks, and which BNPL provider</b>, for the instalment plans",
     "<b>Written confirmation of the &ldquo;Apple Genuine Parts&rdquo; wording</b>"),
  warn("Do not invent replacements and do not quietly drop them. If a page needs one of these and you are not "
       "sure, leave what the copy file says and tell Shazwan which page it was on.")))
BODY.append(step("Facts that must not drift",
  p("These are the client's own corrections, made during the design rounds. If anything on your build says "
    "otherwise, your build is wrong:"),
  tbl(["Fact","Correct value"],
   [["Branches","Two. Petaling Jaya and KL Mac Solutions at Publika. There is no Kuantan branch."],
    ["Warranty","Up to 3 years on selected SSD upgrades. Not 5."],
    ["Google reviews","1,300+"],["Devices repaired","13,341"],
    ["Instalments","BNPL or a credit card plan. Not SPay Later only."],
    ["Free pickup","Across the Klang Valley. No minimum spend."],
    ["Water damage warranty","Up to 90 days, confirmed by the technician after the diagnosis. Not automatic."],
    ["Legal name","YKL Mac Fix Trading"],
    ["Homepage reviews","Real Google reviews, copied word for word. Do not reword, shorten or invent more."],
    ["Tagline","WE FIX, YOU RELAX."]]),
  warn("The reviews are real people's words, taken from the client's Google listing. Rewriting one, even to fix "
       "its grammar, turns a real review into a made-up one. Leave them exactly as they are.")))
BODY.append(step("Handing it over",
  p("When the last page is built, go back through every one of the 32 with the check list from Step 7, on the "
    "published page, with the cache cleared. Then tell Shazwan:"),
  ul("Which pages are finished and checked",
     "Any page where you had to do something different from this guide, and why",
     "Anything still waiting on the client",
     "Anything you were not sure about &mdash; a page that is nearly right is more expensive to find later "
     "than one you flagged"),
  note("Nobody expects 31 pages with no questions. Flagging the three you were unsure about is worth more than "
       "silence on all of them.")))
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
<title>YKL Mac Fix - build guide - the remaining 31 pages</title><style>{CSS}</style></head><body>
<div class="cover">
  <div class="k">Build guide</div>
  <h1>YKL Mac Fix</h1>
  <h1 style="font-size:30px;color:#475467;font-weight:600">The remaining 31 pages, in Elementor</h1>
  <p class="sub">The site setup, the header, the footer and the home page are already built and live on
     staging. This guide covers how those pages work and how to build the 31 that are left.</p>
  <div class="meta">
     Staging site: <b>wordpress-1418972-6848036.cloudwaysapps.com</b><br>
     The approved design: <b>shazwan-mysense.github.io/ykl-new</b><br>
     Prepared for Adrian &middot; MYSense &middot; December 2026
  </div>
</div>
<div class="toc">
  <h2>What is in here</h2>
  <ol>
    <li><b>What is already built</b> &mdash; the setup, the header, the footer, the home page. Do not redo it</li>
    <li><b>How these pages are put together</b> &mdash; read this one properly before you build anything</li>
    <li><b>Two blocks you build once and reuse</b> &mdash; the five steps, and the closing CTA</li>
    <li><b>The four layouts that cover 26 pages</b> &mdash; service, area, device, blog article</li>
    <li><b>The six one-off pages</b> &mdash; services, devices, about, contact, blog list</li>
    <li><b>The menu, the search settings and the hand-over</b></li>
  </ol>
  <div class="note"><b>Read this first.</b> 31 pages sounds like a lot. It is not: 26 of them are one of four
  layouts, so you build four pages carefully and then duplicate. <b>Part 2 is the part that matters.</b> This
  site is not built the way Elementor normally works &mdash; the design comes from the CSS Class on each
  container, not from the settings in the left panel. If you skip Part 2 you will spend a day adjusting
  padding boxes that do nothing.</div>
</div>
{''.join(BODY)}
</body></html>"""
io.open(os.path.join(G, "guide.html"), "w", encoding="utf-8").write(HTML)
print("guide.html written -", N[0], "steps")
