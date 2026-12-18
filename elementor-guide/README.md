# YKL Mac Fix — Elementor build pack

Everything needed to rebuild the approved YKL Mac Fix design in WordPress with Elementor.
32 pages. Reference build: **https://shazwan-mysense.github.io/ykl-new/**

Start with the PDF. The folders below are the materials it tells you to use.

| Folder / file | What it is | Used in |
|---|---|---|
| **YKL Mac Fix - Full site - Elementor build guide.pdf** | The build guide. 35 numbered steps, 26 pages, with a picture of each block. | Read first |
| `1-upload-images/` | 84 pictures, every image the site uses. Upload them all and keep the file names exactly. | Part 1, step 4 |
| `2-copy-text/` | Every word on the site, one file per group of pages, in page order. Search titles and descriptions at the top of each page. | Parts 4–7 |
| `3-code/site-css.css` | The whole look of the site as CSS. Paste into Site Settings → Custom CSS. | Part 1, step 6 |
| `3-code/hero-rotator.js` | The rotating words in the homepage headline. Goes in Elementor → Custom Code. | Part 4, step 15 |
| `guide-build/` | How the guide was made (section screenshots and the fragments they came from). Not needed to build the site. | — |
| `tools/` | The scripts that generate the guide and the copy files. Re-run `python3 tools/guide.py` after editing. | — |

## How the 31 pages break down

26 of them are one of four layouts, so you build four pages carefully and duplicate.

| Build | Count |
|---|---|
| Header + footer templates | all 32 |
| "5 easy steps" saved section | 20 |
| Closing CTA saved section | 32 |
| Layout A — service page | ×13 |
| Layout B — area page | ×6 |
| Layout C — device page | ×4 |
| Layout D — blog article | ×3 |
| One-offs: home, services, devices, about, contact, blog list | 6 |

## The one thing that will break it

The design lives in `3-code/site-css.css`, and that CSS finds its sections by **CSS Class** on
the container. If a section looks like plain Elementor — square corners, wrong spacing, no colour
— the class on that container is wrong or missing. Check it against the guide before changing
anything else.

## Already settled

The homepage reviews are now real Google reviews, copied word for word. Do not reword them.

## Still open with the client

These are in the copy but not confirmed. Do not invent replacements:

- Which banks / which BNPL provider for the instalment plans.
- Written confirmation of the "Apple Genuine Parts" wording.
