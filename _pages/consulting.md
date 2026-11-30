---
layout: page
title: Consulting
permalink: /consulting/
nav: true
nav_order: 4
description: Freelance and consulting work on blockchain engineering, AI automation, and product build.
og_image: /assets/img/og/consulting.png
---

{% assign s = site.data.services %}

{% if s.availability.open %}
<p class="status-pill">{{ s.availability.note }}</p>
{% endif %}

I take on freelance and consulting work in two areas &mdash; blockchain engineering and AI
automation &mdash; plus straightforward product build when a team needs someone who can ship.

I am an engineer who runs ventures, not an agency. That means you get the person who does the work,
and it means I will tell you when something is outside what I can do well.

{% for area in s.areas %}
<div class="rule-heading" id="{{ area.name | slugify }}"><h2>{{ area.name }}</h2></div>

<p class="service-summary">{{ area.summary }}</p>

<dl class="service-list">
{% for item in area.items %}
<dt>{{ item.label }}</dt>
<dd>{{ item.detail }}</dd>
{% endfor %}
</dl>

{% if area.proof_url %}
<p class="service-proof">Evidence: <a href="{{ area.proof_url | relative_url }}">{{ area.proof_label }}</a></p>
{% endif %}
{% endfor %}

<div class="rule-heading"><h2>How engagements tend to work</h2></div>

<dl class="service-list">
{% for e in s.engagements %}
<dt>{{ e.name }}</dt>
<dd>{{ e.detail }}</dd>
{% endfor %}
</dl>

<p class="service-summary">
  Scope, timeline and rate get worked out per engagement rather than quoted on a page, because the
  honest answer depends on what you are building.
</p>

<div class="rule-heading"><h2>What I will not pretend</h2></div>

Blockchain is where my depth is, across EVM chains, Solana, NEAR and Flow.
[Keyring]({{ '/projects/keyring/' | relative_url }}) is the one written up in public &mdash; a
working signing lifecycle on NEAR, documented at architecture level rather than as a summary
&mdash; but it is the example, not the extent. Most of the rest is client and private work.

The same applies on the AI side: the agent-infrastructure work is visible in that same project,
while the automation work is client work and is not written up here. Judge both on a conversation
rather than on what this site happens to show.

What I do not do: model training, fine-tuning, and research. If that is what you need, I am not the
right call, and I would rather say so now than three weeks in.

<div class="rule-heading"><h2>Getting in touch</h2></div>

Tell me what you are building and what you are stuck on. A paragraph is plenty; a repository link
is better.

<p class="hero-actions">
  <a class="btn-brand" href="{{ '/contact/' | relative_url }}">Start a conversation</a>
  <a class="btn-brand is-ghost" href="{{ '/projects/' | relative_url }}">See the work first</a>
</p>
