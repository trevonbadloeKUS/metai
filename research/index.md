---
title: Research
nav:
  order: 3
  tooltip: Overview of our research topics
---

{% include page-title.html title="Research" %}

At the **MetAI Lab** at **Korea University - Sejong Campus** we research the convergence of **next-generation optical devices and systems** using **metaphotonics (Meta)** and **artificial intelligence (AI)**. Metamaterials are engineered to manipulate the optical properties of light at the subwavelength scale - ***beyond what is possible in nature***. 

{% include section.html %}

{% capture text %}
The field of metaphotonics combines **metamaterials** - artificial materials with unique optical properties - and **photonics** - the study and application of light - to create groundbreaking new ways to manipulate electromagnetic waves. With the potential to bring **science fiction to reality**, metaphotonics promises to transform conventional bulky optical devices into **flat metasurfaces**.
{% endcapture %}
{% include research-theme.html
  title="Metaphotonics"
  image="/images/research/metaphotonics.png"
  tags="metalens, metahologram, structural colour, active photonics"
  text=text
%}

{% include section.html %}

{% capture text %}
We harness the power of AI for the **inverse design** and **optimisation** of metamaterials using deep neural networks and state-of-the-art algorithms and creating **AI-enhanced metaphotonic systems** for applications such as optical sensors.
{% endcapture %}
{% include research-theme.html
  title="AI for Metaphotonics"
  image="/images/research/ai-meta.png"
  tags="machine learning, inverse design, reinforcement learning, optimisation"
  text=text
  flip=true
%}

{% include section.html %}

{% capture text %}
Leveraging advanced metasurfaces to enhance optical computation and quantum optics, we aim to drive significant advancements in AI technology, enabling faster, more efficient data processing and analysis.
{% endcapture %}
{% include research-theme.html
  title="Metaphotonics for AI"
  image="/images/research/meta-ai.png"
  tags="imaging, edge detection, compressive sensing, depth sensing"
  text=text
%}
