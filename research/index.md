---
title: Research
nav:
  ko: 연구
  order: 3
  tooltip: Overview of our research topics
---

{% include page-title.html title="Research" title_ko="연구" %}

<div class="en" markdown="1">

At the **MetAI Lab** at **Korea University - Sejong Campus** we research the convergence of **next-generation optical devices and systems** using **metaphotonics (Meta)** and **artificial intelligence (AI)**. Metamaterials are engineered to manipulate the optical properties of light at the subwavelength scale - ***beyond what is possible in nature***.

</div>
<div class="ko" lang="ko" markdown="1">

고려대학교 세종캠퍼스 **MetAI Lab**은 **메타포토닉스(Meta)**와 **인공지능(AI)**을 융합하여 **차세대 광학 소자 및 시스템**을 연구합니다. 메타물질은 빛의 광학적 특성을 파장보다 작은 스케일에서 제어하도록 설계되어, ***자연에서는 불가능한 기능***을 구현합니다.

</div> 

{% include section.html %}

{% capture text %}
The field of metaphotonics combines **metamaterials** - artificial materials with unique optical properties - and **photonics** - the study and application of light - to create groundbreaking new ways to manipulate electromagnetic waves. With the potential to bring **science fiction to reality**, metaphotonics promises to transform conventional bulky optical devices into **flat metasurfaces**.
{% endcapture %}
{% capture text_ko %}
메타포토닉스는 독특한 광학 특성을 지닌 인공 물질인 **메타물질**과 빛을 연구하고 활용하는 **포토닉스**를 결합하여, 전자기파를 제어하는 혁신적인 방법을 만들어 내는 분야입니다. **공상과학을 현실로** 만들 잠재력을 지닌 메타포토닉스는 기존의 부피가 큰 광학 소자를 **평면 메타표면**으로 바꾸어 나갈 것입니다.
{% endcapture %}
{% include research-theme.html
  title="Metaphotonics"
  theme="metaphotonics"
  title_ko="메타포토닉스"
  text_ko=text_ko
  image="/images/research/metaphotonics.jpg"
  tags="metalens, metahologram, structural colour, active photonics"
  text=text
%}

{% include section.html %}

{% capture text %}
We harness the power of AI for the **inverse design** and **optimisation** of metamaterials using deep neural networks and state-of-the-art algorithms and creating **AI-enhanced metaphotonic systems** for applications such as optical sensors.
{% endcapture %}
{% capture text_ko %}
심층 신경망과 최신 알고리즘을 활용하여 메타물질의 **역설계**와 **최적화**를 수행하고, 광학 센서 등에 활용되는 **AI 기반 메타포토닉스 시스템**을 개발합니다.
{% endcapture %}
{% include research-theme.html
  title="AI for Metaphotonics"
  theme="ai-for-metaphotonics"
  title_ko="메타포토닉스를 위한 AI"
  text_ko=text_ko
  image="/images/research/ai-meta.jpg"
  tags="machine learning, inverse design, reinforcement learning, optimisation"
  text=text
  flip=true
%}

{% include section.html %}

{% capture text %}
Leveraging advanced **metasurfaces** to enhance **optical computation** and **quantum optics**, we aim to drive significant advancements in AI technology, enabling **faster, more efficient data processing** and analysis.
{% endcapture %}
{% capture text_ko %}
첨단 **메타표면**을 활용해 **광 연산**과 **양자광학**의 성능을 높이고, **더 빠르고 효율적인 데이터 처리**와 분석을 가능하게 하여 AI 기술의 발전을 이끄는 것을 목표로 합니다.
{% endcapture %}
{% include research-theme.html
  title="Metaphotonics for AI"
  theme="metaphotonics-for-ai"
  title_ko="AI를 위한 메타포토닉스"
  text_ko=text_ko
  image="/images/research/meta-ai.jpg"
  tags="imaging, edge detection, compressive sensing, depth sensing"
  text=text
%}
