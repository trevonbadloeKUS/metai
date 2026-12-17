---
published: true
title: "Interference and diffraction: from Huygens to the grating equation"
title_kr: "간섭과 회절: 호이겐스에서 회절격자 방정식까지"
section: topics
topic: wave-optics
part: 2
date: 2027-01-19
author: trevon-badloe
tags: wave-optics
summary: "The Huygens–Fresnel principle, two-slit and N-slit interference, and the grating equation. A periodic structure sends light only into a discrete set of directions fixed by its period and the wavelength; below a period of λ₀/n only the zero order propagates, which is the regime in which metasurfaces operate."
summary_kr: "호이겐스–프레넬 원리, 이중 슬릿과 N개 슬릿의 간섭, 회절격자 방정식을 다룬다. 주기 구조는 주기와 파장으로 정해지는 이산적인 방향으로만 빛을 보낼 수 있으며, 주기가 λ₀/n보다 작으면 0차만 전파한다. 메타표면은 바로 이 영역에서 동작한다."
try_it: interactive simulation
goals:
  - State the Huygens–Fresnel principle and relate diffraction to interference
  - Derive the two-slit condition <span class=math-inline>Λ sin θₘ = mλ</span> from the path difference
  - Explain why the number of illuminated periods sets the angular width, but not the position, of each order
  - Apply the grating equation at oblique incidence, and distinguish propagating from evanescent orders
  - Explain why a subwavelength period supports only the zero order, and how this relates to metasurfaces
goals_kr:
  - 호이겐스–프레넬 원리를 설명하고 회절과 간섭의 관계 이해하기
  - 경로차로부터 이중 슬릿 조건 <span class=math-inline>Λ sin θₘ = mλ</span> 유도하기
  - 조명된 주기의 수가 각 차수의 위치가 아니라 각도 폭을 결정하는 이유 설명하기
  - 비스듬한 입사에 회절격자 방정식을 적용하고 전파 차수와 소멸파 차수 구별하기
  - 서브파장 주기에서 0차만 존재하는 이유와 메타표면과의 관계 설명하기
prerequisites: "Two-beam interference and phasor notation, as covered in the previous post of this topic, Light as a wave."
prerequisites_kr: "두 빔 간섭과 페이저 표기법(이 주제의 이전 글 「파동으로서의 빛」)."
reading:
  - Hecht, *Optics*, ch. 9 and 10; Saleh & Teich, *Fundamentals of Photonics*, ch. 2 and 4
  - "[Diffraction grating](https://hyperphysics.gsu.edu/hbase/phyopt/grating.html) and [grating intensity](https://hyperphysics.gsu.edu/hbase/phyopt/gratint.html), HyperPhysics"
  - "[Diffraction Grating Handbook](https://www.newport.com/diffraction-grating-handbook), 8th ed., MKS Newport"
  - "Yu et al., [Light propagation with phase discontinuities](https://doi.org/10.1126/science.1210713), Science 334, 333 (2011)"
glossary:
  - en: Huygens–Fresnel principle
    kr: 호이겐스–프레넬 원리
    plain: Each point of a wavefront acts as a coherent source of secondary wavelets; the field downstream is their superposition, Eq. (1).
    plain_kr: 파면의 각 점이 결맞는 요소파의 파원으로 작용하며, 그 뒤의 장은 이 요소파들의 중첩이다(식 (1)).
  - en: Diffraction
    kr: 회절
    plain: Departure from straight-line propagation caused by restricting a wavefront; a coherent superposition over a continuous aperture.
    plain_kr: 파면이 제한될 때 빛이 직진에서 벗어나는 현상. 연속적인 개구에 대한 결맞는 중첩이다.
  - en: Far field (Fraunhofer regime)
    kr: 원거리장(프라운호퍼 영역)
    plain: Observation distance <span class=math-inline>L ≫ D²/λ</span> for an aperture of size D; the pattern depends only on the direction θ.
    plain_kr: 크기 D인 개구에 대해 관측 거리가 <span class=math-inline>L ≫ D²/λ</span>인 영역. 패턴이 방향 θ에만 의존한다.
  - en: Diffraction grating
    kr: 회절격자
    plain: A structure periodic with period Λ, which diffracts an incident plane wave into a discrete set of orders.
    plain_kr: 주기 Λ로 반복되는 구조로, 입사 평면파를 이산적인 회절 차수로 회절시킨다.
  - en: Diffraction order
    kr: 회절 차수
    plain: One of the discrete directions θₘ allowed by the grating equation, labelled by the integer m.
    plain_kr: 회절격자 방정식이 허용하는 이산적인 방향 θₘ 중 하나로, 정수 m으로 구분한다.
  - en: Grating equation
    kr: 회절격자 방정식
    plain: <span class=math-inline>n₂ sin θₘ = n₁ sin θᵢ + mλ₀/Λ</span>; conservation of the tangential wavenumber up to multiples of <span class=math-inline>K = 2π/Λ</span>.
    plain_kr: <span class=math-inline>n₂ sin θₘ = n₁ sin θᵢ + mλ₀/Λ</span>. 접선 방향 파수가 <span class=math-inline>K = 2π/Λ</span>의 정수배만큼의 차이를 제외하고 보존됨을 나타낸다.
  - en: Evanescent order
    kr: 소멸파 차수
    plain: An order with <span class=math-inline>|sin θₘ| > 1</span>; its field decays exponentially away from the grating and carries no power to the far field.
    plain_kr: <span class=math-inline>|sin θₘ| > 1</span>인 차수. 장이 격자에서 멀어질수록 지수적으로 감쇠하며 원거리장으로 전력을 전달하지 않는다.
  - en: Resolving power
    kr: 분해능
    plain: <span class=math-inline>λ/δλ</span> for the smallest resolvable wavelength difference δλ; equal to mN for a grating used in order m over N periods.
    plain_kr: 분해 가능한 최소 파장 차 δλ에 대한 <span class=math-inline>λ/δλ</span>. N개 주기를 m차로 사용하는 회절격자에서는 mN이다.
