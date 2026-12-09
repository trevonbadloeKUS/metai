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

Four core modules run in order. Applied series, grouped by research theme, follow in any order, and the methods modules run alongside from Module 3.
[Start here →]({{ '/blog/study/' | relative_url }}#m1){:.blog-start}

{% assign core = site.data.blog.modules | where: "layer", "core" %}
{% assign methods = site.data.blog.modules | where: "layer", "methods" %}
{% assign themes = site.data.blog.modules | where: "layer", "series" | group_by: "theme" %}

### Core modules
<div class="blog-path">
{% for m in core %}
  {% assign n = site.blog | where: "module", m.id | size %}
  <a class="blog-path-step blog-layer-core{% if forloop.first %} blog-path-start{% endif %}" href="{{ '/blog/study/' | relative_url }}#{{ m.id }}">
    <span class="blog-path-label">{{ m.label }}</span>
    <span class="blog-path-name">{{ m.name }}</span>
    <span class="blog-muted">{{ m.name_kr }} · {{ n }} {% if n == 1 %}post{% else %}posts{% endif %}</span>
  </a>
{% endfor %}
</div>

### Applied series
<div class="blog-sections">
{% for t in themes %}
  <div class="blog-section-tile blog-layer-series">
    <strong>{{ t.name }}</strong>
    {% for m in t.items %}<a href="{{ '/blog/study/' | relative_url }}#{{ m.id }}">{{ m.name }}</a>{% endfor %}
  </div>
{% endfor %}
</div>

### Methods, alongside
<div class="blog-path">
{% for m in methods %}
  <a class="blog-path-step blog-layer-methods" href="{{ '/blog/study/' | relative_url }}#{{ m.id }}">
    <span class="blog-path-label">{{ m.label }}</span>
    <span class="blog-path-name">{{ m.name }}</span>
    <span class="blog-muted">{{ m.name_kr }}</span>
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
