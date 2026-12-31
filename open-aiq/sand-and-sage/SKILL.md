---
name: sand-and-sage
description: Open AIQ's visual style (palette, surfaces, illustration, connections, motion, theming). Use when designing or changing UI, cards, diagrams or illustrations in docs, frontend or app.
---

# Visual style: Sand & Sage

Our visual counterpart to the writing voice. It's warm minimalism with soft,
flat illustration: cute but composed, like a well-made field instrument with
a friendly face. Reference implementations are the docs site's
`RoadmapProgress.astro`, `RoadmapPersona.astro`, and `ArchitectureDiagram.astro`.

- **Palette.** Warm camel and sand with sage, from `docs/src/styles/custom.css`:
  accent `#8a5d3b` (dark `#d6b88f`), sage `#6f7f5c` (dark `#a3b18a`). Illustrations
  use ink `#3b2716`, sand `#f1e6d6`, wood `#c9a77c`, and one warm highlight,
  `#f2c46d`, for lights and sparks. In dark mode, swap them to the dark values
  instead of inverting.
- **Surfaces.** Raised cards: a hairline border, a large radius (`1.5rem`),
  and a soft, warm-tinted resting shadow that lifts gently on hover. At most two
  faint radial glows in the corners, one camel and one sage. No hard gradients,
  glass, or neon.
- **Illustration.** Flat, rounded shapes with a sand fill and a wood outline
  (`2–2.5px`, round joins), sage screens, and a soft tinted ground ellipse
  instead of a drop shadow. Friendly details are welcome, such as the monitor's
  smiling face, but keep it to one per scene.
- **Connections.** Dotted trails (`stroke-dasharray: 1 8`, round caps) in a muted
  gray, with an occasional accent dot drifting along. No arrowheads or hard
  lines.
- **Motion.** Slow and gentle: floats of about 4px over around 7s, glows that
  fade between 35% and 100%. Nothing spins or bounces. Everything stops under
  `prefers-reduced-motion`.
- **Text in illustrations.** Diagrams should explain themselves through shape.
  Put words in the surrounding prose, and give every illustration an
  `aria-label` (or `aria-hidden` if it's decorative).
- **Theming.** Colors come from CSS custom properties with light and dark
  values, never hard-coded per element, so a scene follows the site's theme.

Design tokens and the visual playground rules stay in the workspace
`AGENTS.md`, because they apply to every change.