---

The [previous post]({{ '/blog/topics/2027-01-05-light-as-a-wave/' | relative_url }}) showed that two coherent fields with a stable phase difference Δφ produce the intensity <span class=math-inline>I = I₁ + I₂ + 2√(I₁I₂) cos Δφ</span>, and that the positions of the maxima depend only on Δφ. This post extends that result from two sources to many. The Huygens–Fresnel principle turns any illuminated aperture into a set of coherent secondary sources, and for a periodic aperture the sum over those sources leads to the grating equation. A diffraction grating is the simplest metasurface: a periodic structure that sends light only into a discrete set of directions, fixed by its period and the wavelength.

### The Huygens–Fresnel principle

Huygens (1690) proposed that every point on a wavefront acts as a source of secondary wavelets, and that the envelope of these wavelets forms the wavefront at a later time. Fresnel (1818) added the essential ingredient: the wavelets carry phase and interfere. In the scalar, monochromatic description, the field at an observation point P behind an aperture Σ is the coherent superposition of wavelets from every point Q of the aperture,

<div class="equation" markdown="1">

$$U(P) \propto \iint_{\Sigma} U(Q)\,\frac{e^{ikr}}{r}\,dS$$

</div>

where r is the distance from Q to P and <span class=math-inline>k = 2π/λ</span>. The rigorous Kirchhoff and Rayleigh–Sommerfeld forms add an obliquity factor and a prefactor, which are treated in a later post on Fourier optics; for the directions of the diffracted beams, the subject of this post, Eq. (1) suffices.

**Diffraction** (회절) is the departure from straight-line propagation that occurs when an aperture restricts a wavefront. Physically it is the same effect as interference, a coherent superposition of fields. By convention, a superposition of a few discrete sources is called interference, and one over a continuous aperture is called diffraction. Figure 1 shows the wavelets from a row of narrow slits combining, some distance behind the slits, into plane waves that leave only at a few discrete angles.

<figure class="blog-figure">
<iframe class="blog-sim" src="{{ '/blog/sims/interference-and-diffraction-huygens.html' | relative_url }}?lang=en" title="Huygens wavelets behind a grating" style="width:100%;height:900px;border:0" loading="lazy"></iframe>
<figcaption>Huygens wavelets behind a grating. A plane wave is incident from below on N narrow slits of spacing Λ; the instantaneous scalar field above the screen is the superposition of one cylindrical wavelet per slit. The inset shows the path difference Λ sin θ₁ between adjacent slits.<span class="explore"><strong>Try:</strong> increase N from 2 to 12 at fixed Λ and watch the beams narrow without changing direction.</span></figcaption>
</figure>

### Two slits

Consider two narrow slits separated by Λ (written d in many textbooks), illuminated at normal incidence by a monochromatic plane wave of wavelength λ in air. The field is observed in a direction θ from the normal, at a distance <span class=math-inline>L ≫ Λ²/λ</span>. In this far-field, or Fraunhofer, regime the rays from the two slits to the observation point are effectively parallel, and the path from one slit is longer by <span class=math-inline>Λ sin θ</span> (inset of Figure 1). The phase difference is therefore

<div class="equation" markdown="1">

$$\Delta\varphi = \frac{2\pi}{\lambda}\,\Lambda\sin\theta$$

</div>

Substituting into the two-beam result with <span class=math-inline>I₁ = I₂</span> gives <span class=math-inline>I(θ) = 4I₁ cos²(Δφ/2)</span>. Maxima occur where the path difference is an integer number of wavelengths:

<div class="equation" markdown="1">

$$\Lambda\sin\theta_m = m\lambda$$

</div>

The integer <span class=math-inline>m = 0, ±1, ±2, …</span> labels the **diffraction order** (회절 차수). On a screen at distance L, the fringes are spaced by <span class=math-inline>Δy ≈ λL/Λ</span> for small angles.

<details class="worked-example">
<summary><span class="we-tag">Worked example</span> Two-slit fringes with a He–Ne laser</summary>
<div class="we-body">
<p class="we-given"><strong>Given:</strong> <span class=math-inline>λ = 633 nm</span>, <span class=math-inline>Λ = 50 µm</span>, <span class=math-inline>L = 1 m</span>.</p>
<ol class="we-steps">
<li><strong>Check the far-field condition.</strong> <span class=step-eq><span class=math-inline>Λ²/λ</span> = <span class=math-inline>(50 µm)² / 0.633 µm</span> ≈ <span class=math-inline>3.9 mm</span> ≪ <span class=math-inline>1 m</span></span></li>
<li><strong>First-order angle from Eq. (3).</strong> <span class=step-eq><span class=math-inline>sin θ₁ = λ/Λ</span> = <span class=math-inline>0.01266</span>, so <span class=math-inline>θ₁ ≈ 0.725°</span></span></li>
<li><strong>Fringe spacing on the screen.</strong> <span class=step-eq><span class=math-inline>Δy ≈ λL/Λ</span> = <span class=math-inline>0.633 µm × 1 m / 50 µm</span> ≈ <span class=math-inline>12.7 mm</span></span></li>
</ol>
<p class="we-result"><strong>Result:</strong> the fringes are 12.7 mm apart and easily resolved by eye. The small-angle approximation is accurate here because <span class=math-inline>θ₁ < 1°</span>.</p>
</div>
</details>

