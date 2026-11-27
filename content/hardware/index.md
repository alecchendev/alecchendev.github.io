---
title: Hardware projects
date: 2026-11-26 00:00:00-06:00
unlisted: true
show_date: false
---

<div class="hardware-portfolio" markdown="1">

## Featured projects

### Prometheus

I helped build a 50-foot bronze statue of Prometheus with Atelier Missor.

<div class="hardware-grid prometheus-photos">
  <figure>
    <a href="prometheus-team.webp">
      <img src="prometheus-team.webp" alt="The Atelier Missor team at the feet of the completed Prometheus statue" width="1200" height="1600" decoding="async">
    </a>
    <figcaption>Prometheus with the team</figcaption>
  </figure>
  <figure>
    <a href="prometheus-hand-polishing.webp">
      <img src="prometheus-hand-polishing.webp" alt="A worker leaning over the fingers of the statue’s bronze hand" width="900" height="1200" loading="lazy" decoding="async">
    </a>
    <figcaption>Polishing the bronze hand</figcaption>
  </figure>
</div>
<div class="hardware-grid prometheus-photos">
  <figure>
    <a href="prometheus-assembly.webp">
      <img src="prometheus-assembly.webp" alt="The statue’s upright legs beside lift equipment before the upper body was attached" width="900" height="1200" loading="lazy" decoding="async">
    </a>
    <figcaption>Leg assembly</figcaption>
  </figure>
  <figure>
    <a href="prometheus-bronze-sections.webp">
      <img src="prometheus-bronze-sections.webp" alt="The bronze arm holding the torch lying on the ground alongside other statue sections" width="1200" height="900" loading="lazy" decoding="async">
    </a>
    <figcaption>Bronze sections early on</figcaption>
  </figure>
</div>

### Powered aircraft and launcher

I built and flight-tested foam aircrafts, from simple gliders to an electric-powered prototype. I made a spring-powered launcher with 3D-printed parts so I could test changes to the airframes with more consistent launches.

See my notes in my dev logs. Examples: [June](/dev-log/2026-06/), [July](/dev-log/2026-07/)

<div class="aircraft-video-gallery" role="group" aria-label="Aircraft test videos">
  <div id="aircraft-video-slides" class="hardware-grid aircraft-video-slides">
    <figure>
      <video controls playsinline preload="none" poster="outdoor-flight-test.jpg" aria-label="Outdoor test of the simplified airframe">
        <source src="/dev-log/2026-07/post_plateau_pitch_up.mp4" type="video/mp4">
      </video>
      <figcaption>Outdoor test of the simplified airframe</figcaption>
    </figure>
    <figure>
      <video controls playsinline preload="none" poster="indoor-flight-test.jpg" aria-label="Indoor flight test at 75% throttle">
        <source src="/dev-log/2026-06/three_fourths_throttle.mp4" type="video/mp4">
      </video>
      <figcaption>Indoor flight test at 75% throttle</figcaption>
    </figure>
    <figure>
      <video controls playsinline preload="none" poster="repeated-launch.jpg" aria-label="Time-lapse of repeated launcher tests">
        <source src="/dev-log/2026-06/timelapse_repeated_launch.mp4" type="video/mp4">
      </video>
      <figcaption>Repeated-launch time-lapse</figcaption>
    </figure>
  </div>
  <div class="aircraft-video-controls" hidden>
    <button type="button" aria-label="Previous aircraft video" aria-controls="aircraft-video-slides">←</button>
    <span role="status"></span>
    <button type="button" aria-label="Next aircraft video" aria-controls="aircraft-video-slides">→</button>
  </div>
</div>
<script type="module" src="aircraft-videos.js"></script>
<script type="module" src="video-playback.js"></script>

<div class="hardware-grid">
  <figure>
    <a href="/dev-log/2026-06/image-2026-06-13-1.png">
      <img src="/dev-log/2026-06/image-2026-06-13-1.png" alt="CAD models of the launcher’s 3D-printed supports, sled, and release parts" width="1616" height="682" loading="lazy" decoding="async">
    </a>
    <figcaption>CAD model of the launcher parts</figcaption>
  </figure>
  <figure>
    <a href="/dev-log/2026-07/propeller_prongs_broke.jpeg">
      <img src="aircraft-flight-electronics.jpg" alt="Close-up of the aircraft’s propeller motor, wiring, and prototype circuit board" width="1440" height="1080" loading="lazy" decoding="async">
    </a>
    <figcaption>Motor, wiring, and flight electronics</figcaption>
  </figure>
</div>

## Side projects {#side-projects}

<div class="hardware-grid hardware-side-projects" markdown="1">

<div markdown="1">

<div class="hardware-grid phone-stand-photos">
  <figure>
    <a href="phone-stand-in-use.jpg">
      <img src="phone-stand-in-use.jpg" alt="A phone upright on the white stand" width="960" height="1280" loading="lazy" decoding="async">
    </a>
  </figure>
  <figure>
    <a href="phone-stand-hinge.jpg">
      <img src="phone-stand-hinge.jpg" alt="Side view showing the pivot between the phone mount and the stand" width="960" height="1280" loading="lazy" decoding="async">
    </a>
  </figure>
</div>

### Magnetic phone stand

A magnetic phone stand I designed with a hinge to adjust the viewing angle.

</div>

<div markdown="1">

[![Tin–bismuth alloy flower](/metal_flower.jpeg){: .side-project-flower loading="lazy" decoding="async" width="4032" height="3024" }](/metal_flower.jpeg)

### Tin–bismuth flower

A tin-bismuth flower I smelted in my apartment.

</div>

<div markdown="1">

<figure class="pid-demo">
  <video controls playsinline preload="none" poster="pid-rotary-dial.jpg" aria-label="PID motor controller rotary-dial demo">
    <source src="pid-rotary-dial.mp4" type="video/mp4">
  </video>
</figure>

### PID motor controller

I soldered a motor driver and used encoder feedback to move a DC motor to set positions.

</div>

<div markdown="1">

<figure>
  <video controls playsinline preload="none" poster="serial-with-shared-clock.jpg" aria-label="Serial transmission test with a shared clock">
    <source src="serial-with-shared-clock.mp4" type="video/mp4">
  </video>
</figure>

### Reliable data transmission

I built a wired link between two computers and added a shared clock signal to keep the receiver in sync as it displayed a message on an LCD.

</div>

<div markdown="1">

<figure>
  <video controls playsinline preload="none" poster="two-string-guitar.jpg" aria-label="Playing the hand-built two-string guitar">
    <source src="two-string-guitar.mp4" type="video/mp4">
  </video>
</figure>

### Two-string guitar

A two-string guitar I built with friends, as the first step toward recreating [animusic](https://www.youtube.com/watch?v=jKnRgsoO2ME) in real life.

</div>

<div markdown="1">

<figure>
  <video controls playsinline preload="none" poster="desalination.jpg" aria-label="Reverse osmosis prototype test">
    <source src="desalination.mp4" type="video/mp4">
  </video>
</figure>

### Desalination

I built a reverse osmosis prototype and tested how much water came out of the filtered and waste outlets.

</div>

<div markdown="1">

[![Weld samples from class](/weld.jpeg){: .side-project-weld loading="lazy" decoding="async" width="5712" height="4284" }](/weld.jpeg)

### Welding practice

Weld samples I made in a welding class.

</div>

</div>

</div>
