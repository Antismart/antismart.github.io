---
layout: page
title: Projects
permalink: /projects/
nav: true
nav_order: 3
description: Three ventures I founded or co-founded, and the technical projects alongside them.
display_categories:
  - "Climate & environment"
  - "Markets & financial technology"
  - "Security & decentralized systems"
  - "Media & publishing"
---

Most of my work sits in four places: three ventures I founded or co-founded, and one technical
project. They are grouped below by the kind of problem they address.

Each has its own page with the problem behind it, what I actually built, where it stands today, and
what I took away from it. Everything is labelled with its real stage, because a venture in
development and a product in beta are different things and the distinction matters more than a list
of technologies. The milestones these ventures have reached are on the
[recognition page]({{ '/recognition/' | relative_url }}).

{% assign all_projects = site.projects | sort: "importance" %}
{% assign grouped = false %}
{% if site.enable_project_categories and page.display_categories %}
{% assign grouped = true %}
{% endif %}

{% if grouped %}
{% for category in page.display_categories %}
{% assign categorized = all_projects | where: "category", category %}
{% if categorized.size > 0 %}
<section class="project-group">
<div class="rule-heading" id="{{ category | slugify }}">
<h2>{{ category }}</h2>
</div>
<ul class="project-grid">
{% for project in categorized %}
<li class="project-card">
{% if project.img %}
<a class="project-card-media" href="{{ project.url | relative_url }}" tabindex="-1" aria-hidden="true"><img src="{{ project.img | relative_url }}" alt="" loading="lazy"></a>
{% endif %}
<div class="project-card-body">
<h3><a href="{{ project.url | relative_url }}">{{ project.title }}</a></h3>
<p class="project-card-summary">{{ project.description }}</p>
{% if project.kind %}<p class="project-card-kind">{{ project.kind }}</p>{% endif %}
<p class="project-card-meta"><span>{{ project.role }}</span><span>{{ project.stage }}</span></p>
{% if project.stack %}
<ul class="chip-row">
{% for item in project.stack limit: 5 %}
<li class="chip">{{ item }}</li>
{% endfor %}
</ul>
{% endif %}
{% if project.site or project.repo %}
<p class="project-card-links">{% if project.site %}<a href="{{ project.site }}">Visit site</a>{% endif %}{% if project.repo %}<a href="{{ project.repo }}">Repository</a>{% endif %}</p>
{% endif %}
</div>
</li>
{% endfor %}
</ul>
</section>
{% endif %}
{% endfor %}
{% else %}
<ul class="project-grid">
{% for project in all_projects %}
<li class="project-card">
<div class="project-card-body">
<h3><a href="{{ project.url | relative_url }}">{{ project.title }}</a></h3>
<p class="project-card-summary">{{ project.description }}</p>
</div>
</li>
{% endfor %}
</ul>
{% endif %}

<div class="rule-heading"><h2>Adding a project</h2></div>

New work goes in `_projects/` as a single Markdown file &mdash; see `_projects/keyring.md` for the
full set of front-matter fields. Setting `category` to one of the headings above files it into that
group, `kind` marks it as a venture or a technical project, `site` and `repo` add the links on the
card, and `featured: true` also surfaces it on the home page.
