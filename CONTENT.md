# Editing the site

Day-to-day content tasks, each one self-contained. Nothing here needs you to touch the theme.

Run `bundle exec jekyll serve` while you work — the site rebuilds on save (except for `_config.yml`,
which needs a restart).

---

## Add a project

Create `_projects/<slug>.md`. The file name becomes the URL: `/projects/<slug>/`.

```markdown
---
layout: page
title: Project name
description: One sentence. This is the card summary and the meta description.
img: assets/img/projects/<slug>.svg # card image; omit for a card with no image
og_image: /assets/img/projects/<slug>.svg # social preview for this page
importance: 5 # sort order within its category; lower comes first
featured: true # also show it on the home page
category: "Climate & environment" # must match one in _pages/projects.md
kind: Venture # or "Technical project"; shown above the card meta
domain: Short label # shown on the home page card
role: Founder # shown on the projects page card
stage: Prototype # shown on the projects page card
stack: [Thing, Other thing] # first five render as chips
site: https://example.com # optional; adds a "Visit site" link on the card
repo: https://github.com/... # optional; adds a "Repository" link on the card
logo: assets/img/logos/<slug>.webp # optional; shown on a light plate atop the page
toc:
  sidebar: left # sidebar contents, worth it on longer pages
---
```

Then write the body. The four existing pages follow the same spine, and it is worth keeping:
what it is → the problem → what was built → where it stands → what you learned.

Two patterns used throughout:

```html
<table class="fact-table">
  <tr>
    <th>Stage</th>
    <td>Where it actually is.</td>
  </tr>
</table>
```

```html
<div class="note-box" markdown="1">**Scope.** What is not built yet, said plainly.</div>
```

**Categories.** The headings on the projects page come from `display_categories` in
`_pages/projects.md`. A project whose `category` matches none of them won't appear — add the
heading there first.

**Images.** Cover art lives in `assets/img/projects/` and is what appears on the cards. SVG is
preferred there: it stays sharp, needs no build step, and keeps the page light.

**Logos.** A venture's own logo goes in `assets/img/logos/` and is referenced by `logo:` in the
front matter. It renders inside `.brand-plate`, a white card, because the supplied marks have white
backgrounds and would otherwise show as a white box on the dark theme. Add `is-wide` to the plate
in the page body for landscape marks &mdash; see `_projects/nimba.md`. If you ever get versions with
transparent backgrounds, drop the white from `.brand-plate` in `assets/css/main.scss`. For screenshots or photos, add the file as `.png` / `.jpg`,
set `imagemagick.enabled: true` in `_config.yml`, and install ImageMagick locally.

---

## Publish a post

Create `_posts/YYYY-MM-DD-<slug>.md`. The date in the file name sets the publish date and the URL
(`/blog/YYYY/<slug>/`).

```markdown
---
layout: post
title: The title
date: 2026-11-29
description: One sentence, used in the list and as the meta description.
tags: [engineering, product]
categories: [notes]
---
```

Reading time is calculated automatically. Code blocks are highlighted — use a language tag:

````markdown
```ts
const x: number = 1;
```
````

### Drafts

The posts currently on the site carry `status: draft` in their front matter. That adds a **draft**
badge in the listing and nothing else — the post is live and indexed. When a piece is finished:

1. Delete the `status: draft` line.
2. Delete the `> **Draft.** …` blockquote at the top.
3. Rename the file so its date is the real publication date.

For something you don't want published at all, put it in `_drafts/` without a date in the file name;
it only renders with `bundle exec jekyll serve --drafts`.

### Tags shown on the writing page

`display_tags` in `_config.yml` controls the tag strip at the top of `/blog/`. Tags not listed there
still work and still get their own archive page — they just aren't advertised.

---

## Update experience

Everything is in `_data/experience.yml`, split into `roles:` (professional) and `community:`.

```yaml
- role: Job title
  org: Organisation
  url: https://example.com # optional; omit and the name renders as plain text
  when: "Mar 2024 — Present" # free text; leave "" and no date line renders
  current: true # fills in the timeline dot
  order: 10 # sort order, lowest first
  summary: >
    One or two sentences.
```

The dates currently ship empty. Fill each `when:` in, then renumber `order:` so the newest role has
the lowest number.

---

## Add an achievement

`_data/recognition.yml` drives the `/recognition/` page.

