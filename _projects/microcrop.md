---
layout: page
title: MicroCrop
description: A venture exploring technology-enabled climate risk and parametric agricultural insurance for smallholder farmers.
img: assets/img/projects/microcrop.svg
og_image: /assets/img/og/microcrop.png # 1200x630 PNG: social scrapers do not render SVG
importance: 1
featured: true
category: "Climate & environment"
kind: Venture
domain: Climate risk
role: Co-founder
stage: In development
stack: [Climate data, Parametric models, Insurance product design]
site: https://www.microcrop.app/
logo: assets/img/logos/microcrop-logo.webp
toc:
  sidebar: left
---

<p class="brand-plate"><img src="{{ '/assets/img/logos/microcrop-logo.webp' | relative_url }}" alt="MicroCrop logo" loading="eager"></p>

<span class="eyebrow">Climate risk · Parametric insurance · Financial inclusion</span>

MicroCrop is a venture I co-founded, exploring how technology, climate data and parametric models
can widen access to financial protection for smallholder farmers.

<table class="fact-table">
  <tr><th>Stage</th><td>Venture in development. The product is being built; nothing described here is operating commercially yet.</td></tr>
  <tr><th>My role</th><td><strong>Co-founder</strong> — problem and product definition, technical architecture, and the venture’s engineering direction. Co-founded with Mary Wangui.</td></tr>
  <tr>
    <th>Milestones</th>
    <td>
      <a href="https://www.plgenesis.com/modular-worlds">PL_Genesis: Modular Worlds</a> (Protocol Labs, 2025) &mdash;
      1st Place, Fresh Code; 2nd Place, WeatherXM track.<br>
      <a href="https://www.founders-forge.xyz/">Founders Forge</a> Cohort 1, an accelerator by Protocol Labs.<br>
      <a href="https://founderschool.build/">Founder School</a>, an equity-free programme for early-stage founders.<br>
      Selected into the <strong>BimaLab Insurtech Accelerator 2026&ndash;2027 cohort</strong>, powered by ZEP-RE.
    </td>
  </tr>
  <tr><th>Focus</th><td>Climate risk, agricultural resilience, parametric insurance, financial inclusion.</td></tr>
  <tr><th>Site</th><td><a href="https://www.microcrop.app/">microcrop.app</a></td></tr>
</table>

<div class="note-box" markdown="1">
**On what is and isn't live.** MicroCrop is pre-commercial. The insurance products, data integrations
and payout mechanics described on this page are the direction the venture is building toward, not
capabilities that exist in production today. The accelerator milestones are externally verifiable
and are listed as exactly that — a place in a programme is access to mentorship and an ecosystem,
not funding, investment or traction.
</div>

## The problem

Agriculture across much of Africa is directly exposed to weather. A season turns on when the rain
arrives, how long it stays and how hard it falls, and those patterns have become harder to rely on.
For a smallholder farmer, one bad season is not a line item — it is school fees, the next planting,
and whether a loan can be serviced.

Conventional crop insurance struggles to reach that farmer. It depends on individual loss assessment:
somebody visits the farm, inspects the damage and adjudicates a claim. On small plots spread over a
wide area, the cost of assessing a claim can approach the value of the claim itself. The result is a
market that is technically available and practically out of reach, and a large population carrying
weather risk entirely on their own balance sheet.

## Parametric insurance as an approach

Parametric cover changes what is being insured. Instead of paying against an assessed loss, the
policy pays against a measured index — rainfall below a threshold over a defined window, for example,
within a defined area. If the index crosses the trigger, the payout follows.

What that buys you:

- **No individual loss assessment.** The expensive step disappears, which is what makes small policies
  economically possible.
- **Speed.** Settlement can follow the data rather than a queue of site visits, which matters when
  the money is needed for replanting and not six months later.
- **Transparency.** The farmer can know the trigger in advance. The contract is a rule, not a judgement.

