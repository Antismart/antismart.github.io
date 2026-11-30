---
layout: about
title: Home
permalink: /
subtitle: Software Engineer, Founder &amp; Co-founder &middot; Nairobi, Kenya

# News and publications are not used on this site. Flip `announcements.enabled`
# to true and add files to a `_news/` folder if you ever want a news feed here.
announcements:
  enabled: false
latest_posts:
  enabled: false
selected_papers: false
social: false
---

<div class="profile float-right">
  <picture>
    <source
      type="image/webp"
      srcset="{{ '/assets/img/profile-400.webp' | relative_url }} 400w, {{ '/assets/img/profile-800.webp' | relative_url }} 800w"
      sizes="(min-width: 576px) 30vw, 180px"
    >
    <img
      src="{{ '/assets/img/profile-800.jpg' | relative_url }}"
      srcset="{{ '/assets/img/profile-400.jpg' | relative_url }} 400w, {{ '/assets/img/profile-800.jpg' | relative_url }} 800w"
      sizes="(min-width: 576px) 30vw, 180px"
      alt="Moses Timbwa, photographed from the chest up against a striped grey and cream wall."
      width="800"
      height="1001"
      loading="eager"
      decoding="async"
    >
  </picture>
  <div class="more-info">
    <p>Nairobi, Kenya</p>
    <p>Engineering and ventures, in progress</p>
  </div>
</div>

<div class="hero">
  <p class="hero-statement">I build software, explore emerging technologies, and turn ideas into products.</p>

  <div class="hero-body" markdown="1">
I'm a software engineer and founder based in Nairobi, Kenya. I co-founded
<a href="{{ '/projects/microcrop/' | relative_url }}">MicroCrop</a> and
<a href="{{ '/projects/people-markets/' | relative_url }}">People Markets</a> and
<a href="{{ '/projects/techcurrent/' | relative_url }}">TechCurrent</a>, and founded
<a href="{{ '/projects/nimba/' | relative_url }}">Nimba</a>. My work sits at
the intersection of software engineering, entrepreneurship, and emerging technology. I enjoy taking
ideas from early exploration to working products, experimenting with new technologies, and building
solutions to meaningful problems.
  </div>

  <div class="hero-actions">
    <a class="btn-brand" href="{{ '/projects/' | relative_url }}">Explore my work</a>
    <a class="btn-brand is-ghost" href="{{ '/contact/' | relative_url }}">Get in touch</a>
  </div>

  <div class="hero-links">
    {% if site.data.socials.github_username %}
      <a href="https://github.com/{{ site.data.socials.github_username }}">GitHub</a>
    {% endif %}
    {% if site.data.socials.linkedin_username %}
      <a href="https://www.linkedin.com/in/{{ site.data.socials.linkedin_username }}">LinkedIn</a>
    {% endif %}
    {% if site.data.socials.x_username %}
      <a href="https://x.com/{{ site.data.socials.x_username }}">X</a>
    {% endif %}
    <a href="{{ '/cv/' | relative_url }}">CV</a>
  </div>

{% if site.data.services.availability.open %}
  <p class="availability">
    <span class="status-pill">{{ site.data.services.availability.note }}</span>
    <span>Blockchain engineering and AI agent infrastructure &mdash;
      <a href="{{ '/consulting/' | relative_url }}">what I take on</a>.</span>
  </p>
  {% endif %}

  <!-- Current focus. Edit these three lines as things change; this is deliberately
       a statement of what I am working on, not a claim about availability. -->
  <dl class="currently">
    <dt>Co-founder</dt>
    <dd>
      <a href="{{ '/projects/microcrop/' | relative_url }}">MicroCrop</a> &mdash; technology-enabled climate risk and
      parametric agricultural insurance. Founders Forge Cohort 1, Founder School, and selected into the
      BimaLab Insurtech Accelerator 2026&ndash;2027 cohort, powered by ZEP-RE.
      <a href="https://www.microcrop.app/">microcrop.app</a>
    </dd>
    <dt>Co-founder</dt>
    <dd>
      <a href="{{ '/projects/people-markets/' | relative_url }}">People Markets</a> &mdash; public figures, trends and
      real-world developments as data-driven markets. In beta on practice credits.
      <a href="https://peoplemarkets.xyz/">peoplemarkets.xyz</a>
    </dd>
    <dt>Co-founder</dt>
    <dd>
      <a href="{{ '/projects/techcurrent/' | relative_url }}">TechCurrent</a> &mdash; a technology media platform
      covering AI, hardware, software, business, startups and crypto.
      <a href="https://www.techcurrent.tech">techcurrent.tech</a>
    </dd>
    <dt>Founder</dt>
    <dd>
      <a href="{{ '/projects/nimba/' | relative_url }}">Nimba</a> &mdash; weather stations and the environmental data
      infrastructure behind them.
      <a href="https://nimba-puce.vercel.app/">nimba-puce.vercel.app</a>
    </dd>
    <dt>Exploring</dt>
    <dd>
      Policy-based authorization and verifiable signing in
      <a href="{{ '/projects/keyring/' | relative_url }}">Keyring</a>.
    </dd>
  </dl>
</div>

<div class="rule-heading"><h2>Recognition</h2></div>

<ul class="honours">
  <li>
    <span class="honours-when">2025</span>
    <span>MicroCrop won 1st Place &mdash; Fresh Code and 2nd Place &mdash; WeatherXM track at
    <a href="https://www.plgenesis.com/modular-worlds">PL_Genesis: Modular Worlds</a>, Protocol Labs' global hackathon.</span>
  </li>
  <li>
    <span class="honours-when">Cohort 1</span>
    <span>MicroCrop in <a href="https://www.founders-forge.xyz/">Founders Forge</a>, an accelerator by Protocol Labs.</span>
  </li>
  <li>
    <span class="honours-when">Accelerator</span>
    <span>MicroCrop through <a href="https://founderschool.build/">Founder School</a>, an equity-free
    programme for early-stage founders.</span>
  </li>
  <li>
    <span class="honours-when">2026&ndash;2027</span>
    <span>MicroCrop selected for the BimaLab Insurtech Accelerator, powered by ZEP-RE.</span>
  </li>
</ul>

<p style="margin-top: 1.5rem;">
  <a href="{{ '/recognition/' | relative_url }}">More on these &rarr;</a>
</p>

<div class="rule-heading"><h2>Selected work</h2></div>

{% assign featured = site.projects | where: "featured", true | sort: "importance" %}
<ul class="project-grid">
  {% for project in featured %}
    <li class="project-card">
      {% if project.img %}
        <a class="project-card-media" href="{{ project.url | relative_url }}" tabindex="-1" aria-hidden="true">
          <img src="{{ project.img | relative_url }}" alt="" loading="lazy">
        </a>
      {% endif %}
      <div class="project-card-body">
        <h3><a href="{{ project.url | relative_url }}">{{ project.title }}</a></h3>
        <p class="project-card-summary">{{ project.description }}</p>
        <p class="project-card-meta">
          <span>{{ project.domain }}</span>
          <span>{{ project.stage }}</span>
        </p>
      </div>
    </li>
  {% endfor %}
</ul>

<p style="margin-top: 1.75rem;">
  <a href="{{ '/projects/' | relative_url }}">All projects &rarr;</a>
</p>

<div class="rule-heading"><h2>Elsewhere</h2></div>

Longer notes on what I'm building and learning live under [writing]({{ '/blog/' | relative_url }}).
A fuller record of roles, education, and community work is on the [CV]({{ '/cv/' | relative_url }}).
If you have an interesting idea or a technical challenge, [say hello]({{ '/contact/' | relative_url }}).
