---
published: true
title: "Light as a wave"
title_kr: "파동으로서의 빛"
section: topics
topic: wave-optics
part: 1
date: 2027-01-05
author: trevon-badloe
tags: wave-optics
summary: "The scalar description of a monochromatic wave, phasor notation, and two-beam interference. Detectors measure intensity, but relative phase determines the intensity distribution; optical elements, metasurfaces included, are best viewed as devices that impose a spatial phase profile."
summary_kr: "단색 파동의 스칼라 기술, 페이저 표기법, 두 빔 간섭을 다룬다. 검출기는 세기를 측정하지만 세기 분포는 상대 위상이 결정하며, 메타표면을 포함한 광학 소자는 공간적 위상 분포를 부여하는 장치로 이해할 수 있다."
try_it: interactive simulation
goals:
  - Write a monochromatic plane wave in terms of amplitude, wavenumber, angular frequency, and phase
  - Use phasor notation to superpose fields of the same frequency
  - Explain why intensity detectors are insensitive to absolute phase
  - Derive and interpret the two-beam interference formula, including the role of coherence
  - Describe lenses, gratings, and metasurfaces as spatial phase profiles
goals_kr:
  - 단색 평면파를 진폭, 파수, 각진동수, 위상으로 표현하기
  - 페이저 표기법으로 같은 진동수의 장을 중첩하기
  - 세기 검출기가 절대 위상을 측정할 수 없는 이유 설명하기
  - 두 빔 간섭 식을 유도하고 결맞음의 역할을 포함해 해석하기
  - 렌즈, 회절격자, 메타표면을 공간적 위상 분포로 설명하기
prerequisites: "Undergraduate electromagnetism at the level of Maxwell's equations; complex numbers and Euler's formula."
prerequisites_kr: "맥스웰 방정식 수준의 학부 전자기학, 복소수와 오일러 공식."
reading:
  - Hecht, *Optics*, ch. 2 and 7; Saleh & Teich, *Fundamentals of Photonics*, ch. 2
  - "[Interference of light](https://hyperphysics.gsu.edu/hbase/phyopt/interfcon.html), HyperPhysics"
  - "Yu et al., [Light propagation with phase discontinuities](https://doi.org/10.1126/science.1210713), Science 334, 333 (2011)"
glossary:
  - en: Amplitude
    kr: 진폭
    plain: Peak magnitude of an oscillating field; the intensity scales with its square.
    plain_kr: 진동하는 장의 최댓값. 세기는 진폭의 제곱에 비례한다.
  - en: Wavelength
    kr: 파장
    plain: Spatial period of a wave, the distance between adjacent maxima; <span class=math-inline>λ = 2π/k</span>.
    plain_kr: 파동의 공간 주기, 즉 이웃한 최댓값 사이의 거리. <span class=math-inline>λ = 2π/k</span>.
  - en: Frequency
    kr: 진동수
    plain: Number of oscillation periods per unit time at a fixed point; <span class=math-inline>ν = ω/2π</span>, and <span class=math-inline>c = λν</span> in vacuum.
    plain_kr: 고정된 지점에서 단위 시간당 진동 주기의 수. <span class=math-inline>ν = ω/2π</span>이며 진공에서 <span class=math-inline>c = λν</span>.
  - en: Phase
    kr: 위상
    plain: Argument of the oscillatory term, <span class=math-inline>kz − ωt + φ₀</span>; only phase differences between fields are observable.
    plain_kr: 진동 항의 인수(argument) <span class=math-inline>kz − ωt + φ₀</span>. 관측 가능한 것은 장 사이의 위상차뿐이다.
  - en: Phasor
    kr: 페이저
    plain: Complex amplitude Ũ = A e<sup>iφ</sup> of a time-harmonic field; superposition becomes vector addition in the complex plane.
    plain_kr: 시간 조화 장의 복소 진폭 Ũ = A e<sup>iφ</sup>. 중첩이 복소평면에서의 벡터 합으로 바뀐다.
  - en: Intensity
    kr: 세기
    plain: Time-averaged power per unit area, proportional to <span class=math-inline>|Ũ|²</span>; the quantity a photodetector measures.
    plain_kr: 단위 면적당 시간 평균 전력으로 <span class=math-inline>|Ũ|²</span>에 비례한다. 광검출기가 측정하는 양.
  - en: Interference
    kr: 간섭
    plain: The cross term <span class=math-inline>2√(I₁I₂) cos Δφ</span> in the intensity of a coherent superposition; it redistributes power in space.
    plain_kr: 결맞는 중첩의 세기에 나타나는 교차항 <span class=math-inline>2√(I₁I₂) cos Δφ</span>. 에너지를 공간적으로 재분배한다.
  - en: Wavefront
    kr: 파면
    plain: Surface of constant phase; normal to the propagation direction in an isotropic medium.
    plain_kr: 위상이 일정한 면. 등방성 매질에서는 진행 방향에 수직이다.
