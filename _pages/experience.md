---
layout: page
title: Experience
permalink: /experience/
nav: true
nav_order: 5
description: Roles, community work, and the tools I build with.
toc:
  sidebar: left
---

Professional roles first, then the community and leadership work, then the technical ground I cover.
The ventures and products I've built are on the [projects page]({{ '/projects/' | relative_url }});
this page is the record of where I've worked and what I work with.

## Professional experience

{% assign roles = site.data.experience.roles | sort: "order" %}
<ul class="timeline">
  {% for item in roles %}
    <li class="timeline-item{% if item.current %} is-current{% endif %}">
      <h3 data-toc-skip>{{ item.role }}</h3>
      <p class="timeline-org">
        {% if item.url and item.url != "" %}
          <a href="{{ item.url }}">{{ item.org }}</a>
        {% else %}
          {{ item.org }}
        {% endif %}
      </p>
      {% if item.when and item.when != "" %}
        <p class="timeline-when">{{ item.when }}</p>
      {% endif %}
      <p>{{ item.summary }}</p>
    </li>
  {% endfor %}
</ul>

## Community and leadership

{% assign community = site.data.experience.community | sort: "order" %}
<ul class="timeline">
  {% for item in community %}
    <li class="timeline-item{% if item.current %} is-current{% endif %}">
      <h3 data-toc-skip>{{ item.role }}</h3>
      <p class="timeline-org">
        {% if item.url and item.url != "" %}
          <a href="{{ item.url }}">{{ item.org }}</a>
        {% else %}
          {{ item.org }}
        {% endif %}
      </p>
      {% if item.when and item.when != "" %}
        <p class="timeline-when">{{ item.when }}</p>
      {% endif %}
      <p>{{ item.summary }}</p>
    </li>
  {% endfor %}
</ul>

## Technical skills

Grouped by area, without proficiency bars. Depth varies across this list &mdash; some of it is daily
professional work, some of it is what I reach for in my own projects, and the
[project pages]({{ '/projects/' | relative_url }}) are where that difference is visible.

<div class="skill-columns">
  {% for group in site.data.skills %}
    <section class="skill-group">
      <h3 data-toc-skip>{{ group.group }}</h3>
      <ul>
        {% for item in group.items %}
          <li>{{ item }}</li>
        {% endfor %}
      </ul>
    </section>
  {% endfor %}
</div>

<p style="margin-top: 2.5rem;">
  The full record, including education, is on the <a href="{{ '/cv/' | relative_url }}">CV</a>.
</p>
