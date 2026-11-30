---
layout: page
title: Recognition
permalink: /recognition/
# Kept out of the top nav to leave room for Consulting; linked from the home page,
# About and the MicroCrop project page, which is where it is relevant.
nav: false
description: Hackathon results and founder-program milestones connected to my work as a software engineer and co-founder.
---

A selection of hackathon results and founder-program milestones connected to my work as a software
engineer and co-founder. Team placements are listed as team placements, and a venture's acceptance
into a programme is listed as the venture's, not as a personal award.

{% assign items = site.data.recognition.items | sort: "order" %}
<ol class="recognition-list">
{% for item in items %}
<li class="recognition-item">
<p class="recognition-meta"><span class="recognition-kind">{{ item.kind }}</span>{% if item.when and item.when != "" %}<span>{{ item.when }}</span>{% endif %}{% if item.venture and item.venture != "" %}<span>{{ item.venture }}</span>{% endif %}</p>
<h2>{% if item.url and item.url != "" %}<a href="{{ item.url }}">{{ item.title }}</a>{% else %}{{ item.title }}{% endif %}</h2>
<p class="recognition-org">{{ item.org }}</p>
{% if item.results %}
<ul class="recognition-results">
{% for result in item.results %}
<li>{{ result }}</li>
{% endfor %}
</ul>
{% endif %}
<p class="recognition-summary">{{ item.summary }}</p>
{% if item.evidence_url %}
<p class="recognition-evidence"><a href="{{ item.evidence_url }}">{{ item.evidence_label | default: "Evidence" }} &rarr;</a></p>
{% endif %}
</li>
{% endfor %}
</ol>

<div class="note-box" markdown="1">
**What these do and don't mean.** An accelerator place is access to mentorship, structure and an
ecosystem. It is not funding, investment, or evidence of commercial traction, and nothing here
should be read that way. [MicroCrop]({{ '/projects/microcrop/' | relative_url }}) is a venture in
development, and its project page says exactly what is and isn't built.
</div>

The ventures themselves are on the [projects page]({{ '/projects/' | relative_url }}); roles and
community work are on [experience]({{ '/experience/' | relative_url }}).
