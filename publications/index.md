---
title: Publications
nav:
  order: 2
  tooltip: Published work
---

{% include page-title.html
  title="Publications"
  text="Journal articles, reviews and book chapters from the lab."
  link=site.data.types.google-scholar.link
  link_text="Google Scholar"
  link_icon="fa-brands fa-google-scholar"
%}

{% include section.html %}

{% include search-box.html %}

{% include search-info.html %}

{% assign pub_years = site.data.citations | group_by_exp: "d", "d.date | date: '%Y'" | sort: "name" | reverse %}
<nav class="year-jump" aria-label="Jump to year">
  <span class="year-jump-label">{{ site.data.citations.size }} publications · jump to</span>
  {% for y in pub_years %}
    <a href="#{{ y.name }}">{{ y.name }} <span>{{ y.items.size }}</span></a>
  {% endfor %}
</nav>

{% include section.html %}

{% include list.html data="citations" component="citation" style="rich" %}
