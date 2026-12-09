---
title: Publications
nav:
  order: 2
  tooltip: Published work
---

{% include page-title.html title="Publications" text="Journal articles, reviews and book chapters from the lab." %}

<div class="research-theme-topics pub-topics" aria-label="Browse by topic">
  <span class="research-theme-label">Browse by topic</span>
  {% assign pub_topics = "metalens, metahologram, structural colour, machine learning, inverse design, radiative cooling" | split: ", " %}
  {% for tag in pub_topics %}
    <a class="research-chip" href="?search=&quot;tag: {{ tag }}&quot;">{{ tag }}</a>
  {% endfor %}
</div>

{%
  include button.html
  type="google-scholar"
  text="Google Scholar"
  tooltip="Go to Google Scholar"
  flip=false
  style="bare"
%}

{% include section.html %}

{% include search-box.html %}

{% include search-info.html %}

{% include section.html %}

{% include list.html data="citations" component="citation" style="rich" %}
