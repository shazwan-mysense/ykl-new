# Content notes — items to confirm with YKL before go-live

## Client photo pack (received 3 Sep 2026) — live on the site
Source: `MYS_YKL_Website Development_6 pages` (37 photos + logo). Processed copies live in `assets/img/`
as `ykl-work-*` (bench candids), `ykl-team-*` (staff portraits), `ykl-store-*` (storefront) and `ba-*`
(before/after). Originals are untouched in the client folder.

**One deliberate exception:** the "Four Simple Steps to a Fixed Mac" block keeps its original stock
imagery on every page it appears (homepage plus the four service-detail pages). The client photos were
tried there and rejected — the phone-shot look did not sit well in that particular layout. Everywhere
else on the site uses the real YKL photography.

- [ ] Team section (About) lists first names only — Chris, Shahid, Huang, Ah Wei, Terence, Ah Hong, Han.
      Confirm correct spellings, preferred names, and whether they want job titles shown.
- [ ] Three of the seven team portraits are not in YKL uniform (Ah Hong, Han, Terence) and the
      backdrops vary. Worth a reshoot in polos against one wall for a consistent grid.
- [ ] Before/after section uses 4 of the 8 supplied pairs (iPad, iMac 2, MacBook 3, iPhone). Skipped:
      iMac pair 3 and iMac pair 1 — their "before" frames look like working screens, so they read as
      "nothing was repaired". MacBook pairs 1 and 2 are held in reserve.
- [ ] Before/after captions describe the visible fault only. Confirm the actual repair performed on each
      device so the captions can be made precise.
- [ ] Storefront photos all appear to be the Petaling Jaya HQ. Need exteriors/interiors of both Kuantan
      branches before the location cards can each carry their own photo.
- [ ] Still missing, would upgrade the site further: a water-damage repair in progress, iPhone/iPad
      internals (all teardown shots supplied are MacBooks), a keyboard / top-case replacement (the
      Keyboard Replacement tile currently uses a general bench shot), a full team group photo, and a
      customer handover at the counter.
- [ ] Photo editing applied: white balance, shadow lift and mild sharpening on the bench/store/team
      photos (several were underexposed). Before/after pairs deliberately received NO exposure change —
      only identical mild white balance on both halves — so the comparison is not manipulated.
- [ ] A few stock photos remain where the client pack had no equivalent: water damage treatment, SSD
      upgrade, RAM upgrade, iPad repair and iPhone repair tiles, plus the dark iPhone showcase on the
      homepage. Replace when matching real photos exist.

- [ ] IMPORTANT: the mockup now positions YKL as Apple-only (per stakeholder direction, Aug 12 2026), but yklmacfix.com currently advertises "Smartphone repair — all brands" and their TikTok shows Samsung/POCO motherboard jobs. Confirm with the client whether non-Apple repair should be dropped from the site.

- [ ] Kuantan Parade street name: their footer prints "Kuantan He Abdul Rahman" (Wix typo). Mockup uses "Jalan Haji Abdul Rahman" — confirm.
- [ ] PJ hours differ between their footer (Mon–Fri 10:30–7:30, Sat–Sun 10:30–6:00) and their contact page (Mon–Fri 10:00–8:00, Sat 10:00–6:00). Mockup uses the footer version — confirm.
- [ ] Warranty: "up to 5 years" is their sitewide claim; per-service durations unknown. Chips say "Backed by warranty" only.
- [ ] Google review count: their widget shows 1,190 reviews / "EXCELLENT". Live number will drift.
- [ ] Testimonials: real reviewer names from their homepage widget (Asyraf Muslihudin, Kamale Mohd…, Ilyia Hasnul Hadi, Nur Falisah Mat…). Quotes reconstructed from truncated widget text — verify against Google before publishing.
- [ ] WhatsApp numbers: footer chips → PJ wa.me/60374959092, Pandan Damai wa.me/60199873386, Kuantan Parade wa.me/601126256581 — confirm which numbers actually run WhatsApp Business.
- [ ] Blog: first two posts are their real titles; the other four are invented mockup topics.
- [ ] Waze links are search-by-address (waze.com/ul?q=…), not their official venue links.
- [ ] Stock lifestyle photos (assets/img/c-*.jpg, av-*.jpg) are Unsplash placeholders; product shots (macbook-air, imac-yellow, iphones, mac-lineup, macbook-float) are Apple marketing images pulled from YKL's current Wix site — replace with licensed/own photos before go-live.
- [ ] The apple-*.png/jpg files (hero stacked MacBook Airs, "go places" duo, iPhone 17 Pro camera) are Apple's own marketing assets pulled from apple.com for this mockup — same category as the Wix ones above, must be reviewed/replaced before any public launch.

