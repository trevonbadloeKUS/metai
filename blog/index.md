---
title: Blog
nav:
  order: 5.5
  tooltip: Notes on light, nanophotonics and metasurfaces
---

{% include section.html %}

# Blog

Notes on light, nanophotonics and metasurfaces, for our students and anyone learning the field.
{:.center}

빛, 나노포토닉스, 메타표면에 대한 노트. 우리 연구실 학생들과 이 분야를 배우는 모든 분을 위해.
{:.center .blog-muted}

{% include section.html %}

## Study path · 스터디 경로

Four core modules run in order. Three applied series follow, and the methods modules run alongside from Module 3.

<div class="blog-path">
{% for m in site.data.blog.modules %}
  {% assign n = site.blog | where: "module", m.id | size %}
  <a class="blog-path-step blog-layer-{{ m.layer }}" href="{{ '/blog/study/' | relative_url }}#{{ m.id }}">
    <span class="blog-path-label">{{ m.label }}</span>
    <span class="blog-path-name">{{ m.name }}</span>
    <span class="blog-muted">{{ m.name_kr }} · {{ n }} {% if n == 1 %}post{% else %}posts{% endif %}</span>
  </a>
{% endfor %}
</div>

{% include section.html %}

## Sections · 섹션

<div class="blog-sections">
{% for s in site.data.blog.sections %}
  <a class="blog-section-tile" href="{{ '/blog/' | append: s.folder | append: '/' | relative_url }}">
    <strong>{{ s.name }}</strong> <span class="blog-muted">{{ s.name_kr }}</span>
    <span>{{ s.blurb }}</span>
  </a>
{% endfor %}
</div>

{% include section.html %}

## Latest · 최신 글

{% assign latest = site.blog | sort: "date" | reverse %}
<div class="blog-list">
{% for p in latest limit: 6 %}{% include blog-card.html post=p %}{% endfor %}
</div>
{% if latest.size == 0 %}<p class="center blog-muted">The first posts are coming soon.</p>{% endif %}
