# YKL Mac Fix — build pack

The approved design, rebuilt in WordPress with Elementor + SenseBuild.
32 pages. The approved design: **https://shazwan-mysense.github.io/ykl-new/**
Staging: **https://wordpress-1418972-6848036.cloudwaysapps.com/**

## Where the build is up to

| | Done | Left |
|---|---|---|
| Site setup, colours, fonts, look-and-motion CSS | ✅ | |
| All 84 pictures uploaded | ✅ | |
| Header and footer templates | ✅ | |
| Home page | ✅ matches the design exactly | |
| The other 31 pages | | **this is the job** |

Start with the PDF. Part 2 is the method and Part 3 is the settings for every block —
between them they are most of the job.

| Folder / file | What it is | Used in |
|---|---|---|
| **YKL Mac Fix - Build guide - remaining 31 pages.pdf** | The build guide. 48 steps. | Read first |
| `1-upload-images/` | The 84 pictures. **Already uploaded** — kept here as the originals. | — |
| `2-copy-text/` | Every word on the site, one file per group of pages, in build order. Search titles and descriptions at the top of each page's part. | Parts 4–7 |
| `3-code/site-css.css` | The look and the motion — colours, corners, shadows, hovers, scroll animations. No layout. **Already on staging** in Site Settings → Custom CSS. Reference only. | — |
| `3-code/hero-rotator.js` | The rotating words in the home page headline. Already live inside Custom code 82. | — |
| `tools/blocks.json` | The measured settings behind every table in Part 3. Regenerate with `python3 tools/blockref.py`. | — |
| `guide-build/`, `tools/` | How the guide is generated. Re-run `python3 tools/guide.py` after editing. | — |

## How the 31 pages break down

26 of them are one of four layouts, so you build four pages carefully and duplicate.

| Build | Count |
|---|---|
| Layout A — service page | ×13 |
| Layout B — area page | ×6 |
| Layout C — device page | ×4 |
| Layout D — blog article | ×3 |
| One-offs: services, devices, about, contact, blog list | 5 |

## The one thing to get right

Layout lives in Elementor's **left panel** — direction, gap, padding, width, columns —
and the numbers to type are in Part 3 of the guide, measured off the approved design at
1440, 820 and 390. The **CSS Class** box adds only the look: colours, corners, shadows,
hovers and the scroll animations.

So there are two different symptoms, and they have different causes:

| What you see | What it is |
|---|---|
| Right spacing, no colour or corners | Wrong or missing CSS Class |
| Right colour, wrong spacing | The panel settings were not typed in |

Third most common, and not your fault: your change is live but you are looking at a cached
copy. Purge all cache from the black bar, then Shift-Reload.

> **Note.** An earlier version of this pack said the opposite — that the panel does nothing
> and the class does everything. That was true of the first build and is no longer true.
> Throw that copy away.

## Already settled

The homepage reviews are real Google reviews, copied word for word. Do not reword them.

## Still open with the client

In the copy but not confirmed. Do not invent replacements:

- Which banks / which BNPL provider for the instalment plans.
- Written confirmation of the "Apple Genuine Parts" wording.

## Not installed yet

There is **no SEO plugin** on the staging site, so the search titles and descriptions in the
copy files have nowhere to go yet. Ask before installing one.