---

Amplitude, wavelength, and phase appear on the first page of almost every optics paper. Amplitude and wavelength map directly onto measurable quantities, intensity and spectrum; phase does not. It cannot be recorded by a single intensity measurement, yet it determines how light propagates, interferes, and focuses. This post sets up the scalar description of monochromatic light, introduces the phasor notation used throughout this blog, and argues that optical elements, from refractive lenses to metasurfaces, are best understood as devices that impose a spatial phase profile on a wavefront.

### The monochromatic plane wave

Consider a linearly polarised, monochromatic plane wave of wavelength λ and frequency ν, propagating along z in a homogeneous, isotropic medium. Treating one Cartesian component of the electric field as a scalar,

<div class="equation" markdown="1">

$$E(z,t) = A\cos(kz - \omega t + \varphi_0)$$

</div>

where the quantities are defined as follows.

- **Amplitude** A (진폭): the peak value of the field.
- **Wavenumber** k = 2π/λ, where the **wavelength** λ (파장) is the spatial period, the distance between adjacent maxima. Green light has λ ≈ 530 nm in vacuum.
- **Angular frequency** ω = 2πν, where ν is the temporal **frequency** (진동수). In vacuum ω = ck, equivalently c = λν.
- **Phase** (위상) φ(z,t) = kz − ωt + φ₀: the argument of the cosine, which specifies the position within one oscillation period at a given point in space and time.

The constant φ₀ only fixes an origin. For a single wave it carries no physical information, since a shift of the time or space origin removes it. Only the *relative* phase between two or more fields is observable, and that distinction underlies everything that follows.

Phase accumulates linearly with propagation distance, 2π per wavelength. In a medium of refractive index n the wavenumber is nk₀, with k₀ = 2π/λ₀ the vacuum wavenumber, and the wavelength is reduced to λ₀/n. A layer of thickness d therefore imposes the phase delay

<div class="equation" markdown="1">

$$\Delta\varphi_{\text{slab}} = \frac{2\pi}{\lambda_0}\, n\, d$$

</div>

and, relative to the phase Δφ₀ = 2πd/λ₀ accumulated over the same distance in free space,

<div class="equation" markdown="1">

$$\Delta\varphi_{\text{slab}} - \Delta\varphi_0 = \frac{2\pi}{\lambda_0}\,(n-1)\, d$$

</div>

This relative delay, Eq. (3), is the quantity that matters when two paths are later compared. In the animation of Figure 1, points of constant phase travel at c in free space and at c/n inside the slab, while probes at fixed positions show that the local field oscillates at the same frequency before, inside, and after the slab.

<details class="worked-example">
<summary><span class="we-tag">Worked example</span> Phase delay of a 1 µm glass layer</summary>
<div class="we-body">
<p class="we-given"><strong>Given:</strong> <span class=math-inline>n = 1.5</span>, <span class=math-inline>d = 1 µm</span>, <span class=math-inline>λ₀ = 530 nm</span>.</p>
<ol class="we-steps">
<li><strong>Extra optical path.</strong> <span class=step-eq><span class=math-inline>(n − 1)d</span> = <span class=math-inline>0.5 × 1 µm</span> = <span class=math-inline>0.5 µm</span></span></li>
<li><strong>Express it in vacuum wavelengths.</strong> <span class=step-eq><span class=math-inline>0.5 µm / 0.530 µm</span> = <span class=math-inline>0.943</span></span></li>
<li><strong>Convert to phase with Eq. (3).</strong> <span class=step-eq><span class=math-inline>Δφ<sub>slab</sub> − Δφ₀</span> = <span class=math-inline>2π × 0.943</span> ≈ <span class=math-inline>1.89π</span> ≈ <span class=math-inline>5.93 rad</span></span></li>
<li><strong>Reduce modulo 2π.</strong> <span class=step-eq><span class=math-inline>1.89π − 2π</span> = <span class=math-inline>−0.11π</span> ≈ <span class=math-inline>−0.36 rad</span> (about −20°)</span></li>
</ol>
<p class="we-result"><strong>Result:</strong> a layer only 1 µm thick delays the field by almost a full cycle. For monochromatic light, an interference measurement cannot distinguish this from a phase advance of 0.36 rad. A delay of exactly π requires <span class=math-inline>d = λ₀ / [2(n − 1)] = 530 nm</span>.</p>
</div>
</details>

<figure class="blog-figure">
<iframe class="blog-sim" src="{{ '/blog/sims/light-as-a-wave-slab.html' | relative_url }}?lang=en" title="Phase delay in a dielectric slab" style="width:100%;height:600px;border:0" loading="lazy"></iframe>
<figcaption>Phase delay in a dielectric slab (n adjustable, d = 3λ₀). Points of constant phase move at c in free space and at c/n inside the slab; probes at fixed positions oscillate at the same frequency everywhere.<span class="explore"><strong>Try:</strong> raise n from 1 to 2 and watch the wavelength inside the slab shorten while the probes keep the same frequency.</span></figcaption>
</figure>