What it costs you, and this is the honest part: **basis risk**. The index can say the season was fine
when a particular farm was not, or the reverse. Narrowing that gap — better-resolved data, triggers
designed around the crop and the locality rather than a region-wide average — is the actual
engineering problem in this space, and it is most of the work.

## The role of data

Parametric products are only as good as the measurements underneath them. The resolution of the data
sets the resolution of the product: coarse inputs force conservative triggers and wide basis risk,
while denser, more local observation allows triggers that track what a specific area actually
experienced.

This is also why I started [Nimba]({{ '/projects/nimba/' | relative_url }}). Reliable localized
environmental data is a dependency for products like this, and I would rather understand the
instrument than treat the reading as given.

<div class="note-box" markdown="1">
**Nimba is a separate project.** It is its own product initiative with its own roadmap, not a MicroCrop
feature or an integration that exists today. The two share a founder and a problem domain; that is the
extent of the relationship at present.
</div>

## Product direction

The thesis MicroCrop is testing: parametric cover becomes genuinely accessible when the index is
local enough to be fair, the product is distributed through channels farmers already use, and the
payout path is fast enough to matter within a season. Each of those is a real piece of work —
risk modelling, partnerships and regulation, and payments infrastructure respectively — and the
venture is early in all three.

## Where it stands

Four milestones mark the path so far, and they are different kinds of signal.

**[PL_Genesis: Modular Worlds](https://www.plgenesis.com/modular-worlds)** is where MicroCrop began.
Protocol Labs' global Summer 2025 hackathon ran across foundational internet infrastructure,
decentralized systems and emerging technologies, and we built MicroCrop there. It took **1st Place
in Fresh Code** and **2nd Place in the WeatherXM track** &mdash; the second of those is the one that
mattered for where this went next, because WeatherXM is weather data, which is the raw material a
parametric product runs on.

**[Founders Forge](https://www.founders-forge.xyz/) Cohort 1**, an accelerator by Protocol Labs, is
where the work stopped being a hackathon project and started being a company. The programme supports
early-stage technology startups with hands-on acceleration, mentorship, strategic guidance,
ecosystem access and help with product direction and go-to-market development. Its site lists
MicroCrop among the Cohort 1 teams and names Mary Wangui and me as co-founders. That cohort is where
the product, business-model and market questions first got worked through properly rather than
assumed.

**[Founder School](https://founderschool.build/)** came at the stage where the venture needed
structure more than it needed code. It is a ten-week, cohort-based, equity-free programme for
early-stage founders, built around seven modules running from value proposition and market
validation through MVP, fundraising, go-to-market and founder agreements, each ending in a workbook
and written feedback. The useful part was being made to write things down: a business model you have
to submit is harder to hand-wave than one you carry around in your head.

**The BimaLab Insurtech Accelerator 2026–2027 cohort, powered by ZEP-RE**, is the current one.
BimaLab is an insurtech accelerator and ZEP-RE is a reinsurer, which makes it a useful place to
pressure-test underwriting assumptions against people who price risk for a living. That is the part
I care most about: the engineering side of a parametric product is tractable, and the insurance side
is where a venture like this is proven or disproven.

None of them is a result. They are rooms where the venture gets taken apart by people who know more
than we do, which is the point. The milestones are listed in full on the
[recognition page]({{ '/recognition/' | relative_url }}).

## What I've taken from it

That the hardest problems here are not software problems. Writing a trigger evaluator is a weekend.
Choosing a trigger that is fair to a farmer and acceptable to a reinsurer is the whole venture. It
has pushed me to spend much more time in the problem domain than I used to, and to be far more
careful about the difference between what a system can compute and what it can justify.

Co-founding it also changed how I work. A venture is not a repository with ambitions: there are
decisions that are not mine alone, a market that does not care how elegant the architecture is, and
a weekly obligation to be honest about what is actually true. I would not have learned that from
building it by myself.
