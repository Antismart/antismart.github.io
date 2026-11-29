---
layout: page
title: Nimba
description: A venture building weather stations and the environmental data infrastructure behind them.
img: assets/img/projects/nimba.svg
og_image: /assets/img/og/nimba.png # 1200x630 PNG: social scrapers do not render SVG
importance: 2
featured: true
category: "Climate & environment"
kind: Venture
domain: Environmental intelligence
role: Founder
stage: Prototype — hardware in development
stack: [Embedded sensing, Data infrastructure, APIs, Hardware design]
site: https://nimba-puce.vercel.app/
logo: assets/img/logos/nimba-mark.webp
toc:
  sidebar: left
---

<p class="brand-plate is-wide"><img src="{{ '/assets/img/logos/nimba-mark.webp' | relative_url }}" alt="Nimba logo" loading="eager"></p>

<span class="eyebrow">Weather stations · Sensors · Environmental data infrastructure</span>

Nimba is a venture I founded, building environmental monitoring and weather intelligence
infrastructure — the instruments, the data path behind them, and the services that make
the readings useful to somebody else's model.

<table class="fact-table">
  <tr><th>Stage</th><td>Engineering prototype. The first planned commercial product is <strong>Nimba One</strong>, based on the <strong>MC-WS01</strong> engineering model. It is not shipping and has no field-validated performance record.</td></tr>
  <tr><th>My role</th><td><strong>Founder</strong> — product architecture, engineering direction, and the software side of the stack.</td></tr>
  <tr><th>Focus</th><td>Weather station engineering, sensor integration, modular soil monitoring, data infrastructure.</td></tr>
  <tr><th>Measures</th><td>Temperature, humidity, rainfall, wind, and soil parameters via a modular probe.</td></tr>
  <tr><th>Site</th><td><a href="https://nimba-puce.vercel.app/">nimba-puce.vercel.app</a></td></tr>
</table>

<div class="note-box" markdown="1">
**Stage, stated plainly.** Nimba is at the engineering-prototype stage. Nimba One is a *planned*
commercial product built on the MC-WS01 *engineering model*. Nothing on this page should be read as a
claim of commercial deployment, units in the field, or validated measurement accuracy. Where a
capability is designed but not built, it says so.
</div>

## Why build instruments

Localized environmental data is a dependency for a surprising amount of work: agricultural decisions,
climate risk pricing, water management, anything where "what actually happened at this place" is the
question. The further you get from a reference station, the more that data becomes interpolation —
a reasonable guess about a place nobody measured.

For the kind of risk products I am interested in — see
[MicroCrop]({{ '/projects/microcrop/' | relative_url }}) — that gap is not academic. The resolution of
the observation sets a floor under how fair a parametric trigger can be. Nimba exists because I would
rather build the instrument than keep designing around the absence of one.

There is a second reason, and it is practical rather than philosophical. A station that cannot be
serviced locally is a station that stops reporting. Designing for local assembly and local repair is
a durability decision as much as a cost decision.

## The data path

<figure class="figure-plate">
  <img src="{{ '/assets/img/projects/nimba-dataflow.svg' | relative_url }}" alt="Diagram: sensors for temperature, humidity, rainfall, wind and a modular soil probe feed a weather station based on the MC-WS01 engineering model, which uplinks to ingest and storage, which is exposed through an API to risk models and dashboards.">
  <figcaption>The intended path from sensor to consumer. The stages are at different levels of maturity — see the notes below.</figcaption>
</figure>

**Sensing.** Temperature, humidity, rainfall and wind as the core set, with soil monitoring as a
modular addition rather than a fixed part of the mast. Modularity matters here because soil
instrumentation is the part most likely to differ by deployment, and the part most likely to need
replacing.

**The station.** The MC-WS01 engineering model is the current hardware platform: the mast, the sensor
mounting, the power and the logic that turns a set of readings into a record worth uplinking.
Engineering model means exactly that — a working basis for development, not a production unit.

**Infrastructure.** Readings need somewhere to land, a way to be corrected and backfilled when a
station drops out, and an interface for consumers. The software side of this is where most of my own
hands-on work goes.

**The API.** A station that exposes data only through a dashboard is a dead end. The output that
matters is a programmatic one that a risk model, an agronomy tool or someone else's dashboard can
consume.

## My role

Product architecture and the software: deciding where the boundary between device, cloud and API
sits, what a station is responsible for versus what the backend reconciles, and how data is modelled
so that a gap or a drifting sensor is visible rather than silently averaged away. On the hardware
side I work on the product definition and the engineering direction rather than claiming to be the
one soldering every board.

## What I've taken from it

Hardware is unforgiving in a way web software is not. There is no hotfix for a mounting bracket, and
a bad decision about power or weather sealing does not surface for months. It has made me slower and
more deliberate at the design stage, and much more interested in the question _how will I know this
is wrong?_ — which turns out to be a good question for software too.

The other lesson is about data honesty. The temptation with environmental data is to serve a clean,
gap-free series because it is nicer to consume. Resisting that — exposing the gaps and the
uncertainty rather than smoothing them — is the difference between an instrument and a decoration.
