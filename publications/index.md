---
title: Publications
nav:
  ko: 논문
  order: 2
  tooltip: Published work
---

{% include page-title.html
  title="Publications"
  title_ko="논문"
  text="Journal articles, reviews, and book chapters from the lab."
  text_ko="연구실의 학술지 논문, 리뷰 논문 및 저서(챕터)입니다."
  link=site.data.types.google-scholar.link
  link_text="Google Scholar"
  link_icon="fa-brands fa-google-scholar"
%}

{% if site.data.metrics.citations %}
{% assign cites = site.data.metrics.citations %}
{% if cites >= 1000 %}
  {% assign cites_k = cites | divided_by: 1000 %}
  {% assign cites_rest = cites | modulo: 1000 | prepend: "00" | slice: -3, 3 %}
  {% assign cites_text = cites_k | append: "," | append: cites_rest %}
{% else %}
  {% assign cites_text = cites %}
{% endif %}
<div class="metrics-strip">
  <div class="metric"><span class="metric-num">{{ site.data.citations.size }}</span><span class="metric-label"><span class="en">Publications</span><span class="ko" lang="ko">논문</span></span></div>
  <div class="metric"><span class="metric-num">{{ cites_text }}</span><span class="metric-label"><span class="en">Citations</span><span class="ko" lang="ko">피인용</span></span></div>
  <div class="metric"><span class="metric-num">{{ site.data.metrics.h_index }}</span><span class="metric-label">h-index</span></div>
  {% if site.data.metrics.i10_index %}<div class="metric"><span class="metric-num">{{ site.data.metrics.i10_index }}</span><span class="metric-label">i10-index</span></div>{% endif %}
</div>
<p class="metrics-note"><span class="en">Citations, h-index, and i10-index from {{ site.data.metrics.source }}, updated {{ site.data.metrics.updated | date: "%-d %b %Y" }}.</span><span class="ko" lang="ko">피인용 수, h-index, i10-index: {{ site.data.metrics.source }} 기준, {{ site.data.metrics.updated | date: "%Y년 %-m월 %-d일" }} 업데이트</span></p>
{% endif %}

{% assign highlight_posts = "" | split: "" %}
{% for post in site.posts %}
  {% assign post_tags = post.tags | join: " " | downcase %}
  {% if post_tags contains "front-cover" or post_tags contains "mostdownloaded" %}
    {% assign highlight_posts = highlight_posts | push: post %}
  {% endif %}
{% endfor %}
{% if highlight_posts.size > 0 %}
{% include section.html %}

<div class="home-block pub-highlights">
  <div class="home-block-head">
    <h2><span class="en">Highlights</span><span class="ko" lang="ko">주요 성과</span></h2>
    <a class="home-more" href="{{ '/news/' | relative_url }}"><span class="en">All news</span><span class="ko" lang="ko">전체 소식</span> <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
  </div>
  <div class="home-grid">
    {% for post in highlight_posts limit: 3 %}
      {% assign post_tags = post.tags | join: " " | downcase %}
      <a class="home-card" href="{{ post.url | relative_url }}">
        <div class="home-card-media home-card-media-pub">
          <img src="{{ post.image | relative_url }}" alt="" loading="lazy" {% include fallback.html %}>
          <span class="highlight-ribbon">{% if post_tags contains "front-cover" %}<span class="en">Front cover</span><span class="ko" lang="ko">표지 논문</span>{% else %}<span class="en">Most downloaded</span><span class="ko" lang="ko">최다 다운로드</span>{% endif %}</span>
        </div>
        <div class="home-card-body">
          <span class="home-card-date">{{ post.date | date: "%d %b %Y" }}</span>
          <h3>{% if post.title_ko %}<span class="en">{{ post.title }}</span><span class="ko" lang="ko">{{ post.title_ko }}</span>{% else %}{{ post.title }}{% endif %}</h3>
        </div>
      </a>
    {% endfor %}
  </div>
</div>
{% endif %}

{% include section.html %}

{% comment %} filter by research theme (same themes as the Research page) {% endcomment %}
{% assign theme_counts = "" | split: "" %}
{% for th in site.data.research_themes %}
  {% assign n = 0 %}
  {% for c in site.data.citations %}
    {% include paper-themes.html tags=c.tags %}
    {% if paper_themes contains th.id %}{% assign n = n | plus: 1 %}{% endif %}
  {% endfor %}
  {% assign theme_counts = theme_counts | push: n %}
{% endfor %}
<div class="theme-filter" role="group" aria-label="Filter by research theme">
  <button type="button" data-theme-filter="" aria-pressed="true"><span class="en">All themes</span><span class="ko" lang="ko">전체</span></button>
  {% for th in site.data.research_themes %}
  <button type="button" data-theme-filter="{{ th.id }}" aria-pressed="false"><span class="en">{{ th.name }}</span><span class="ko" lang="ko">{{ th.name_ko }}</span><span class="theme-count">{{ theme_counts[forloop.index0] }}</span></button>
  {% endfor %}
</div>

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


{% comment %} machine-readable list of papers for search engines (invisible) {% endcomment %}
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ItemList",
  "name": "MetAI Lab publications",
  "itemListElement": [
  {% for c in site.data.citations %}
    {
      "@type": "ListItem",
      "position": {{ forloop.index }},
      "item": {
        "@type": "ScholarlyArticle",
        "headline": {{ c.title | strip_html | jsonify }},
        "author": [{% for a in c.authors %}{"@type": "Person", "name": {{ a | remove: "+" | remove: "*" | strip | jsonify }}}{% unless forloop.last %}, {% endunless %}{% endfor %}],
        "datePublished": {{ c.date | jsonify }},
        "isPartOf": {"@type": "Periodical", "name": {{ c.publisher | replace: "&amp;", "&" | jsonify }}},
        {% if c.id contains "doi:" %}"identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": {{ c.id | remove_first: "doi:" | jsonify }}},{% endif %}
        "url": {{ c.link | jsonify }}
      }
    }{% unless forloop.last %},{% endunless %}
  {% endfor %}
  ]
}
</script>