```yaml
- title: Programme or event name
  org: Who runs it
  url: https://example.com # optional; omit and the title renders as plain text
  when: "2025" # free text; omit and no date renders
  kind: Hackathon # or Accelerator, Award, ...
  venture: MicroCrop # optional; names the venture this belongs to
  order: 10 # sort order, lowest first
  results: # optional; renders as outlined chips
    - "1st Place &mdash; Fresh Code"
  summary: >
    What the programme or event is, and what actually happened.
```

Four rules this file is written to, worth keeping:

- A hackathon placement stays attached to the **project and team** that was submitted, not to you
  personally.
- An accelerator entry describes the **venture's** participation, not a personal award. `venture:`
  exists for exactly that.
- No prize amounts, cohort sizes, judging details or impact claims unless you can point at a source.
- Taking part in a programme is never described as funding, investment or commercial success. The
  callout at the bottom of the page says so in as many words — leave it there.

The short strip on the home page is written by hand in `_pages/home.md` rather than generated, so add
a line there too if a new entry deserves front-page space.

## Update skills

`_data/skills.yml` — a list of groups, each with a name and its items:

```yaml
- group: Programming languages
  items: [TypeScript, Rust]
```

No proficiency levels, by design. A percentage next to "Rust" tells a reader nothing they can act on,
and the project pages do that job properly.

---

## Update the CV

`_data/cv.yml`, in [RenderCV](https://rendercv.com/) format. One file drives both the `/cv/` page and
the generated PDF.

Known section names get purpose-built rendering: `Education`, `Experience`, `Volunteer` (merged into
Experience on the page), `Awards`, `Publications`, `Skills`, `Languages`, `Interests`, `Certificates`,
`Projects`, `References`. Any other section name renders generically from entries shaped as
`- bullet: "..."` or `- label: "..."` / `details: "..."` — which is how **Selected Achievements**
works.

The three ventures sit under **Experience**, as `company` / `position` entries, not under
`Projects` — founding a company is experience, and the plugin only gives rich formatting to section
names it recognises (a section called `Ventures` renders as an empty card). `Projects` holds the
technical work.

Two things to know:

- An empty string still renders as a blank row. To leave something out, comment the key out or
  delete it rather than setting it to `""`.
- Pushing a change to this file on the default branch triggers `.github/workflows/render-cv.yml`,
  which regenerates the PDF into `assets/rendercv/rendercv_output/`. Styling for the PDF lives in
  `assets/rendercv/design.yaml`.

---

## Change contact details

`_data/socials.yml`. Each link renders only when its key has a value, so adding `email:` makes the
email row appear on `/contact/` and in the home page link list with no other edits. The plugin
supports many more networks than are listed — see
[jekyll-socials](https://github.com/george-gca/jekyll-socials).

---

## Change the look

`assets/css/main.scss`, in the section marked **BRAND LAYER**. The tokens at the top drive
everything else:

```scss
:root {
  --brand-paper: #fbfaf8; // page background
  --brand-ink: #15181c; // body text
  --brand-accent: #10705f; // links, active nav, accents
  --brand-flag: #b0552c; // draft badges, caution notes
  --brand-serif: "Newsreader", Georgia, serif; // headings
  --brand-sans: "Inter", ...; // body
  --brand-mono: "JetBrains Mono", ...; // labels, metadata
}
```

`html[data-theme="dark"]` just below redefines the same tokens for dark mode. Change a value in both
places and the whole site follows.

Switching typefaces also means updating the Google Fonts URL under
`third_party_libraries.google_fonts` in `_config.yml`.

For a style that applies to a single page only, put it in that page's front matter instead:

```yaml
_styles: >
  .my-thing { color: red; }
```

---

## Update the home page

`_pages/home.md`:

- **Hero** — statement, paragraph, buttons and links are plain markup in the `.hero` block.
- **Currently** — the `<dl class="currently">` block. It states what is being worked on, deliberately
  rather than claiming availability. Edit the three rows as things change; add or remove `<dt>`/`<dd>`
  pairs freely.
- **Selected work** — pulls in every project with `featured: true`, sorted by `importance`. No edit
  needed here; set the flag on the project instead.
- **Social preview** — `assets/img/og-default.png` (1200×630) is what gets shown when a link to the
  site is shared. `assets/img/og-default.svg` is the source; re-export after editing.

---

## Things worth keeping

The site is written to be accurate about stage. Every project says whether it is a venture in
development, a prototype, a beta or an experiment, and the `note-box` callouts spell out what is
_not_ built. That is the most valuable thing on these pages for anyone deciding whether to work with
you — it is worth more than another adjective, and it is easy to erode one edit at a time.
