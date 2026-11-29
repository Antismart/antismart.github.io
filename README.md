# Moses Timbwa — personal website

The source for my personal site: engineering work, the ventures I'm building, writing, and a CV.

Built on [al-folio](https://github.com/alshedivat/al-folio) (v1.x), a Jekyll starter whose runtime
lives in versioned gems. MIT licensed, same as the upstream project — see [LICENSE](LICENSE).

---

## Quick start

```bash
bundle install
```

```bash
npm ci
```

```bash
bundle exec jekyll serve
```

The dev server runs at <http://localhost:4000/>. `baseurl` is blank in `_config.yml`, so there is no
path prefix — do **not** pass `--baseurl /al-folio` (that is upstream al-folio's own setting, not
this site's).

### One environment gotcha

Ruby picks its default text encoding from the shell locale. With no locale set it falls back to
US-ASCII, and some of the al-folio tooling then raises `invalid byte sequence in US-ASCII` when it
scans content files. If you hit that, set a UTF-8 locale:

```bash
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
```

The deploy workflow already pins this, so CI is unaffected.

---

## Where everything lives

| What you want to change                    | File                                                 |
| ------------------------------------------ | ---------------------------------------------------- |
| Name, tagline, URL, SEO defaults, features | `_config.yml`                                        |
| Email, GitHub, LinkedIn, X handles         | `_data/socials.yml`                                  |
| Home page (hero, "currently", featured)    | `_pages/home.md`                                     |
| About                                      | `_pages/about.md`                                    |
| Project index page                         | `_pages/projects.md`                                 |
| A project                                  | `_projects/<name>.md`                                |
| Experience timeline                        | `_data/experience.yml`                               |
| Technical skills                           | `_data/skills.yml`                                   |
| Achievements and recognition               | `_data/recognition.yml`                              |
| Venture logos                              | `assets/img/logos/`                                  |
| Writing index                              | `_pages/blog.md`                                     |
| A post                                     | `_posts/YYYY-MM-DD-<slug>.md`                        |
| CV (and the generated PDF)                 | `_data/cv.yml`                                       |
| Contact                                    | `_pages/contact.md`                                  |
| Colors, type, components                   | `assets/css/main.scss` (the **BRAND LAYER** section) |
| Images, diagrams, social preview           | `assets/img/`                                        |

[`CONTENT.md`](CONTENT.md) is the step-by-step guide for day-to-day edits — adding a project, publishing
a post, updating the CV.

---

## Fill these in

A few values were deliberately left blank rather than guessed. Each one is marked `TODO` in the file:

1. **`_data/experience.yml`** — every `when:` is empty. Fill in real dates and reorder `order:` so the
   list reads newest-first.
2. **`_data/cv.yml`** — the commented-out `Education` section and all `start_date` / `end_date` values.
3. **`_config.yml`** — `url`, if you move to a custom domain.
4. **`_data/recognition.yml`** — the PL_Genesis entry carries a `todo:` note: add the name of the
   project your team submitted, the submission link, and the official winner announcement or
   certificate. Until those exist the page states the placements as team results without naming the
   submission, which is the accurate version.
5. **`assets/img/profile.svg`** — a monogram placeholder. Drop in a real photo (`profile.jpg`) and
   point `profile.image` in `_pages/home.md` at it. If you add raster images, also set
   `imagemagick.enabled: true` in `_config.yml` and install ImageMagick (`brew install imagemagick`)
   so responsive WebP variants get generated.

---

## Deploying

The site is live at **<https://antismart.github.io>**, served from the `gh-pages` branch of
`Antismart/antismart.github.io`.

### Current state: Actions is blocked, so deploys are manual

`.github/workflows/deploy.yml` is meant to build on every push to `main` and push the result to
`gh-pages`. **It cannot run right now** — GitHub reports _"the job was not started because your
account is locked due to a billing issue"_, which fails every workflow in the account a few seconds
after it starts. Clear that in [GitHub billing settings](https://github.com/settings/billing) and
the automated deploy starts working with no changes to this repo.

Note also that GitHub's own built-in Jekyll builder cannot build this site: al-folio v1 runs on the
`al_*` gems, which the Pages builder does not allow. The Pages source must stay on the `gh-pages`
branch holding pre-built output, never "main / Jekyll".

**To deploy by hand in the meantime**, from a clean `main`:

```bash
LANG=en_US.UTF-8 JEKYLL_ENV=production bundle exec jekyll build && touch _site/.nojekyll
```

Then publish `_site/` to the `gh-pages` branch — `bin/deploy` automates exactly this. The
`.nojekyll` file matters: without it GitHub tries to run Jekyll over the already-built output and
the site breaks.

### GitHub Pages settings

`.github/workflows/deploy.yml` builds on every push to `main`/`master`, purges unused CSS, and pushes
the result to the `gh-pages` branch.

1. Push this repo to GitHub. The working copy here is a shallow clone of al-folio, and its git
   remote has been renamed `upstream` so nothing is ever pushed to the template by accident. Add
   your own repo as `origin` and push to that:

   ```bash
   git remote add origin https://github.com/<you>/<repo>.git
   ```

   If you would rather start from a clean history, delete the `.git` directory and `git init` fresh.

2. **Settings → Pages → Source**: _Deploy from a branch_, branch `gh-pages`, folder `/ (root)`.
   (Already set.)
3. **Settings → Actions → General → Workflow permissions**: _Read and write permissions_.
   (Already set.)
4. Set `url` and `baseurl` in `_config.yml` to match where it lands:
   - user site, repo named `<user>.github.io` → `url: https://<user>.github.io`, `baseurl: ""`
   - project site, repo named `website` → `url: https://<user>.github.io`, `baseurl: /website`
   - custom domain → `url: https://yourdomain.com`, `baseurl: ""`, plus a `CNAME` file at the repo
     root containing just the domain (it is already in `keep_files`, so the build won't delete it).

### Anywhere else

`bundle exec jekyll build` writes a static site to `_site/`. Serve that directory with any static
host — Netlify, Vercel, Cloudflare Pages, S3, nginx.

### The CV PDF

`.github/workflows/render-cv.yml` runs [RenderCV](https://rendercv.com/) over `_data/cv.yml` whenever
it changes on the default branch, and commits the PDF to `assets/rendercv/rendercv_output/`.

RenderCV validates its input, so **it will fail until the `TODO` fields in `_data/cv.yml` are filled
in** — it rejects empty dates and an empty email. Fill those in first; the `/cv/` web page renders
fine either way. After the first successful run, set `cv_pdf:` in `_pages/cv.md` to the generated
path (`/assets/rendercv/rendercv_output/Moses_Timbwa_CV.pdf`) to add a download button to the CV
page. Until then there is no download link, by design — the page never points at a file that
doesn't exist.

---

## Checks before you push

```bash
npx prettier . --write && npm run lint:prettier
```

```bash
npm run lint:style-contract && bundle exec jekyll build
```

```bash
LANG=en_US.UTF-8 bundle exec al-folio upgrade audit --no-fail
```

### Upgrading the theme gems

Runtime (layouts, includes, Sass, JS) comes from the `al_*` gems pinned in `Gemfile`. This site keeps
**two** local overrides of gem files, both recorded in `.al-folio-overrides.yml`:

| File                        | Why                                                                                                |
| --------------------------- | -------------------------------------------------------------------------------------------------- |
| `assets/css/main.scss`      | Re-exports the gem's own entry point, then appends the `BRAND LAYER`.                              |
| `_includes/metadata.liquid` | SEO fixes the gem does not make — see [SEO](#seo). Each divergence is marked `LOCAL:` in the file. |

After bumping a gem version, review both:

```bash
LANG=en_US.UTF-8 bundle exec al-folio upgrade overrides diff assets/css/main.scss
```

```bash
LANG=en_US.UTF-8 bundle exec al-folio upgrade overrides diff _includes/metadata.liquid
```

Reconcile anything upstream changed, then acknowledge each file:

```bash
LANG=en_US.UTF-8 bundle exec al-folio upgrade overrides accept _includes/metadata.liquid
```

`test/style_contract.js` carries one local change for the same reason. Upstream forbids any file
under `_includes/`, `_layouts/` or `_sass/`, because the starter repo must never own gem territory —
a rule `AGENTS.md` scopes to upstream's own repo. Here the check instead allows a file under those
paths **only if it is acknowledged in `.al-folio-overrides.yml`**, so an unreviewed copy of a layout
still fails the lint. The rest of `test/` is upstream's and still passes. `npm run test:visual` is
the exception — its snapshots were captured against upstream's demo content, so it will not pass
here and isn't wired into this repo's CI.

## SEO

Configured and verified: unique titles and meta descriptions on every page, canonical URLs,
XML sitemap, Atom feed, `robots.txt`, semantic headings (one `h1` per page) and alt text on every
image.

Social previews use 1200×630 PNGs — `assets/img/og-default.png` site-wide, and a per-project card
in `assets/img/og/`. **Keep these as PNG or JPEG**: no social scraper renders SVG, so an SVG
`og_image` silently produces no preview at all. The `.svg` sources sit next to them for re-export.

Structured data is JSON-LD: a `Person` plus `WebSite` on the home page, `BlogPosting` with
`datePublished`/`dateModified` on posts, and `WebPage` elsewhere. Everything is emitted through
Liquid's `jsonify`, so no content value can break the document.

To re-check after content changes:

```bash
LANG=en_US.UTF-8 bundle exec jekyll build && python3 -c "import re,json,glob,sys; bad=[f for f in glob.glob('_site/**/*.html',recursive=True) for j in re.findall(r'<script type=\"application/ld\+json\">(.*?)</script>',open(f,encoding='utf-8').read(),re.S) if not json.loads(j)]; print('JSON-LD OK')"
```

### Off-page checklist

Everything above is done in this repo. These are the parts that are not, kept here so they do not
get lost. Staying on `antismart.github.io` is a deliberate choice; `url` and `baseurl` are already
set for it, so no code change is needed unless that changes.

**Backlinks from properties you control.** The site's structured data asserts GitHub, LinkedIn and
X as `sameAs`. That is a one-way claim until those profiles link back — the pair is what lets a
search engine treat them as one person. As of the last check none of these pointed here:

- [ ] GitHub profile → website field (it is empty; this is the quickest and one of the strongest)
- [ ] LinkedIn profile → website / featured link
- [ ] X profile → website field
- [ ] techcurrent.tech → author or about-page link (the most valuable of the five: a real content
      domain with topical overlap)
- [ ] microcrop.app, peoplemarkets.xyz and the Nimba site → team or about links

**Search engines.**

- [ ] Verify the property in [Google Search Console](https://search.google.com/search-console) and
      submit `https://antismart.github.io/sitemap.xml`
- [ ] Same in [Bing Webmaster Tools](https://www.bing.com/webmasters)
- [ ] If you verify by meta tag, put the token in `google_site_verification` / `bing_site_verification`
      in `_config.yml` and flip `enable_google_verification` / `enable_bing_verification` to `true`

A new site normally takes a few weeks to index. Nothing here is instant.

**Social previews.** Paste a page URL into the [X Card Validator](https://cards-dev.twitter.com/validator)
and the [LinkedIn Post Inspector](https://www.linkedin.com/post-inspector/). Both need you signed
in, and both pre-warm the cache so a first share renders correctly.

**Analytics** is off. `_config.yml` supports Google, Cronitor, Pirsch, Openpanel, Cloudflare and
Simple Analytics; add an ID to switch one on.

**Publishing** is the long-term lever. The posts in `_posts/` are outlines; a finished piece on a
searchable topic does more for discovery than any of the above.

Two things worth knowing. `site.description` must stay a **single-line** value in `_config.yml`: a
folded `>` block keeps a trailing newline, and that used to land inside the JSON-LD string and
invalidate it. And keep descriptions under ~160 characters so search results show them whole.

---

## Credits

- Theme: [al-folio](https://github.com/alshedivat/al-folio) by Maruan Al-Shedivat and contributors (MIT).
- Typefaces: Newsreader, Inter and JetBrains Mono via Google Fonts.