---

## v2 (client reference-mockup design) — 21 Sep 2026

The client asked for the whole design to be replaced with one matching a reference mockup image
they supplied. That mockup is a generic template and carried several **wrong** details, all of
which were replaced with YKL's verified data:

| In the client's mockup PNG | Used on v2 instead | Source |
|---|---|---|
| `+60 12-345 6789` | PJ `+60 3-7495 9092` · Pandan Damai `+60 19-987 3386` · Kuantan Parade `+60 11-2625 6581` | existing verified facts |
| 2 branches, one at "Publika KL" | **3 branches**, no Publika branch exists | existing verified facts |
| "Up to 3 Years Warranty" | **Up to 5 years warranty**, on selected repairs | existing verified facts |
| "No Fix, No Charge" | dropped. It is kissmymac's claim, not YKL's. Replaced with free diagnostics / quote-first | — |
| "9 Years in the Market" | dropped, unverified. Replaced with 1,190+ Google reviews · 1M+ TikTok views · 3 branches · up to 5 yrs warranty | existing verified facts |
| "MacBook Neo" | not an Apple product. Device row is MacBook Air, MacBook Pro, iMac, Mac mini, iPad, iPhone | — |
| Hours "Mon–Sat 10–7" | PJ Mon–Fri 10:30am–7:30pm, Sat–Sun 10:30am–6:00pm · both Kuantan branches Mon–Sat 11:00am–9:00pm | existing verified facts |

### BLOCKER before v2 goes anywhere near a live domain
- **The three testimonials on `index.html` are invented.** The quotes, the names (Sarah L., Adrian H.,
  Muhammad F.) and the locations were all written for the mockup. Publishing fabricated customer reviews on a
  real business's site is not a rough edge, it is a false statement about real people's experiences. Before
  launch, either paste three real reviews from the client's Google profile with the reviewers' actual display
  names, or cut the section down to the rating line and the "Read all reviews" link, which are true. Do not
  ship as-is.
  The star ratings were removed in the 22 Sep craft pass and the rating is now stated once as "Rated Excellent
  across 1,190+ Google reviews", which matches what the client has actually published.

### Still TODO-confirm on v2
- **Team roles** on `about.html` (Senior technician, Board-level specialist, Mac technician,
  Diagnostics, Workshop lead, Front of house) are assumed. Confirm each person's actual title.
- **The three blog articles** are original copy written for the mockup. They are factually
  conservative but have not been reviewed by the client.
- **Apple product renders** (`macbook-air.png`, `macbook-float-cut.png`, `imac-yellow-cut.png`,
  `dev-macmini.png`, `ipad-hero.png`, `dev-iphone.png`, `mac-lineup.png`, `mbp-hero.jpg`) come from
  Apple's own marketing/store imagery. Licensing must be cleared, or they must be re-shot, before
  this goes live.
- **"Apple only"** positioning carries over from v1 and is still unconfirmed against the live site,
  which advertises all brands.
- The booking form on `contact.html` is a mock. It validates and shows a confirmation but sends
  nothing.
- **`og:image` and `og:url` need the final domain.** The 22 Sep pass added Open Graph and theme-color tags, but
  `og:image` points at a relative path and there is no `og:url` or `<link rel="canonical">` because the
  production domain is not decided. Both need filling in at launch or link previews will be broken.
- **The favicon is the 1500x570 wordmark**, which renders as an illegible smear at 16px. A square mark needs
  exporting before launch.
- Service-page copy asserts specific workshop capabilities (ultrasonic cleaning, stereo-microscope bench,
  panels kept in stock, BGA reballing). Board-level repair and reball are confirmed; the rest were written to
  describe a normal Apple repair workflow and should be confirmed with the client before launch.

---

## Client round 2 — 28 Sep 2026

Amendments applied from the client's annotated screenshots.