{% include alert.html type="info" content="**Frequency does not change at an interface.** The tangential field must be continuous at every instant, so the field oscillates at the source frequency ν on both sides; only the wavelength (λ₀/n) and the phase velocity (c/n) depend on the medium. This is why an object does not change colour when viewed under water. Perceived colour is set by the photon energy E = hν absorbed in the photoreceptors, and by the time light reaches the retina it is propagating in the vitreous humour (n ≈ 1.34) whatever medium it crossed before. Spectral colour is therefore a property of frequency; labelling it by the vacuum wavelength λ₀ is a convention." %}

A refractive lens imposes a spatially varying phase delay through this mechanism, by varying d across its aperture. A dielectric metasurface uses a related one: subwavelength pillars of different cross-section have different effective indices, and therefore impose different local phase delays.

### Phasor notation

For time-harmonic fields, superposition is handled most efficiently with complex exponentials. Using Euler's formula, <span class=math-inline>e<sup>iθ</sup></span> = cos θ + i sin θ, the real field is written as the real part of a complex field:

<div class="equation" markdown="1">

$$\begin{gathered} E(z,t) = \mathrm{Re}\left[\,\tilde{U}(z)\,e^{-i\omega t}\right] \\ \tilde{U}(z) = A\,e^{i(kz+\varphi_0)} \end{gathered}$$

</div>

The complex amplitude Ũ, or **phasor** (페이저), stores the amplitude as its modulus and the phase as its argument. All fields at frequency ω share the factor <span class=math-inline>e<sup>−iωt</sup></span>, so it can be suppressed and the analysis carried out entirely with complex amplitudes.

Superposition then reduces to vector addition in the complex plane, which replaces trigonometric identities with linear algebra. Diffraction integrals, transfer-matrix methods, and metasurface design all build on this representation.

{% include alert.html type="warning" content="**Sign convention.** Some texts and electromagnetic solvers write <span class=math-inline>e<sup>+iωt</sup></span> (or <span class=math-inline>e<sup>+jωt</sup></span>) instead of <span class=math-inline>e<sup>−iωt</sup></span>. Both conventions are common in textbooks and in simulation software. Nothing physical changes, but the sign of every phase flips, so check which one a paper or a solver uses before comparing numbers." %}

### Detectors measure intensity

At optical frequencies, about 5.7 × 10¹⁴ Hz for λ = 530 nm, no detector resolves the field oscillation. Photodiodes, image sensors, and the retina respond to the time-averaged **intensity** (세기):

<div class="equation" markdown="1">

$$I \propto \langle E^2 \rangle_t = \tfrac{1}{2}A^2 \propto |\tilde{U}|^2$$

</div>

The prefactor nε₀c/2 that converts this to irradiance is omitted.

{% include alert.html type="info" content="**Detectors are blind to absolute phase.** Because <span class=math-inline>|Ũe<sup>iθ</sup>|²</span> = <span class=math-inline>|Ũ|²</span> for any θ, a single intensity measurement is invariant to a global phase. Phase becomes accessible only through interference, that is, by measuring the intensity of a superposition of fields. Interferometry, holography, and phase-retrieval methods all rest on this." %}

### Two-beam interference

For two fields of equal frequency and polarisation, with intensities I₁ and I₂ and phase difference Δφ, the squared modulus of the phasor sum gives

<div class="equation" markdown="1">

$$I = I_1 + I_2 + 2\sqrt{I_1 I_2}\,\cos\Delta\varphi$$

</div>

The first two terms are the incoherent sum. The cross term, the **interference** (간섭) term, varies between ±2√(I₁I₂) with Δφ:

- Δφ = 2πm: constructive interference. For I₁ = I₂, I = 4I₁.
- Δφ = (2m + 1)π: destructive interference. For I₁ = I₂, I = 0.
- Intermediate values of Δφ give intermediate intensities.

The contrast between maxima and minima depends only on the intensity ratio I₁/I₂, whereas the positions of the maxima and minima depend only on Δφ. Energy is conserved: averaged over a fringe period the interference term vanishes, so interference redistributes power in space rather than creating or destroying it.

The cross term survives time averaging only if Δφ is stable over the detector's integration time. For mutually incoherent sources Δφ fluctuates randomly, ⟨cos Δφ⟩ = 0, and I = I₁ + I₂. Coherence is treated in a later post in this topic.

### Optical elements as phase profiles

These results combine into a single principle. Detectors register intensity, and the intensity distribution of a superposition is set by the relative phases of its components. Controlling the spatial phase profile of a wavefront therefore controls where the light goes. This is a productive way to view any passive optical element:

- **Refractive lens:** a thickness variation imposes a radially varying phase delay such that all paths to the focal point arrive in phase. The required profile is derived in a later post on lenses.
- **Diffraction grating:** a periodic phase modulation restricts the transmitted field to a discrete set of angles. This is the subject of the next post.
- **Metasurface:** an array of subwavelength nanostructures imposes a locally chosen phase delay. Because phase is defined modulo 2π, the profile can be wrapped into [0, 2π), which reduces the element thickness to the order of a wavelength. [Yu et al. (Science, 2011)](https://doi.org/10.1126/science.1210713) showed that a phase gradient along an interface modifies the laws of reflection and refraction, which they formulated as generalised Snell's laws.

{% include alert.html type="info" content="**Metasurface design is an inverse problem.** Specify the target phase at each point of the surface, then select nanostructures that physically realise it." %}

### Try it

The simulation in Figure 2 runs in the browser. It lets you set A₁, A₂, and Δφ, and shows the two fields, their phasor sum, and the resulting intensity. Sweeping Δφ from 0 to 2π traces out the cos Δφ dependence of the interference term; making the amplitudes unequal reduces the contrast between maxima and minima without moving them.

<figure class="blog-figure">
<iframe class="blog-sim" src="{{ '/blog/sims/light-as-a-wave.html' | relative_url }}?lang=en" title="Two-beam interference" style="width:100%;height:900px;border:0" loading="lazy"></iframe>
<figcaption>Two-beam interference. Set the amplitudes A₁ and A₂ and the phase difference Δφ; the panels show the fields, their phasor sum, and the intensity I(Δφ).<span class="explore"><strong>Try:</strong> set A₁ = A₂ and step Δφ through 0, π/2, and π.</span></figcaption>
</figure>

{% include alert.html type="help" content="**Question 1.** Set <span class=math-inline>A₁ = 1</span> and <span class=math-inline>A₂ = 0.5</span> in Figure 2 and sweep Δφ. What are <span class=math-inline>I<sub>max</sub></span> and <span class=math-inline>I<sub>min</sub></span>, and why can the intensity never reach 0 or 4?

<details><summary>Answer</summary><ol class=answer-steps>
<li><strong>Bound the resultant.</strong> By the triangle inequality the phasor sum satisfies <span class=math-inline>|A₁ − A₂|</span> ≤ <span class=math-inline>|Ũ₁ + Ũ₂|</span> ≤ <span class=math-inline>A₁ + A₂</span>.</li>
<li><strong>Maximum at Δφ = 0.</strong> <span class=step-eq><span class=math-inline>I<sub>max</sub></span> = <span class=math-inline>(A₁ + A₂)²</span> = <span class=math-inline>1.5²</span> = <span class=math-inline>2.25</span></span></li>
<li><strong>Minimum at Δφ = π.</strong> <span class=step-eq><span class=math-inline>I<sub>min</sub></span> = <span class=math-inline>(A₁ − A₂)²</span> = <span class=math-inline>0.5²</span> = <span class=math-inline>0.25</span></span></li>
<li><strong>Why not 0 or 4.</strong> Complete cancellation needs two phasors of equal length pointing in opposite directions, so I = 0 requires A₁ = A₂; I = 4 requires A₁ = A₂ = 1.</li>
</ol></details>" %}

{% include alert.html type="help" content="**Question 2.** In Figure 1 (<span class=math-inline>d = 3λ₀</span>), set <span class=math-inline>n = 1.5</span> and then <span class=math-inline>n = 2.0</span>. Which slab leaves the transmitted field in phase with the free-space reference, and which in antiphase?

<details><summary>Answer</summary><ol class=answer-steps>
<li><strong>Apply Eq. (3) with d = 3λ₀.</strong> <span class=step-eq><span class=math-inline>Δφ<sub>slab</sub> − Δφ₀</span> = <span class=math-inline>2π(n − 1) × 3</span> = <span class=math-inline>6π(n − 1)</span></span></li>
<li><strong>n = 1.5.</strong> The delay is 3π, which is π modulo 2π: the field is in antiphase. The slab holds 4.5 wavelengths instead of 3.</li>
<li><strong>n = 2.0.</strong> The delay is 6π, which is 0 modulo 2π: the field is in phase. The slab holds exactly three extra wavelengths.</li>
<li><strong>Conclusion.</strong> Interference depends only on the delay modulo 2π, so a higher index does not necessarily give a larger observable phase shift. Metasurfaces exploit exactly this by wrapping their phase profiles into [0, 2π).</li>
</ol></details>" %}

### Key clarifications

- **Only relative phase is observable.** A global phase cancels in <span class=math-inline>|Ũ|²</span> and can be removed by a change of origin.
- **Interference redistributes power.** A minimum at one position is balanced by maxima elsewhere; integrated over the whole pattern, the total power equals that of the incoherent sum.
- **Coherent and incoherent superpositions differ.** Mutually incoherent beams add in intensity, I = I₁ + I₂; for two equal coherent beams the local intensity lies anywhere between 0 and 4I₁, depending on Δφ.
- **Metasurfaces obey the same physics as conventional optics.** The governing principle, imposing a spatial phase profile, is the same. What differs is the mechanism (propagation, resonant, or geometric phase in subwavelength structures) and the resulting thickness and design freedom.

{% include section.html %}

## 한국어 버전 {#korean-version}

진폭, 파장, 위상은 거의 모든 광학 논문의 첫 페이지에 등장하는 양이다. 진폭과 파장은 세기와 스펙트럼이라는 측정 가능한 양에 직접 대응하지만, 위상은 그렇지 않다. 위상은 한 번의 세기 측정으로는 기록되지 않지만, 빛의 전파, 간섭, 집속을 결정한다. 이 글에서는 단색광의 스칼라 기술을 정리하고, 이 블로그 전반에서 쓰는 페이저 표기법을 소개한 뒤, 굴절 렌즈에서 메타표면까지의 광학 소자를 파면에 공간적 위상 분포를 부여하는 장치로 이해하는 것이 가장 유용하다는 점을 보인다.

### 단색 평면파

파장 λ, 진동수 ν인 선편광 단색 평면파가 균질하고 등방적인 매질에서 z 방향으로 진행한다고 하자. 전기장의 한 직교 좌표 성분을 스칼라로 다루면

<div class="equation" markdown="1">

$$E(z,t) = A\cos(kz - \omega t + \varphi_0)$$

</div>

이고, 각 양은 다음과 같이 정의된다.

- **진폭**(amplitude) A: 장의 최댓값.
- **파수**(wavenumber) k = 2π/λ. 여기서 **파장**(wavelength) λ는 공간 주기, 즉 이웃한 최댓값 사이의 거리이다. 녹색광의 진공 파장은 약 530 nm이다.
- **각진동수**(angular frequency) ω = 2πν. ν는 시간적 **진동수**(frequency)이며, 진공에서 ω = ck, 즉 c = λν이다.
- **위상**(phase) φ(z,t) = kz − ωt + φ₀: 코사인 함수의 인수(argument)로, 주어진 시공간 지점에서 한 진동 주기 내의 위치를 나타낸다.

상수 φ₀는 원점을 정할 뿐이다. 파동이 하나라면 시간 또는 공간의 원점을 옮겨 없앨 수 있으므로 물리적 정보를 담고 있지 않다. 관측 가능한 것은 둘 이상의 장 사이의 *상대* 위상뿐이며, 이 구분이 이후 논의의 토대가 된다.

위상은 전파 거리에 따라 선형적으로 누적되며, 한 파장마다 2π씩 증가한다. 굴절률 n인 매질에서는 파수가 nk₀(k₀ = 2π/λ₀는 진공 파수)가 되고 파장은 λ₀/n으로 줄어든다. 따라서 두께 d인 층이 부여하는 위상 지연은

<div class="equation" markdown="1">

$$\Delta\varphi_{\text{slab}} = \frac{2\pi}{\lambda_0}\, n\, d$$

</div>

이고, 같은 거리의 자유 공간에서 누적되는 위상 Δφ₀ = 2πd/λ₀에 대한 상대적 지연은 다음과 같다.

<div class="equation" markdown="1">

$$\Delta\varphi_{\text{slab}} - \Delta\varphi_0 = \frac{2\pi}{\lambda_0}\,(n-1)\, d$$

</div>

식 (3)의 상대적 지연이 이후 두 경로를 비교할 때 중요한 양이다. 그림 1의 애니메이션에서 위상이 일정한 점은 자유 공간에서 c, 슬랩 내부에서 c/n의 속도로 이동하고, 고정된 관측점은 슬랩 앞, 내부, 뒤에서 국소 장이 같은 진동수로 진동함을 보여 준다.

<details class="worked-example">
<summary><span class="we-tag">예제</span> 두께 1 µm 유리층의 위상 지연</summary>
<div class="we-body">
<p class="we-given"><strong>주어진 값:</strong> <span class=math-inline>n = 1.5</span>, <span class=math-inline>d = 1 µm</span>, <span class=math-inline>λ₀ = 530 nm</span>.</p>
<ol class="we-steps">
<li><strong>광경로차.</strong> <span class=step-eq><span class=math-inline>(n − 1)d</span> = <span class=math-inline>0.5 × 1 µm</span> = <span class=math-inline>0.5 µm</span></span></li>
<li><strong>진공 파장 단위로 표현.</strong> <span class=step-eq><span class=math-inline>0.5 µm / 0.530 µm</span> = <span class=math-inline>0.943</span></span></li>
<li><strong>식 (3)으로 위상 변환.</strong> <span class=step-eq><span class=math-inline>Δφ<sub>slab</sub> − Δφ₀</span> = <span class=math-inline>2π × 0.943</span> ≈ <span class=math-inline>1.89π</span> ≈ <span class=math-inline>5.93 rad</span></span></li>
<li><strong>2π를 법으로 정리.</strong> <span class=step-eq><span class=math-inline>1.89π − 2π</span> = <span class=math-inline>−0.11π</span> ≈ <span class=math-inline>−0.36 rad</span> (약 −20°)</span></li>
</ol>
<p class="we-result"><strong>결과:</strong> 두께가 1 µm에 불과한 층도 장을 거의 한 주기만큼 지연시킨다. 단색광에서는 간섭 측정으로 이 지연을 0.36 rad의 위상 앞섬과 구별할 수 없다. 정확히 π의 지연을 얻으려면 <span class=math-inline>d = λ₀ / [2(n − 1)] = 530 nm</span>이어야 한다.</p>
</div>
</details>

<figure class="blog-figure">
<iframe class="blog-sim" src="{{ '/blog/sims/light-as-a-wave-slab.html' | relative_url }}?lang=ko" title="유전체 슬랩에서의 위상 지연" style="width:100%;height:600px;border:0" loading="lazy"></iframe>
<figcaption>유전체 슬랩에서의 위상 지연 (n 조절 가능, d = 3λ₀). 위상이 일정한 점은 자유 공간에서 c, 슬랩 내부에서 c/n으로 이동하며, 고정된 관측점의 장은 어디서나 같은 진동수로 진동한다.<span class="explore"><strong>해 보기:</strong> n을 1에서 2로 높이며 슬랩 내부의 파장은 짧아지지만 관측점의 진동수는 그대로임을 확인하라.</span></figcaption>
</figure>

{% include alert.html type="info" content="**경계면에서 진동수는 변하지 않는다.** 장의 접선 성분은 매 순간 연속이어야 하므로 경계면 양쪽에서 장은 광원의 진동수 ν로 진동하며, 매질에 따라 달라지는 것은 파장(λ₀/n)과 위상 속도(c/n)뿐이다. 물속의 물체를 보아도 색이 바뀌지 않는 이유가 여기에 있다. 지각되는 색은 광수용체가 흡수하는 광자 에너지 E = hν에 의해 정해지며, 빛이 망막에 도달할 때는 이전에 어떤 매질을 지났든 유리체(n ≈ 1.34) 안을 진행하고 있다. 따라서 스펙트럼의 색은 진동수의 성질이며, 이를 진공 파장 λ₀로 표기하는 것은 관례일 뿐이다." %}

굴절 렌즈는 개구에 걸쳐 d를 변화시켜 이 메커니즘으로 공간적으로 변하는 위상 지연을 부여한다. 유전체 메타표면은 이와 관련된 메커니즘을 이용한다. 단면이 서로 다른 서브파장 기둥은 유효 굴절률이 달라 서로 다른 국소 위상 지연을 부여한다.

### 페이저 표기법

시간 조화 장의 중첩은 복소 지수 함수로 다루는 것이 가장 효율적이다. 오일러 공식 <span class=math-inline>e<sup>iθ</sup></span> = cos θ + i sin θ를 이용하면 실수 장을 복소 장의 실수부로 쓸 수 있다.

<div class="equation" markdown="1">

$$\begin{gathered} E(z,t) = \mathrm{Re}\left[\,\tilde{U}(z)\,e^{-i\omega t}\right] \\ \tilde{U}(z) = A\,e^{i(kz+\varphi_0)} \end{gathered}$$

</div>

복소 진폭 Ũ, 즉 **페이저**(phasor)는 진폭을 절댓값으로, 위상을 편각으로 담는다. 진동수 ω인 모든 장은 <span class=math-inline>e<sup>−iωt</sup></span> 인자를 공유하므로 이를 생략하고 복소 진폭만으로 해석할 수 있다.

그러면 중첩은 복소평면에서의 벡터 합이 되며, 삼각함수 항등식 대신 선형대수로 계산할 수 있다. 회절 적분, 전달 행렬법, 메타표면 설계는 모두 이 표현에 기반한다.

{% include alert.html type="warning" content="**부호 관례.** 일부 교재와 전자기 해석 프로그램은 <span class=math-inline>e<sup>−iωt</sup></span> 대신 <span class=math-inline>e<sup>+iωt</sup></span>(또는 <span class=math-inline>e<sup>+jωt</sup></span>)를 쓴다. 두 관례는 물리적으로 동등하지만 모든 위상의 부호가 반대가 되므로, 논문이나 해석 프로그램의 결과를 비교하기 전에 어느 관례를 쓰는지 반드시 확인해야 한다." %}

### 검출기가 측정하는 양: 세기

광학 진동수(λ = 530 nm에서 약 5.7 × 10¹⁴ Hz)에서는 어떤 검출기도 장의 진동을 분해하지 못한다. 포토다이오드, 이미지 센서, 망막은 시간 평균된 **세기**(intensity)에 반응한다.

<div class="equation" markdown="1">

$$I \propto \langle E^2 \rangle_t = \tfrac{1}{2}A^2 \propto |\tilde{U}|^2$$

</div>

복사조도로 환산하는 계수 nε₀c/2는 생략하였다.

{% include alert.html type="info" content="**세기 측정은 절대 위상을 구별하지 못한다.** 임의의 θ에 대해 <span class=math-inline>|Ũe<sup>iθ</sup>|²</span> = <span class=math-inline>|Ũ|²</span>이므로, 한 번의 세기 측정은 전역 위상(global phase)과 무관하다. 위상은 간섭을 통해서만, 즉 여러 장의 중첩의 세기를 측정함으로써만 알 수 있다. 간섭계, 홀로그래피, 위상 복원 기법이 모두 이 원리에 기대고 있다." %}

### 두 빔 간섭

진동수와 편광이 같고 세기가 각각 I₁, I₂, 위상차가 Δφ인 두 장에 대해 페이저 합의 절댓값 제곱을 구하면 다음을 얻는다.

<div class="equation" markdown="1">

$$I = I_1 + I_2 + 2\sqrt{I_1 I_2}\,\cos\Delta\varphi$$

</div>

앞의 두 항은 비결맞음 합이다. 교차항인 **간섭**(interference) 항은 Δφ에 따라 ±2√(I₁I₂) 사이에서 변한다.

- Δφ = 2πm: 보강 간섭. I₁ = I₂이면 I = 4I₁.
- Δφ = (2m + 1)π: 상쇄 간섭. I₁ = I₂이면 I = 0.
- 그 사이의 Δφ는 중간 세기를 준다.

최댓값과 최솟값의 대비는 세기의 비 I₁/I₂에만 의존하고, 최댓값과 최솟값의 위치는 Δφ에만 의존한다. 에너지는 보존된다. 간섭무늬 한 주기에 대해 평균하면 간섭 항은 0이 되므로, 간섭은 전력을 생성하거나 소멸시키지 않고 공간적으로 재분배한다.

교차항은 Δφ가 검출기의 적분 시간 동안 안정적일 때만 시간 평균 후에도 남는다. 서로 비결맞음인 광원에서는 Δφ가 무작위로 요동하여 ⟨cos Δφ⟩ = 0이 되고 I = I₁ + I₂가 된다. 결맞음(coherence)은 이후 글에서 따로 다룬다.

### 위상 분포로서의 광학 소자

이 결과들은 하나의 원리로 정리된다. 검출기는 세기를 측정하고, 중첩의 세기 분포는 각 성분의 상대 위상으로 결정된다. 따라서 파면의 공간적 위상 분포를 제어하면 빛의 진행 방향과 집속 위치를 제어할 수 있다. 이는 모든 수동 광학 소자를 이해하는 유용한 관점이다.

- **굴절 렌즈:** 두께 변화를 통해 지름 방향으로 변하는 위상 지연을 부여하여, 초점으로 향하는 모든 경로가 같은 위상으로 도달하게 한다. 필요한 위상 분포는 렌즈를 다루는 이후 글에서 유도한다.
- **회절격자:** 주기적 위상 변조에 의해 투과된 장은 이산적인 각도로만 진행한다. 다음 글의 주제이다.
- **메타표면:** 서브파장 나노구조 배열이 위치마다 선택된 위상 지연을 부여한다. 위상은 2π를 법으로 정의되므로 분포를 [0, 2π) 범위로 접을 수 있고, 이로써 소자 두께를 파장 정도로 줄일 수 있다. [Yu 등(Science, 2011)](https://doi.org/10.1126/science.1210713)은 계면을 따라 놓인 위상 기울기가 반사와 굴절의 법칙을 변형함을 보이고, 이를 일반화된 스넬의 법칙으로 정식화하였다.

{% include alert.html type="info" content="**메타표면 설계는 역문제이다.** 표면의 각 지점에서 목표 위상을 정하고, 그 위상을 물리적으로 구현하는 나노구조를 선택한다." %}

### 직접 해 보기

그림 2의 시뮬레이션은 브라우저에서 실행된다. A₁, A₂, Δφ를 설정하면 두 장, 페이저 합, 그리고 결과 세기를 보여 준다. Δφ를 0에서 2π까지 변화시키면 간섭 항의 cos Δφ 의존성을 확인할 수 있고, 두 진폭을 다르게 하면 극값의 위치는 그대로인 채 최댓값과 최솟값의 대비만 줄어든다.

<figure class="blog-figure">
<iframe class="blog-sim" src="{{ '/blog/sims/light-as-a-wave.html' | relative_url }}?lang=ko" title="두 빔 간섭" style="width:100%;height:900px;border:0" loading="lazy"></iframe>
<figcaption>두 빔 간섭. 진폭 A₁, A₂와 위상차 Δφ를 설정하면 두 장, 페이저 합, 세기 I(Δφ)를 보여 준다.<span class="explore"><strong>해 보기:</strong> A₁ = A₂로 두고 Δφ를 0, π/2, π로 바꿔 보라.</span></figcaption>
</figure>

{% include alert.html type="help" content="**문제 1.** 그림 2에서 <span class=math-inline>A₁ = 1</span>, <span class=math-inline>A₂ = 0.5</span>로 두고 Δφ를 변화시켜 보라. <span class=math-inline>I<sub>max</sub></span>와 <span class=math-inline>I<sub>min</sub></span>은 얼마이며, 세기가 0이나 4에 도달하지 못하는 이유는 무엇인가?

<details><summary>풀이</summary><ol class=answer-steps>
<li><strong>합성 페이저의 범위.</strong> 삼각 부등식에 의해 <span class=math-inline>|A₁ − A₂|</span> ≤ <span class=math-inline>|Ũ₁ + Ũ₂|</span> ≤ <span class=math-inline>A₁ + A₂</span>이다.</li>
<li><strong>Δφ = 0에서 최대.</strong> <span class=step-eq><span class=math-inline>I<sub>max</sub></span> = <span class=math-inline>(A₁ + A₂)²</span> = <span class=math-inline>1.5²</span> = <span class=math-inline>2.25</span></span></li>
<li><strong>Δφ = π에서 최소.</strong> <span class=step-eq><span class=math-inline>I<sub>min</sub></span> = <span class=math-inline>(A₁ − A₂)²</span> = <span class=math-inline>0.5²</span> = <span class=math-inline>0.25</span></span></li>
<li><strong>0이나 4가 되지 않는 이유.</strong> 완전한 상쇄는 길이가 같고 방향이 반대인 두 페이저에서만 일어나므로 I = 0은 A₁ = A₂일 때만, I = 4는 A₁ = A₂ = 1일 때만 가능하다.</li>
</ol></details>" %}

{% include alert.html type="help" content="**문제 2.** 그림 1 (<span class=math-inline>d = 3λ₀</span>)에서 <span class=math-inline>n = 1.5</span>와 <span class=math-inline>n = 2.0</span>을 차례로 설정하라. 어느 슬랩을 통과한 장이 자유 공간 기준과 같은 위상이고, 어느 쪽이 반대 위상인가?

<details><summary>풀이</summary><ol class=answer-steps>
<li><strong>d = 3λ₀에서 식 (3) 적용.</strong> <span class=step-eq><span class=math-inline>Δφ<sub>slab</sub> − Δφ₀</span> = <span class=math-inline>2π(n − 1) × 3</span> = <span class=math-inline>6π(n − 1)</span></span></li>
<li><strong>n = 1.5.</strong> 지연은 3π이며 2π를 법으로 π이므로 반대 위상이다. 슬랩 안에는 3개 대신 4.5개의 파장이 들어간다.</li>
<li><strong>n = 2.0.</strong> 지연은 6π이며 2π를 법으로 0이므로 같은 위상이다. 슬랩 안에는 정확히 3개의 파장이 더 들어간다.</li>
<li><strong>결론.</strong> 간섭은 2π를 법으로 한 지연에만 의존하므로, 굴절률이 더 크다고 해서 관측되는 위상 변화가 반드시 더 큰 것은 아니다. 메타표면은 바로 이 성질을 이용해 위상 분포를 [0, 2π)로 접는다.</li>
</ol></details>" %}

### 핵심 정리

- **관측 가능한 것은 상대 위상뿐이다.** 전역 위상은 <span class=math-inline>|Ũ|²</span>에서 상쇄되며 원점을 바꾸면 없앨 수 있다.
- **간섭은 전력을 재분배한다.** 한 위치의 최솟값은 다른 위치의 최댓값과 균형을 이루며, 간섭무늬 전체에 대해 적분한 전력은 비결맞음 합과 같다.
- **결맞는 중첩과 비결맞는 중첩은 다르다.** 서로 비결맞음인 두 빔은 세기로 더해져 I = I₁ + I₂가 되고, 세기가 같은 두 결맞는 빔의 국소 세기는 Δφ에 따라 0에서 4I₁ 사이의 값을 갖는다.
- **메타표면은 기존 광학과 같은 물리를 따른다.** 공간적 위상 분포를 부여한다는 지배 원리는 같다. 다른 것은 메커니즘(서브파장 구조의 전파 위상, 공명 위상, 기하 위상)과 그에 따른 두께 및 설계 자유도이다.

<script>
  /* size each simulation frame to its content */
  window.addEventListener("message", function (e) {
    if (!e.data || typeof e.data.simHeight !== "number") return;
    document.querySelectorAll("iframe.blog-sim").forEach(function (f) {
      if (f.contentWindow === e.source) f.style.height = Math.ceil(e.data.simHeight) + 8 + "px";
    });
  });
</script>