{% include alert.html type="warning" content="**Small-angle formulas fail for wavelength-scale periods.** <span class=math-inline>Δy ≈ λL/Λ</span> and <span class=math-inline>θ ≈ mλ/Λ</span> hold only for angles of a few degrees. Gratings and metasurfaces with Λ of a few wavelengths or less diffract at 20–70°: use sin θ from Eq. (3) or Eq. (5) directly, and <span class=math-inline>y = L tan θ</span> for positions on a screen." %}

### N slits: the same angles, sharper peaks

With N equally spaced slits, adjacent slits differ in phase by the same Δφ of Eq. (2). The phasor sum is a geometric series, and its squared modulus is

<div class="equation" markdown="1">

$$I(\theta) = I_1 \left[\frac{\sin(N\Delta\varphi/2)}{\sin(\Delta\varphi/2)}\right]^2$$

</div>

where I₁ is the intensity from a single slit. Three properties follow.

- **Principal maxima** occur where <span class=math-inline>Δφ = 2πm</span>, at exactly the angles of Eq. (3). There all N phasors are aligned, and <span class=math-inline>I = N²I₁</span>.
- Between two adjacent principal maxima there are N − 1 zeros and N − 2 weak secondary maxima.
- The first zero beside a principal maximum lies at <span class=math-inline>Δφ = 2πm ± 2π/N</span>, so each principal maximum has the half-width <span class=math-inline>Δ(sin θ) = λ/(NΛ)</span>.

The peak height grows as N² while the width shrinks as 1/N, so the power in each order grows as N, as it must for N sources: interference again redistributes power without creating it. This narrowing is what makes a grating useful in a spectrometer. Two wavelengths separated by δλ are resolved in order m when <span class=math-inline>λ/δλ ≤ mN</span>, the **resolving power** (분해능) of the grating.

{% include alert.html type="info" content="**The period fixes the angles; the number of periods fixes the width.** The positions of the diffraction orders depend only on λ and Λ. Illuminating more periods makes each order narrower in angle, but does not move it." %}

For slits of finite width, Eq. (4) is multiplied by the single-slit diffraction pattern, which shares the power unequally among the orders. How the structure within one period sets this distribution is the subject of a later post on Fourier optics.

### The grating equation

Eq. (3) generalises to any periodic structure: slits, grooves, or a periodic modulation of thickness or refractive index. For a plane wave incident at angle θᵢ from a medium of index n₁, diffracted into a medium of index n₂, the orders leave at the angles θₘ given by the **grating equation** (회절격자 방정식):

<div class="equation" markdown="1">

$$n_2\sin\theta_m = n_1\sin\theta_i + m\,\frac{\lambda_0}{\Lambda}$$

</div>

Here λ₀ is the vacuum wavelength, and all angles are measured from the grating normal in the same rotational sense. The equation has a direct interpretation in terms of wavevectors. The incident wave has the tangential wavenumber <span class=math-inline>k<sub>x,i</sub> = n₁k₀ sin θᵢ</span>, with <span class=math-inline>k₀ = 2π/λ₀</span>. A structure of period Λ can add or remove only integer multiples of the grating wavenumber <span class=math-inline>K = 2π/Λ</span>:

<div class="equation" markdown="1">

$$k_{x,m} = k_{x,i} + mK$$

</div>

Multiplying Eq. (5) by k₀ gives Eq. (6). This is phase matching along the surface, the same condition that yields Snell's law at a uniform interface, where only m = 0 exists.

An order propagates only if <span class=math-inline>|k<sub>x,m</sub>| ≤ n₂k₀</span>, that is, if <span class=math-inline>|sin θₘ| ≤ 1</span>. Orders that violate this condition are **evanescent** (소멸파): their field decays exponentially away from the grating and carries no power to the far field. The number of propagating orders is therefore finite. In particular, at normal incidence only m = 0 propagates in transmission if <span class=math-inline>Λ < λ₀/n₂</span>.

{% include alert.html type="info" content="**Below a period of λ₀/n, only the zero order propagates.** A subwavelength periodic structure cannot send light into new directions; it can only change the amplitude, phase, and polarisation of the directly transmitted and reflected beams. This is the regime in which the unit cells of a metasurface are designed." %}

Differentiating Eq. (5) at fixed θᵢ gives the angular dispersion <span class=math-inline>dθₘ/dλ₀ = m/(n₂Λ cos θₘ)</span>: longer wavelengths are deflected more, the opposite of the ordering produced by a glass prism with normal dispersion.

{% include alert.html type="warning" content="**Order and angle signs are conventions.** Eq. (5) measures θᵢ and θₘ in the same rotational sense. Many grating texts and catalogues instead write <span class=math-inline>mλ = Λ(sin α + sin β)</span> for reflection gratings, with the two angles on opposite sides of the normal, and electromagnetic solvers differ in which order they label +1. Before comparing angles or efficiencies, check the convention against a known case: m = 0 must give the specular direction." %}

### Gratings and metasurfaces