| Asked for | Done |
|---|---|
| Hero back to the previous version | v1 gradient hero restored: rotating headline word, MacBook Air render, the three chips |
| Trust bar bigger, it is their USP | icons, labels and captions all sized up |
| All wording bigger | global type bump: body 16→17px, card copy 13.5→15px, headings and leads up with it |
| Locations section → focus on Why choose, keep the shirt photo | the three branch cards are gone from the homepage; the section is now Why choose YKL Mac Fix with the bench photo |
| Repair process bigger | step titles 16→18px, copy 13→15px, icons up |
| Stats in a row, drop TikTok views, add Apple devices repaired 1k++ | four-across row: 1,190+ reviews · 1,000+ Apple devices repaired · 3 branches · 5 years warranty |
| A clickable row of social follower counts | row added under the stats, linking Instagram, TikTok and YouTube |
| About Us after Home in the nav | done |
| Locations out of the nav, footer only | dropped from nav and mobile drawer; footer now has an "Areas we cover" column beside "Branches" |
| Generic pages for the services with no Learn more | five new pages: keyboard & trackpad, SSD & RAM, speaker & audio, charging & ports, iPad & iPhone |
| Dedicated pages for six locations, with the keyword list | six area pages written, keywords woven into copy, headings and FAQs |

### NEEDS AN ANSWER BEFORE THESE GO LIVE

1. **Social follower counts.** Only TikTok's is publicly readable and it is in the page as a fact:
   **12.1K followers** on `@yklmacfix` (read from their public profile, 28 Sep 2026). Instagram is behind
   a login wall and the YouTube channel ("YKL Gadget Repair Specialist") does not publish its subscriber
   count, so those two currently show the handle instead of a number. **Send me the Instagram follower
   count and the YouTube subscriber count and I will put them in.** They are not guessed and must not be.
2. **Facebook / Meta.** The client asked for Meta in the social row, but YKL's own live site
   (yklmacfix.com) links only to Instagram, TikTok and YouTube — the only Facebook reference on it is a
   Meta Pixel, which is tracking, not a page. **Send me the Facebook page URL** and I will add it as a
   fourth cell.
3. **"1,000+ Apple devices repaired"** comes from the client's own note ("apple devices repaired 1k++").
   It is their claim about their own business, so it is in, but it is not independently verified.
4. **The six area pages are written as SERVICE AREAS, not branches.** Verified facts give YKL three
   branches: Petaling Jaya (HQ) and two in Kuantan. Bangsar South, Mont Kiara, Kuala Lumpur, Publika and
   Ampang have no shopfront, so each page says so plainly and routes the reader to the PJ workshop or the
   free Klang Valley pickup. Only the Petaling Jaya page describes a walk-in branch, because that one is
   real. **If the client actually has premises in any of the other five, tell me and I will rewrite that
   page.** Publika in particular was a fabricated branch in the original AI mockup and was removed then;
   it has not been reinstated as one.


---

## Client edit list, round 4 — 23 Oct 2026 (WEBSITE EDIT LIST .docx + Drive assets)

### Facts the client CORRECTED (their list overrides what was on the site)

| Was on the site | Now | Note |
|---|---|---|
| Up to **5 years** warranty | Up to **3 years** warranty | The client's list says 3. The original AI mockup also said 3; I had "corrected" it to 5 from their live site in September. 3 is right. Water damage carries a separate 90-day warranty. |
| **Three branches**: PJ + two in Kuantan | **Two service centres**: YKL Mac Fix (PJ) and KL Mac Solutions (Publika) | "REMOVE BRANCHES KUANTAN ADD ON PUBLIKA". Every Kuantan address, phone and reference is gone from all 24 pages. |
| "No fix, no charge" removed as a competitor's claim | **Restored** | In September I pulled it because kissmymac used it. The client's own list asks for "FREE DIAGNOSE, NO FIX NO CHARGE", so it is theirs to make. |
| YKL **One Hour Service** Trading | YKL **Mac Fix** Trading | |
| Team roles (my assumption) | Shahid, Chris, Ah Wei = Senior technician; Huang, Terence = Board level specialist; Ah Hong, Han = Mac technician | Confirmed by the client. New portraits supplied for Shahid and Ah Wei. |
| Google reviews link = a search URL | https://g.page/r/CRu31clAADLHEBM/review | |
| 3 social platforms, no Facebook | 5: Facebook, Instagram, TikTok, YouTube, Threads, all `@yklmacfix` | Facebook exists after all; their live site just does not link it. |

Publika is **KL Mac Solutions** — separate name, phone (+60 12-755 5416), email
(yklmacsolutions@gmail.com), socials (`klmacsolutions3` / `klmacsolutions`) and hours
(Mon-Sun 11:00am-7:00pm). The client's own service copy presents both as "our service centres",
so the site shows them as two service centres and gives the Publika one its own contact block
under its own name. **Confirm with the client that this is how they want it framed** — the
alternative is to present KL Mac Solutions as a sister company rather than a second branch.

