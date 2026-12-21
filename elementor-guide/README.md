# YKL Mac Fix — build pack

The approved design, rebuilt in WordPress with Elementor + SenseBuild.
32 pages. The approved design: **https://shazwan-mysense.github.io/ykl-new/**
Staging: **https://wordpress-1418972-6848036.cloudwaysapps.com/**

## Where the build is up to

| | Done | Left |
|---|---|---|
| Site setup, colours, fonts, CSS | ✅ | |
| All 84 pictures uploaded | ✅ | |
| Header and footer templates | ✅ | |
| Home page | ✅ matches the design exactly | |
| The other 31 pages | | **this is the job** |

Start with the PDF. Part 2 is the part that matters — this site is not built the way
Elementor normally works.

| Folder / file | What it is | Used in |
|---|---|---|
| **YKL Mac Fix - Build guide - remaining 31 pages.pdf** | The build guide. 27 steps, 21 pages. | Read first |
| `1-upload-images/` | The 84 pictures. **Already uploaded** — kept here as the originals. | — |
| `2-copy-text/` | Every word on the site, one file per group of pages, in build order. Search titles and descriptions at the top of each page's part. | Parts 3–6 |
| `3-code/site-css.css` | The whole design as CSS. **Already on staging** as Custom code 57. Here for reference only. | — |
| `3-code/elementor-reset.css` | What makes Elementor stop fighting that CSS. **Already on staging** as Custom code 61. | — |
| `3-code/hero-rotator.js` | The rotating words in the home page headline. Already live inside Custom code 82. | — |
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

## The one thing that will break it

The design finds its sections by the **CSS Class** on each container. The padding, gap and
alignment boxes in Elementor's left panel **do nothing** on these pages. If a section looks
like plain Elementor — square corners, wrong spacing, no colour — the class on that
container is wrong or missing. Check that before you change anything else.

Second most common: your change is live but you are looking at a cached copy. Purge all
cache from the black bar, then Shift-Reload.

## Already settled

The homepage reviews are real Google reviews, copied word for word. Do not reword them.

## Still open with the client

In the copy but not confirmed. Do not invent replacements:

- Which banks / which BNPL provider for the instalment plans.
- Written confirmation of the "Apple Genuine Parts" wording.

## Not installed yet

There is **no SEO plugin** on the staging site, so the search titles and descriptions in the
copy files have nowhere to go yet. Ask before installing one.
