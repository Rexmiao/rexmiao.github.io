---
layout: page
title: Little Chinese Adventurers
permalink: /projects/little-chinese-adventurers/
description: A family Mandarin-learning game with short stories, hands-on play, selectable narration, and simple writing practice.
category: AI Education
importance: 1
portfolio: runtian
independent_project: true
status: Browser + Windows
resources:
  - title: Play Online
    kind: demo
    url: https://rexymiao-little-chinese-adventurers.static.hf.space
  - title: Windows Download
    kind: site
    url: https://github.com/Rexmiao/little-chinese-adventurers/releases/latest
  - title: Source Code
    kind: code
    url: https://github.com/Rexmiao/little-chinese-adventurers
  - title: Product Specification
    kind: article
    url: https://github.com/Rexmiao/little-chinese-adventurers/blob/main/SPEC.md
  - title: Build the EXE
    kind: code
    url: https://github.com/Rexmiao/little-chinese-adventurers/blob/main/BUILD.md
---

**Status:** An independent personal project with public source, an online browser game, and a downloadable Windows edition.

<div class="project-launch">
  <a class="project-launch-primary" href="https://rexymiao-little-chinese-adventurers.static.hf.space">Play in Browser</a>
  <div class="project-launch-meta">
    <span class="project-launch-url">github.com/Rexmiao/little-chinese-adventurers</span>
    <span class="project-launch-links">
      <a class="project-launch-secondary" href="https://github.com/Rexmiao/little-chinese-adventurers/releases/latest">Download Windows EXE</a>
      <a class="project-launch-secondary" href="https://github.com/Rexmiao/little-chinese-adventurers">Source code</a>
      <a class="project-launch-secondary" href="https://github.com/Rexmiao/little-chinese-adventurers/blob/main/SPEC.md">Product specification</a>
      <a class="project-launch-secondary" href="https://github.com/Rexmiao/little-chinese-adventurers/blob/main/BUILD.md">Build guide</a>
    </span>
  </div>
</div>

I built Little Chinese Adventurers (小小中文探险家) for children growing up with English who understand some Mandarin but often reply in English. The starting point was family time: hear a short story, help a character, and try a useful Chinese word or sentence together.

The game is designed for short, parent-supported sessions, with early activities suitable for children around four or five. It brings together dinosaurs, a building-block town, farm animals, and a robot's space adventure.

### Play, Listen, and Write

- **Four worlds and 24 missions.** Each mission begins with a short story and an unscored choice before the learning activity.
- **Hands-on play.** Children can feed a dinosaur, move building pieces into place, and assemble a house or rocket. Characters respond with voice and visual feedback.
- **Three complete narration voices.** Xiaoxiao, Xiaoyi, and Yunxi each cover the stories, questions, options, and feedback. Parents can listen to samples, choose a voice, and save it.
- **A simple writing playground.** Children can trace 一、二、三、十、人、大、口, watch stroke-order demonstrations, and draw with a mouse, touchscreen, or pen. Undo, clear, and encouraging completion feedback support practice.
- **Separate child profiles.** Each child's mission progress is stored locally, with parent-controlled backup and import.

<figure>
  <img src="https://raw.githubusercontent.com/Rexmiao/little-chinese-adventurers/main/docs/images/writing-practice.png" alt="The game's Chinese writing playground with a tracing grid, character choices, and encouraging feedback." width="1280" height="900" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Simple tracing practice sits alongside the story-based adventures.</figcaption>
</figure>

### How AI Is Used

I used AI-assisted development to build and refine the game, and neural text-to-speech to generate the Mandarin narration ahead of time. The Windows application plays authored content and bundled audio locally, so children can play offline without model calls or per-play API charges.

Speaking activities are supported by a parent. The writing playground offers tracing and stroke-order examples, with encouragement for trying rather than automated handwriting or pronunciation scores.

### Play Online or Download

[Play the full game in your browser](https://rexymiao-little-chinese-adventurers.static.hf.space), with the same stories, three narration voices, hands-on activities, and handwriting playground. No EXE download or software installation is needed. Keep an internet connection available for loading the game and its voice clips; if narration is blocked by the browser, tap a speaker or “听一听” button.

The browser game is hosted in my public [Hugging Face Space](https://huggingface.co/spaces/Rexymiao/little-chinese-adventurers); the source and Windows releases are on GitHub.

Progress is saved locally in that browser on that device. Each browser and site address has its own record, so browser and desktop progress do not sync automatically. Parents can use the game's JSON export/import to transfer a backup between editions or from the previous trial address.

The Windows x64 release is a single EXE. Double-click it to open the game; the child does not need to install Node.js or open a command window. The source repository includes the product specification, desktop instructions, and steps for generating the EXE with Electron.

Writing practice is available directly from the home screen. Voice selection is in the parent settings. Practice ink is cleared when leaving the writing playground, while the children's adventure progress is retained.

[Play online](https://rexymiao-little-chinese-adventurers.static.hf.space) · [Download the Windows game](https://github.com/Rexmiao/little-chinese-adventurers/releases/latest) · [Read the specification](https://github.com/Rexmiao/little-chinese-adventurers/blob/main/SPEC.md) · [Build the EXE](https://github.com/Rexmiao/little-chinese-adventurers/blob/main/BUILD.md) · [中文使用说明](https://github.com/Rexmiao/little-chinese-adventurers/blob/main/DESKTOP.md)

[All projects]({{ '/projects/' | relative_url }}) · [AI Education projects]({{ '/projects/' | relative_url }}#ai-education)
