---
title: Team
nav:
  ko: 연구진
  order: 4
  tooltip: Meet our team
---

{% include page-title.html title="Team" title_ko="연구진" %}


{% assign pi_team = site.team | where: "role", "pi" %}
{% assign researcher_team = site.team | where: "role", "postdoc" %}
{% assign phd_team = site.team | where: "role", "phd" %}
{% assign comb_team = site.team | where: "role", "combined" %}
{% assign masters_team = site.team | where: "role", "masters" %}
{% assign undergrad_team = site.team | where: "role", "undergrad" %}
{% assign alumni_team = site.team | where: "role", "alumni" %}

<h2><span class="en">Principal Investigator</span><span class="ko" lang="ko">지도교수</span></h2>
{% include list.html data="team" component="portrait" filters="role: pi" %}

{% if researcher_team.size > 0 %}
  {% include section.html %}
  <h2><span class="en">Researchers</span><span class="ko" lang="ko">연구원</span></h2>
  {% include list.html data="team" component="portrait" filters="role: postdoc" %}
{% endif %}

{% if phd_team.size > 0 or comb_team.size > 0 or masters_team.size > 0 %}
  {% include section.html %}
  <h2><span class="en">Graduate students</span><span class="ko" lang="ko">대학원생</span></h2>

  {% if phd_team.size > 0 or  comb_team.size>0 %}
  <h3><span class="en">Ph.D. students</span><span class="ko" lang="ko">박사과정</span></h3>
  {% include list.html data="team" component="portrait" filters="role: phd" %}
  {% include list.html data="team" component="portrait" filters="role: combined" %}
  {% endif %}

  {% if masters_team.size > 0 %}
  <h3><span class="en">Masters students</span><span class="ko" lang="ko">석사과정</span></h3>
  {% include list.html data="team" component="portrait" filters="role: masters" %}
  {% endif %}
{% endif %}

{% if undergrad_team.size > 0 %}
  {% include section.html %}
  <h2><span class="en">Undergraduate students</span><span class="ko" lang="ko">학부연구생</span></h2>
  {% include list.html data="team" component="portrait" filters="role: undergrad" %}
{% endif %}

{% if alumni_team.size > 0 %}
  {% include section.html %}
  <h2><span class="en">Alumni</span><span class="ko" lang="ko">졸업생</span></h2>
  {% assign alumni_sorted = alumni_team | sort: "left_date" | reverse %}
  <ul>
    {% for member in alumni_sorted %}
      {% if member.current[0] %}
        <li>{{ member.name }} - {% assign al_cur = member.current[0] %}{% include ko-term.html t=al_cur.position %} ({{ member.current[0].date }})</li>
      {% endif %}
    {% endfor %}
  </ul>
{% endif %}