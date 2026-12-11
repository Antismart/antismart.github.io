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

Everything above is done in this repo. What follows is not, and cannot be: it lives in accounts
only you can sign into. It is ordered by what moves the needle, so working top-down is the right
order. Staying on `antismart.github.io` is a deliberate choice; `url` and `baseurl` are already set
for it, so no code change is needed unless that changes.

#### 1. Search Console and Bing (about 10 minutes, do this first)

Nothing else can be measured until a search engine is reporting on the site.

1. [Google Search Console](https://search.google.com/search-console) → **Add property** → the
   **URL prefix** box (not Domain — that needs DNS you do not control on `github.io`) →
   `https://antismart.github.io/`
2. Choose **HTML tag** as the verification method and copy only the `content="..."` value.
3. Paste it into `google_site_verification` in `_config.yml`, then build and deploy
   (`bin/deploy`, or the manual `gh-pages` route under [Deploying](#deploying)). One line is the
   whole change — the tag then renders in the `<head>` of all 27 pages.
4. Back in Search Console, click **Verify**.
5. **Sitemaps** → submit `sitemap.xml`. It is already live and lists 26 URLs.
6. For [Bing Webmaster Tools](https://www.bing.com/webmasters), **import the verified Google
   property** rather than adding the site by hand: sign in, choose the Google Search Console import,
   authorise read access and pick `https://antismart.github.io/`. It arrives already verified and
   brings the sitemap with it. This is the route chosen for this site, which is why
   `bing_site_verification` in `_config.yml` is **deliberately empty** — the import needs no meta
   tag, so an unset value there is not an oversight. It depends on the Google property existing
   first, so finish steps 1–5 before trying it. The manual route stays available: add the site by
   hand, pick **HTML Meta Tag**, and put the `content` value in `bing_site_verification`.

Keep Google's ID in `_config.yml` afterwards: removing a verification tag un-verifies the property
at the next recheck. Indexing takes days to weeks — there is no way to make it instant.

#### 2. Link back from the profiles the site claims

The JSON-LD on the home page asserts GitHub, LinkedIn and X as `sameAs`. That is a one-way claim
until each profile links back; the matching pair is what lets a search engine treat all four as one
person, and it is the difference between ranking for "Moses Timbwa" and being invisible behind the
name. As of the last check, none of them pointed here.

- [ ] **GitHub** → Profile → Edit profile → **Website**: `https://antismart.github.io`. The
      quickest and strongest single link available, on a domain search engines crawl constantly.
      The field is empty. (The local `gh` token lacks the `user` scope, so this one cannot be
      scripted — it is a UI edit.) While there, the **bio** reads "software engineer " and
      `twitter_username` is unset; both are worth filling.
- [ ] **LinkedIn** → website / featured link
- [ ] **X** → profile website field

#### 3. Link from the ventures

A link from a real content domain is worth more than a profile field, and these are the only such
domains you control.

- [ ] **techcurrent.tech** → author byline or about page. The most valuable of the four: a live
      publication with topical overlap.
- [ ] microcrop.app, peoplemarkets.xyz and the Nimba site → team or about links

#### 4. Pre-warm the social caches

Paste a page URL into the [X Card Validator](https://cards-dev.twitter.com/validator) and the
[LinkedIn Post Inspector](https://www.linkedin.com/post-inspector/). Both need you signed in, and
both cache on first fetch — so doing this before you share means the first share renders the card
instead of a bare link. Worth doing for `/`, `/consulting/` and each project page.

#### 5. Publish

The long-term lever, and the only one without a ceiling. The posts in `_posts/` are outlines; one
finished piece on a topic people actually search does more for discovery than items 1–4 combined.
The consulting page is the one most likely to earn search traffic with intent behind it.

**Analytics** is off, and is not SEO — Search Console reports what search engines see, which is the
part that matters here. If you want traffic numbers too, `_config.yml` supports Google, Cronitor,
Pirsch, Openpanel, Cloudflare and Simple Analytics; add an ID to switch one on.

Two things worth knowing. `site.description` must stay a **single-line** value in `_config.yml`: a
folded `>` block keeps a trailing newline, and that used to land inside the JSON-LD string and
invalidate it. And keep descriptions under ~160 characters so search results show them whole.

---

## Credits

- Theme: [al-folio](https://github.com/alshedivat/al-folio) by Maruan Al-Shedivat and contributors (MIT).
- Typefaces: Newsreader, Inter and JetBrains Mono via Google Fonts.