### CLAIMS IN THE CLIENT'S COPY THAT NEED THEIR SIGN-OFF BEFORE THEY GO LIVE

The supplied iPhone copy states: **"Most repairs can be completed on the same day using Apple
Genuine Parts"** and **"As an Apple Independent Repair Provider (IRP), your device warranty
remains protected."** The MacBook Touch ID copy says Touch ID parts "may need to be obtained
through Apple-authorized service channels and performed by a qualified repair provider such as
YKL MAC FIX."

Apple IRP status and "Apple Genuine Parts" are regulated claims with a real legal exposure if
they are not accurate. The wording came from the client in writing, so it is theirs to make, but
**get it confirmed in writing before this text is published.** It is not yet on the site.

### Still unanswered from round 2
- Instagram and YouTube follower counts. TikTok's 12.1K is the only verified number; the other
  four platforms show the handle.
- "1,000+ Apple devices repaired" is the client's own figure, not independently verified.

### Round 4, parts 3 and 4 (23 Oct 2026)

**New pages (9):** Touch Bar, Touch ID, iMac, iPhone, iPad, Apple Studio Display, MacBook Neo, plus
`devices.html` rebuilt with model tables and the backlight paper fault added to the screen page.

**Model tables** carry 152 rows parsed from the client's .docx. They are the client's data, not
researched: if a model number or year is wrong there, it is wrong on the site. One typo was
corrected ("Phone 18 Pro" to "iPhone 18 Pro"); everything else is as supplied, including the
MacBook Neo A3404 and the 2026 models, which are newer than anything I can verify independently.

**The Apple IRP and "Apple Genuine Parts" claims are now live** on `iphone-repair.html`, in the
client's own wording, because the list was approved to be applied in full. The Touch ID page also
carries their line about parts obtained "through Apple-authorised service channels". These remain
regulated claims and still need the client's written confirmation that they hold Apple Independent
Repair Provider status. If they do not, those sentences must come off before the site goes near a
live domain.

**Still unanswered:** Instagram and YouTube follower counts (only TikTok's 12.1K is verified), and
confirmation of how KL Mac Solutions should be described relative to YKL Mac Fix.

## Round 6 (26 Nov 2026) — client edit list + "LATEST PICTURE" photo drop

Applied from `LATEST UPDATE.docx` plus 27 screenshots whose filenames were the instructions.

**Still needs the client:**
- **Before/after pairs — not done, deliberately.** The supplied `GAMBAR BARU MACBOOK BEFORE`
  (smashed MacBook Air screen) and `GAMBAR BARU MACBOOK AFTER` (a cracked iPhone) are two
  different devices, and the "after" is still broken. The backlight pair is a silver MacBook
  Pro before and a midnight MacBook Air after. Neither can honestly be shown as a pair.
  Asked for re-shoots of the same unit. The iPhone shot was used instead as the iPhone
  glass-repair illustration, which is what it actually shows.
- **Instalment providers.** "Not only SPay Later, cards too" was applied as the generic
  "BNPL or a credit card instalment plan". The actual list of banks/cards/BNPL providers
  is still needed before naming any of them.
- **"DELETE Touch ID repair"** (screenshot) contradicts the docx line asking for a new Touch
  ID photo. Read as photo-swap: the service and its page are intact, the picture is new.
  Confirm if the card really should come off the services grid.
- **Sunday closed** applied to YKL Mac Fix PJ only. KL Mac Solutions Publika still shows
  Mon-Sun 11-7, which matches its own listing. Their Google Business Profile and the Wix
  page at /best-macbook-repair-in-petaling-jaya still say open Sunday - both need updating.
- **"Up to 3 years warranty on selected SSD upgrades"** - the general "up to 3 years on
  selected repairs and upgrades" was left as-is. Confirm whether the 3-year term is meant
  to apply only to SSD upgrades, which would narrow the claim everywhere.
- **Review count** set to the client's 1,300+. Google showed 1,329 on the PJ profile on
  4 Nov, so this is safe, but it drifts upward and should be re-checked before launch.
- **Apple IRP / "Apple Genuine Parts"** claims on iphone-repair.html still have no written
  confirmation (carried over from round 4).
- Homepage testimonials are still invented. Unchanged launch blocker.

**Judgement calls made without asking:**
- Justified body copy applied to the long-form prose columns only, with hyphenation, and
  reverting to ragged-right under 680px where justify always breaks up.
- All twelve service tiles now carry a distinct photo; three were previously duplicated.
- Free pickup: the "jobs above RM500" condition was removed everywhere, per the edit list.