The grating equation fixes where light can go; it does not determine how much goes into each order. That is set by the profile within one period. A period that imposes a linear phase ramp from 0 to 2π, a blazed grating, ideally sends all transmitted power into the single order m = +1. A metasurface beam deflector is such a period built from discrete subwavelength pillars, each imposing a local phase delay as described in the previous post. The pillars sit on a subwavelength lattice, so the lattice itself produces only the zero order; the deflection angle is set by the larger supercell period over which the phase ramps by 2π. Replacing mK in Eq. (6) by a continuous phase gradient gives the generalised law of refraction of [Yu et al. (Science, 2011)](https://doi.org/10.1126/science.1210713), which a later post on phase-gradient metasurfaces treats in detail.

### Try it

The simulation in Figure 2 evaluates Eq. (4) for N point-like slits and the grating equation, Eq. (5), for light in air (<span class=math-inline>n₁ = n₂ = 1</span>). Set λ₀, Λ, θᵢ, and N: the order diagram shows every propagating transmitted order as an arrow, the table lists the propagating orders together with the first evanescent order on each side, and the lower panel shows the far-field intensity normalised to N²I₁.

<figure class="blog-figure">
<iframe class="blog-sim" src="{{ '/blog/sims/interference-and-diffraction.html' | relative_url }}?lang=en" title="Grating equation and N-slit interference" style="width:100%;height:1060px;border:0" loading="lazy"></iframe>
<figcaption>Grating equation and N-slit interference. The transmitted orders, their angles, and the far-field intensity of N slits with period Λ, for vacuum wavelength λ₀ and angle of incidence θᵢ in air.<span class="explore"><strong>Try:</strong> at fixed λ₀ and Λ, change N from 2 to 40 and compare the peak positions and widths.</span></figcaption>
</figure>

{% include alert.html type="help" content="**Question 1.** In Figure 2, set <span class=math-inline>Λ = 1.6 µm</span> (the track pitch of a compact disc) and <span class=math-inline>θᵢ = 0</span>, first with <span class=math-inline>λ₀ = 633 nm</span> and then with <span class=math-inline>λ₀ = 450 nm</span>. How many orders propagate in each case, and at what angle does the first order leave?

<details><summary>Answer</summary><ol class=answer-steps>
<li><strong>Grating equation at normal incidence in air.</strong> <span class=step-eq><span class=math-inline>sin θₘ = mλ₀/Λ</span></span></li>
<li><strong>λ₀ = 633 nm.</strong> <span class=step-eq><span class=math-inline>λ₀/Λ = 0.396</span>: <span class=math-inline>θ<sub>±1</sub> = ±23.3°</span>, <span class=math-inline>θ<sub>±2</sub> = ±52.3°</span>; <span class=math-inline>m = ±3</span> gives <span class=math-inline>|sin θ| = 1.19</span>, evanescent. Five orders propagate.</span></li>
<li><strong>λ₀ = 450 nm.</strong> <span class=step-eq><span class=math-inline>λ₀/Λ = 0.281</span>: <span class=math-inline>θ<sub>±1</sub> = ±16.3°</span>, <span class=math-inline>θ<sub>±2</sub> = ±34.2°</span>, <span class=math-inline>θ<sub>±3</sub> = ±57.5°</span>; <span class=math-inline>m = ±4</span> gives <span class=math-inline>|sin θ| = 1.13</span>, evanescent. Seven orders propagate.</span></li>
<li><strong>Conclusion.</strong> The shorter wavelength is diffracted to smaller angles, so more orders fit within <span class=math-inline>|sin θ| ≤ 1</span>.</li>
</ol></details>" %}

{% include alert.html type="help" content="**Question 2.** Set <span class=math-inline>λ₀ = 633 nm</span>, <span class=math-inline>Λ = 500 nm</span>, and <span class=math-inline>θᵢ = 0</span>, so that only m = 0 propagates. Now increase θᵢ to 20°. Which order appears, and at what angle? What is the largest period for which the structure remains zero-order at <span class=math-inline>θᵢ = 20°</span>?

<details><summary>Answer</summary><ol class=answer-steps>
<li><strong>Grating equation in air.</strong> <span class=step-eq><span class=math-inline>sin θₘ = sin 20° + m × 633/500</span> = <span class=math-inline>0.342 + 1.266m</span></span></li>
<li><strong>m = +1.</strong> <span class=step-eq><span class=math-inline>sin θ₊₁ = 1.608 > 1</span>: evanescent.</span></li>
<li><strong>m = −1.</strong> <span class=step-eq><span class=math-inline>sin θ₋₁ = −0.924</span>, so <span class=math-inline>θ₋₁ ≈ −67.5°</span>: this order propagates, on the opposite side of the normal from the zero order.</span></li>
<li><strong>Zero-order condition.</strong> m = −1 stays evanescent while <span class=math-inline>sin θᵢ − λ₀/Λ < −1</span>: <span class=step-eq><span class=math-inline>Λ < λ₀/(1 + sin θᵢ)</span> = <span class=math-inline>633 nm / 1.342</span> ≈ <span class=math-inline>472 nm</span></span></li>
<li><strong>Conclusion.</strong> A structure that is subwavelength at normal incidence can diffract at oblique incidence. For a field of view up to θ<sub>max</sub> in air, the period must satisfy <span class=math-inline>Λ < λ₀/(1 + sin θ<sub>max</sub>)</span>.</li>
</ol></details>" %}

### Key clarifications

- **Interference and diffraction are the same physics.** Both are coherent superpositions of fields; the two names distinguish a few discrete sources from a continuous aperture.
- **The period sets the directions; the unit cell sets the powers.** Eq. (5) depends only on Λ, λ₀, θᵢ, and the refractive indices; the structure within one period determines how power is shared among the allowed orders.
- **The number of propagating orders is finite.** Orders with <span class=math-inline>|sin θₘ| > 1</span> are evanescent and carry no power to the far field.
- **A metasurface deflector is a grating with a designed unit cell.** Its pillars sit on a subwavelength lattice that by itself transmits only the zero order; the supercell period over which the phase ramps by 2π sets the deflection angle.

{% include section.html %}

## 한국어 버전 {#korean-version}

[이전 글]({{ '/blog/topics/2027-01-05-light-as-a-wave/' | relative_url }})에서는 위상차 Δφ가 안정된 두 결맞는 장이 세기 <span class=math-inline>I = I₁ + I₂ + 2√(I₁I₂) cos Δφ</span>를 만들고, 최댓값의 위치는 Δφ에만 의존함을 보였다. 이 글에서는 이 결과를 두 광원에서 여러 광원으로 확장한다. 호이겐스–프레넬 원리에 따르면 빛이 비추는 모든 개구는 결맞는 요소파 파원의 집합이 되며, 주기적인 개구에서 이 파원들에서 나온 요소파를 모두 더하면 회절격자 방정식을 얻는다. 회절격자는 가장 단순한 메타표면이다. 즉, 주기와 파장으로 정해지는 이산적인 방향으로만 빛을 보내는 주기 구조이다.

### 호이겐스–프레넬 원리

호이겐스(1690)는 파면의 모든 점이 요소파의 파원으로 작용하고, 이 요소파들의 포락면이 이후 시각의 파면을 이룬다고 제안하였다. 프레넬(1818)은 여기에 본질적인 내용을 더하였다. 즉, 요소파는 위상을 지니며 서로 간섭한다. 스칼라 단색광 기술에서 개구 Σ 뒤의 관측점 P에서의 장은 개구의 모든 점 Q에서 나온 요소파의 결맞는 중첩이다.

<div class="equation" markdown="1">

$$U(P) \propto \iint_{\Sigma} U(Q)\,\frac{e^{ikr}}{r}\,dS$$

</div>

여기서 r은 Q에서 P까지의 거리이고 <span class=math-inline>k = 2π/λ</span>이다. 엄밀한 키르히호프 및 레일리–조머펠트 공식에는 경사 인자와 앞 계수가 추가되며, 이는 푸리에 광학을 다루는 이후 글에서 설명한다. 이 글의 주제인 회절 빔의 방향을 구하는 데에는 식 (1)로 충분하다.

**회절**(diffraction)은 개구가 파면을 제한할 때 빛이 직진에서 벗어나는 현상이다. 물리적으로는 간섭과 같은 현상, 즉 장의 결맞는 중첩이다. 관례상 소수의 이산적인 광원의 중첩을 간섭, 연속적인 개구에 대한 중첩을 회절이라 부른다. 그림 1은 일렬로 놓인 좁은 슬릿들에서 나온 요소파가 슬릿에서 어느 정도 떨어진 곳에서 몇 개의 이산적인 각도로만 진행하는 평면파로 합쳐지는 모습을 보여 준다.

<figure class="blog-figure">
<iframe class="blog-sim" src="{{ '/blog/sims/interference-and-diffraction-huygens.html' | relative_url }}?lang=ko" title="회절격자 뒤의 호이겐스 요소파" style="width:100%;height:900px;border:0" loading="lazy"></iframe>
<figcaption>회절격자 뒤의 호이겐스 요소파. 평면파가 아래에서 간격 Λ인 좁은 슬릿 N개에 입사하며, 막 위쪽의 순간 스칼라 장은 슬릿마다 하나씩 방사되는 원통형 요소파의 중첩이다. 확대 그림은 이웃한 슬릿 사이의 경로차 Λ sin θ₁을 나타낸다.<span class="explore"><strong>해 보기:</strong> Λ를 고정하고 N을 2에서 12로 늘리며 빔의 방향은 그대로인 채 폭만 좁아짐을 확인하라.</span></figcaption>
</figure>

### 이중 슬릿

간격이 Λ(많은 교재에서는 d로 표기)인 두 좁은 슬릿에 공기 중에서 파장 λ인 단색 평면파가 수직으로 입사한다고 하자. 법선에서 θ만큼 기울어진 방향의 거리 <span class=math-inline>L ≫ Λ²/λ</span>에서 장을 관측한다. 이 원거리장, 즉 프라운호퍼 영역에서는 두 슬릿에서 관측점으로 가는 광선이 사실상 평행하며, 한 슬릿에서 나온 경로가 <span class=math-inline>Λ sin θ</span>만큼 길다(그림 1의 확대 그림). 따라서 위상차는 다음과 같다.

<div class="equation" markdown="1">

$$\Delta\varphi = \frac{2\pi}{\lambda}\,\Lambda\sin\theta$$

</div>

<span class=math-inline>I₁ = I₂</span>로 두고 두 빔 간섭 결과에 대입하면 <span class=math-inline>I(θ) = 4I₁ cos²(Δφ/2)</span>를 얻는다. 최댓값은 경로차가 파장의 정수배인 곳에서 나타난다.

<div class="equation" markdown="1">

$$\Lambda\sin\theta_m = m\lambda$$

</div>

정수 <span class=math-inline>m = 0, ±1, ±2, …</span>는 **회절 차수**(diffraction order)를 나타낸다. 거리 L에 놓인 스크린에서 간섭무늬의 간격은 작은 각도에서 <span class=math-inline>Δy ≈ λL/Λ</span>이다.

<details class="worked-example">
<summary><span class="we-tag">예제</span> He–Ne 레이저를 이용한 이중 슬릿 간섭무늬</summary>
<div class="we-body">
<p class="we-given"><strong>주어진 값:</strong> <span class=math-inline>λ = 633 nm</span>, <span class=math-inline>Λ = 50 µm</span>, <span class=math-inline>L = 1 m</span>.</p>
<ol class="we-steps">
<li><strong>원거리장 조건 확인.</strong> <span class=step-eq><span class=math-inline>Λ²/λ</span> = <span class=math-inline>(50 µm)² / 0.633 µm</span> ≈ <span class=math-inline>3.9 mm</span> ≪ <span class=math-inline>1 m</span></span></li>
<li><strong>식 (3)으로 1차 각도 계산.</strong> <span class=step-eq><span class=math-inline>sin θ₁ = λ/Λ</span> = <span class=math-inline>0.01266</span>, 따라서 <span class=math-inline>θ₁ ≈ 0.725°</span></span></li>
<li><strong>스크린 위의 간섭무늬 간격.</strong> <span class=step-eq><span class=math-inline>Δy ≈ λL/Λ</span> = <span class=math-inline>0.633 µm × 1 m / 50 µm</span> ≈ <span class=math-inline>12.7 mm</span></span></li>
</ol>
<p class="we-result"><strong>결과:</strong> 간섭무늬 간격은 12.7 mm로 눈으로 쉽게 구별된다. <span class=math-inline>θ₁ < 1°</span>이므로 작은 각도 근사가 정확하다.</p>
</div>
</details>

{% include alert.html type="warning" content="**파장 수준의 주기에서는 작은 각도 공식이 성립하지 않는다.** <span class=math-inline>Δy ≈ λL/Λ</span>와 <span class=math-inline>θ ≈ mλ/Λ</span>는 수 도 이내의 각도에서만 성립한다. 주기 Λ가 파장의 몇 배 이하인 회절격자와 메타표면은 20–70°로 회절시키므로, 식 (3) 또는 식 (5)의 sin θ를 그대로 쓰고 스크린 위의 위치는 <span class=math-inline>y = L tan θ</span>로 계산해야 한다." %}

### N개 슬릿: 같은 각도, 더 날카로운 극대

간격이 같은 N개의 슬릿에서는 이웃한 슬릿 사이의 위상차가 모두 식 (2)의 Δφ로 같다. 페이저 합은 등비급수가 되며, 그 절댓값 제곱은 다음과 같다.

<div class="equation" markdown="1">

$$I(\theta) = I_1 \left[\frac{\sin(N\Delta\varphi/2)}{\sin(\Delta\varphi/2)}\right]^2$$

</div>

여기서 I₁은 슬릿 하나에서 나오는 세기이다. 이로부터 세 가지 성질을 얻는다.

- **주극대**는 <span class=math-inline>Δφ = 2πm</span>, 즉 식 (3)의 각도에서 정확히 나타난다. 이때 N개의 페이저가 모두 같은 방향을 향하며 <span class=math-inline>I = N²I₁</span>이다.
- 이웃한 두 주극대 사이에는 N − 1개의 영점과 N − 2개의 약한 부극대가 있다.
- 주극대 옆의 첫 영점은 <span class=math-inline>Δφ = 2πm ± 2π/N</span>에 있으므로, 각 주극대의 반폭은 <span class=math-inline>Δ(sin θ) = λ/(NΛ)</span>이다.

극대의 높이는 N²에 비례하고 폭은 1/N에 비례하므로, 각 차수의 전력은 N에 비례한다. 이는 광원 N개에서 기대되는 결과이며, 간섭이 전력을 생성하지 않고 재분배할 뿐임을 다시 보여 준다. 이 좁아짐 덕분에 회절격자를 분광기에 사용할 수 있다. 파장 차가 δλ인 두 빛은 m차에서 <span class=math-inline>λ/δλ ≤ mN</span>일 때 분해되며, mN을 회절격자의 **분해능**(resolving power)이라 한다.

{% include alert.html type="info" content="**주기는 각도를, 주기의 수는 폭을 정한다.** 회절 차수의 위치는 λ와 Λ에만 의존한다. 더 많은 주기를 조명하면 각 차수의 각도 폭은 좁아지지만 위치는 변하지 않는다." %}

슬릿 폭이 유한하면 식 (4)에 단일 슬릿 회절 무늬가 곱해지며, 이에 따라 전력이 차수 사이에 불균등하게 분배된다. 한 주기 안의 구조가 이 분배를 어떻게 결정하는지는 푸리에 광학을 다루는 이후 글에서 다룬다.

### 회절격자 방정식

식 (3)은 슬릿, 홈, 두께나 굴절률의 주기적 변조 등 모든 주기 구조로 일반화된다. 굴절률 n₁인 매질에서 입사각 θᵢ로 입사한 평면파가 굴절률 n₂인 매질로 회절될 때, 각 차수가 진행하는 각도 θₘ은 **회절격자 방정식**(grating equation)으로 주어진다.

<div class="equation" markdown="1">

$$n_2\sin\theta_m = n_1\sin\theta_i + m\,\frac{\lambda_0}{\Lambda}$$

</div>

여기서 λ₀는 진공 파장이며, 모든 각도는 격자 법선으로부터 같은 회전 방향으로 측정한다. 이 식은 파수 벡터로 직접 해석할 수 있다. 입사파의 접선 방향 파수는 <span class=math-inline>k<sub>x,i</sub> = n₁k₀ sin θᵢ</span>이며, <span class=math-inline>k₀ = 2π/λ₀</span>이다. 주기 Λ인 구조는 격자 파수 <span class=math-inline>K = 2π/Λ</span>의 정수배만을 더하거나 뺄 수 있다.

<div class="equation" markdown="1">

$$k_{x,m} = k_{x,i} + mK$$

</div>

식 (5)에 k₀를 곱하면 식 (6)을 얻는다. 이는 표면을 따른 위상 정합 조건이며, m = 0만 존재하는 균일한 경계면에서 스넬의 법칙을 주는 것과 같은 조건이다.

어떤 차수가 전파하려면 <span class=math-inline>|k<sub>x,m</sub>| ≤ n₂k₀</span>, 즉 <span class=math-inline>|sin θₘ| ≤ 1</span>이어야 한다. 이 조건을 만족하지 않는 차수는 **소멸파**(evanescent wave)이다. 그 장은 격자에서 멀어질수록 지수적으로 감쇠하며 원거리장으로 전력을 전달하지 않는다. 따라서 전파하는 차수의 수는 유한하다. 특히 수직 입사에서 <span class=math-inline>Λ < λ₀/n₂</span>이면 투과 쪽으로는 m = 0만 전파한다.

{% include alert.html type="info" content="**주기가 λ₀/n보다 작으면 0차만 전파한다.** 서브파장 주기 구조는 빛을 새로운 방향으로 보낼 수 없으며, 직접 투과하고 반사하는 빔의 진폭, 위상, 편광만을 바꿀 수 있다. 메타표면의 단위 셀은 바로 이 영역에서 설계된다." %}

θᵢ를 고정하고 식 (5)를 미분하면 각분산 <span class=math-inline>dθₘ/dλ₀ = m/(n₂Λ cos θₘ)</span>을 얻는다. 즉, 파장이 길수록 더 크게 꺾이며, 이는 정상 분산을 갖는 유리 프리즘과 반대 순서이다.

{% include alert.html type="warning" content="**차수와 각도의 부호는 관례이다.** 식 (5)는 θᵢ와 θₘ을 같은 회전 방향으로 측정한다. 많은 회절격자 교재와 제품 카탈로그는 반사형 회절격자에 대해 두 각도를 법선의 반대쪽에서 측정하여 <span class=math-inline>mλ = Λ(sin α + sin β)</span>로 쓰며, 전자기 해석 프로그램마다 +1차로 부르는 차수도 다르다. 각도나 효율을 비교하기 전에 알려진 경우로 관례를 확인해야 한다. m = 0은 반드시 정반사 방향을 주어야 한다." %}

### 회절격자와 메타표면

회절격자 방정식은 빛이 갈 수 있는 방향을 정할 뿐, 각 차수로 얼마나 가는지는 정하지 않는다. 이는 한 주기 안의 분포가 결정한다. 한 주기에 걸쳐 0에서 2π까지 선형으로 증가하는 위상을 부여하는 블레이즈 회절격자는 이상적으로 투과 전력 전부를 m = +1 한 차수로 보낸다. 메타표면 빔 편향기는 이러한 주기를 이산적인 서브파장 기둥으로 구현한 것이며, 각 기둥은 이전 글에서 설명한 국소 위상 지연을 부여한다. 기둥들은 서브파장 격자 위에 놓이므로 이 격자 자체는 0차만 만들고, 편향각은 위상이 2π만큼 증가하는 더 큰 슈퍼셀 주기가 정한다. 식 (6)의 mK를 연속적인 위상 기울기로 바꾸면 [Yu 등(Science, 2011)](https://doi.org/10.1126/science.1210713)의 일반화된 굴절 법칙을 얻으며, 이는 위상 기울기 메타표면을 다루는 이후 글에서 자세히 설명한다.

### 직접 해 보기

그림 2의 시뮬레이션은 공기 중(<span class=math-inline>n₁ = n₂ = 1</span>)에서 점 슬릿 N개에 대한 식 (4)와 회절격자 방정식(식 (5))을 계산한다. λ₀, Λ, θᵢ, N을 설정하면 차수 그림은 전파하는 모든 투과 차수를 화살표로 나타내고, 표는 전파하는 차수와 양쪽의 첫 소멸파 차수를 나열하며, 아래 패널은 N²I₁로 정규화한 원거리장 세기를 보여 준다.

<figure class="blog-figure">
<iframe class="blog-sim" src="{{ '/blog/sims/interference-and-diffraction.html' | relative_url }}?lang=ko" title="회절격자 방정식과 N개 슬릿의 간섭" style="width:100%;height:1060px;border:0" loading="lazy"></iframe>
<figcaption>회절격자 방정식과 N개 슬릿의 간섭. 공기 중에서 진공 파장 λ₀, 입사각 θᵢ인 빛이 주기 Λ인 슬릿 N개에 입사할 때의 투과 차수, 그 각도, 원거리장 세기.<span class="explore"><strong>해 보기:</strong> λ₀와 Λ를 고정하고 N을 2에서 40으로 바꾸며 극대의 위치와 폭을 비교하라.</span></figcaption>
</figure>

{% include alert.html type="help" content="**문제 1.** 그림 2에서 <span class=math-inline>Λ = 1.6 µm</span>(콤팩트 디스크의 트랙 간격), <span class=math-inline>θᵢ = 0</span>으로 두고, 먼저 <span class=math-inline>λ₀ = 633 nm</span>, 다음에 <span class=math-inline>λ₀ = 450 nm</span>로 설정하라. 각 경우에 몇 개의 차수가 전파하며, 1차는 어느 각도로 진행하는가?

<details><summary>풀이</summary><ol class=answer-steps>
<li><strong>공기 중 수직 입사에서의 회절격자 방정식.</strong> <span class=step-eq><span class=math-inline>sin θₘ = mλ₀/Λ</span></span></li>
<li><strong>λ₀ = 633 nm.</strong> <span class=step-eq><span class=math-inline>λ₀/Λ = 0.396</span>: <span class=math-inline>θ<sub>±1</sub> = ±23.3°</span>, <span class=math-inline>θ<sub>±2</sub> = ±52.3°</span>. <span class=math-inline>m = ±3</span>이면 <span class=math-inline>|sin θ| = 1.19</span>로 소멸파이다. 5개 차수가 전파한다.</span></li>
<li><strong>λ₀ = 450 nm.</strong> <span class=step-eq><span class=math-inline>λ₀/Λ = 0.281</span>: <span class=math-inline>θ<sub>±1</sub> = ±16.3°</span>, <span class=math-inline>θ<sub>±2</sub> = ±34.2°</span>, <span class=math-inline>θ<sub>±3</sub> = ±57.5°</span>. <span class=math-inline>m = ±4</span>이면 <span class=math-inline>|sin θ| = 1.13</span>으로 소멸파이다. 7개 차수가 전파한다.</span></li>
<li><strong>결론.</strong> 파장이 짧을수록 더 작은 각도로 회절되므로 <span class=math-inline>|sin θ| ≤ 1</span> 안에 더 많은 차수가 들어간다.</li>
</ol></details>" %}

{% include alert.html type="help" content="**문제 2.** <span class=math-inline>λ₀ = 633 nm</span>, <span class=math-inline>Λ = 500 nm</span>, <span class=math-inline>θᵢ = 0</span>으로 두면 m = 0만 전파한다. 이제 θᵢ를 20°로 높여라. 어느 차수가 나타나며, 그 각도는 얼마인가? <span class=math-inline>θᵢ = 20°</span>에서 0차만 남도록 하는 최대 주기는 얼마인가?

<details><summary>풀이</summary><ol class=answer-steps>
<li><strong>공기 중의 회절격자 방정식.</strong> <span class=step-eq><span class=math-inline>sin θₘ = sin 20° + m × 633/500</span> = <span class=math-inline>0.342 + 1.266m</span></span></li>
<li><strong>m = +1.</strong> <span class=step-eq><span class=math-inline>sin θ₊₁ = 1.608 > 1</span>이므로 소멸파이다.</span></li>
<li><strong>m = −1.</strong> <span class=step-eq><span class=math-inline>sin θ₋₁ = −0.924</span>, 따라서 <span class=math-inline>θ₋₁ ≈ −67.5°</span>. 이 차수는 전파하며, 법선을 기준으로 0차의 반대쪽으로 진행한다.</span></li>
<li><strong>0차만 남는 조건.</strong> <span class=math-inline>sin θᵢ − λ₀/Λ < −1</span>이면 m = −1은 소멸파로 남는다. <span class=step-eq><span class=math-inline>Λ < λ₀/(1 + sin θᵢ)</span> = <span class=math-inline>633 nm / 1.342</span> ≈ <span class=math-inline>472 nm</span></span></li>
<li><strong>결론.</strong> 수직 입사에서 서브파장인 구조도 비스듬한 입사에서는 회절을 일으킬 수 있다. 공기 중에서 시야각 θ<sub>max</sub>까지 0차만 남기려면 <span class=math-inline>Λ < λ₀/(1 + sin θ<sub>max</sub>)</span>이어야 한다.</li>
</ol></details>" %}

### 핵심 정리

- **간섭과 회절은 같은 물리 현상이다.** 둘 다 장의 결맞는 중첩이며, 두 이름은 소수의 이산적인 광원과 연속적인 개구를 구별할 뿐이다.
- **주기는 방향을, 단위 셀은 전력 분배를 정한다.** 식 (5)는 Λ, λ₀, θᵢ, 굴절률에만 의존하며, 허용된 차수 사이의 전력 분배는 한 주기 안의 구조가 결정한다.
- **전파하는 차수의 수는 유한하다.** <span class=math-inline>|sin θₘ| > 1</span>인 차수는 소멸파이며 원거리장으로 전력을 전달하지 않는다.
- **메타표면 편향기는 단위 셀을 설계한 회절격자이다.** 기둥들이 놓인 서브파장 격자는 그 자체로는 0차만 투과시키며, 위상이 2π만큼 증가하는 슈퍼셀 주기가 편향각을 정한다.

<script>
  /* size each simulation frame to its content */
  window.addEventListener("message", function (e) {
    if (!e.data || typeof e.data.simHeight !== "number") return;
    document.querySelectorAll("iframe.blog-sim").forEach(function (f) {
      if (f.contentWindow === e.source) f.style.height = Math.ceil(e.data.simHeight) + 8 + "px";
    });
  });
</script>
