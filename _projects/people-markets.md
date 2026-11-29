---
layout: page
title: People Markets
description: A venture exploring how public figures, trends and real-world developments can be represented through data-driven markets.
img: assets/img/projects/people-markets.svg
og_image: /assets/img/og/people-markets.png # 1200x630 PNG: social scrapers do not render SVG
importance: 3
featured: true
category: "Markets & financial technology"
kind: Venture
domain: Social data &amp; markets
role: Co-founder
stage: Beta — practice credits only
stack: [TypeScript, React, Node.js, PostgreSQL, Market data]
site: https://peoplemarkets.xyz/
logo: assets/img/logos/people-markets-logo.webp
toc:
  sidebar: left
---

<p class="brand-plate is-wide"><img src="{{ '/assets/img/logos/people-markets-logo.webp' | relative_url }}" alt="People Markets logo" loading="eager"></p>

<span class="eyebrow">Social data · Market simulation · In beta</span>

People Markets is a venture I co-founded with Benaiah Wepundi, exploring a different approach to interactive markets, where
public figures, trends and real-world developments can be represented through data-driven market
experiences.

<table class="fact-table">
  <tr><th>Stage</th><td>Beta. The product runs on <strong>practice credits</strong> — paper trading — while we gather feedback and keep building.</td></tr>
  <tr><th>My role</th><td><strong>Co-founder</strong> — product direction, front end, backend services, data integration. Co-founded with Benaiah Wepundi.</td></tr>
  <tr><th>Focus</th><td>Public-figure markets, data-driven pricing concepts, product iteration with real users.</td></tr>
  <tr><th>Site</th><td><a href="https://peoplemarkets.xyz/">peoplemarkets.xyz</a></td></tr>
</table>

<div class="note-box" markdown="1">
**Practice credits, not real money.** Everything in the beta is paper trading. There is no real-money
trading, and this page makes no claim about user numbers, volume, revenue or integrations. What
exists is a beta product and a feedback loop with the people using it.
</div>

## The idea

A lot of what people already do informally is market behaviour. They form views about whether
someone's influence is rising, whether a trend has peaked, whether a development has been priced into
the general mood — and then they argue about it. Those views are rarely written down, never scored,
and never settled.

People Markets asks whether those views can be expressed as positions in a market connected to
public information and measurable real-world activity, and whether the resulting prices are more
interesting than the arguments.

## What it is not

The nearest neighbour in people's minds is usually a creator-token platform, and the distinction
matters:

- **A creator token is an asset issued by a person.** Its value is tied to that person's willingness
  to support it, and the relationship runs through them.
- **A People Markets market is a view on public information.** The subject does not issue anything,
  is not a counterparty, and does not need to participate. The market is about observable, public
  activity — it is closer in spirit to a prediction market than to a fan token.

That difference drives the engineering. If pricing is meant to track public signal rather than
issuance, then the data layer — what counts as a signal, how often it updates, how it resists being
gamed — is the product, not a feature of it.

## Building it

The work splits roughly three ways.

**The data layer.** Deciding which public signals are legible and durable enough to build on, getting
them in reliably, and handling the ordinary realities of third-party data: rate limits, backfills,
sources that change shape without warning. Designing for a source going quiet is not an edge case
here; it is Tuesday.

**The market mechanics.** How a market opens, how a price moves, what a position means and how it
resolves. Running on practice credits has been genuinely useful for this — mechanics can be changed
while they are still being learned, which is not true once real money is involved.

**The product surface.** Markets are information-dense by nature, and the usual failure is a screen
that looks serious and tells you nothing. Most of the front-end work has gone into making a position
and its reasoning legible at a glance.

## Beta and iteration

Shipping to beta changed what I was working on. Things I assumed needed explaining turned out to be
obvious, and things I thought were self-evident turned out not to be. The loop since has been small
changes informed by how people actually move through the product, rather than larger changes informed
by how I imagined they would.

Keeping it on practice credits during this phase is deliberate. It keeps the product in a state where
it can still be wrong about something fundamental and change.

## What I've taken from it

That a market is a user-experience problem before it is a financial one. And that launching early in
a deliberately limited form — clearly labelled, no real money, no pretence of being finished — buys
you more honest feedback than a longer private build ever did.
