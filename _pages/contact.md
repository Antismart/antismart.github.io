---
layout: page
title: Contact
permalink: /contact/
nav: true
nav_order: 8
description: Have an interesting idea, a technical challenge, or an opportunity to collaborate? I'd be happy to hear from you.
---

{% assign s = site.data.socials %}

I read everything that arrives. I'm most useful to you if you say what you're building and what
you're stuck on &mdash; that's a far better opening than a generic introduction.

{% if site.data.services.availability.open %}
If you're here about **freelance or consulting work**, the
[consulting page]({{ '/consulting/' | relative_url }}) covers what I take on. A paragraph about the
problem and a repository link is enough to start.
{% endif %}

<ul class="contact-list">
  {% if s.email and s.email != "" %}
    <li>
      <span class="contact-label">Email</span>
      <a href="mailto:{{ s.email }}">{{ s.email }}</a>
    </li>
  {% endif %}
  {% if s.github_username and s.github_username != "" %}
    <li>
      <span class="contact-label">GitHub</span>
      <a href="https://github.com/{{ s.github_username }}">github.com/{{ s.github_username }}</a>
    </li>
  {% endif %}
  {% if s.linkedin_username and s.linkedin_username != "" %}
    <li>
      <span class="contact-label">LinkedIn</span>
      <a href="https://www.linkedin.com/in/{{ s.linkedin_username }}">linkedin.com/in/{{ s.linkedin_username }}</a>
    </li>
  {% endif %}
  {% if s.x_username and s.x_username != "" %}
    <li>
      <span class="contact-label">X</span>
      <a href="https://x.com/{{ s.x_username }}">@{{ s.x_username }}</a>
    </li>
  {% endif %}
  <li>
    <span class="contact-label">Location</span>
    <span>Nairobi, Kenya</span>
  </li>
</ul>

<p style="margin-top: 2rem; color: var(--brand-ink-soft); font-size: 0.95rem;">
  Writing lives under <a href="{{ '/blog/' | relative_url }}">writing</a> and also goes out over
  <a href="{{ '/feed.xml' | relative_url }}">RSS</a>.
</p>

<div class="rule-heading"><h2>What I'm interested in</h2></div>

- **Climate and environmental technology** &mdash; risk products, measurement, anything where the data has
  to come from somewhere real.
- **Financial infrastructure**, particularly where it has to work under African constraints.
- **Security and decentralized systems** &mdash; authorization, verifiable computation, developer tooling.
- **Early-stage product work** with people who would rather ship something small and true than
  something large and theoretical.

If that's you, say hello.
