# Premium 3D Sites — Resources and Technique

Use when a user wants the "3D animated premium website" look (Webflow-tier
agency site, scroll-driven 3D hero, shader background).

## Resource libraries (source, not inspiration)

- **horizonx.so** — free tier. Sections: website templates, UI components, 3D
  elements, shaders, textures, plus a "Tools" section of configurable
  components that export as complete HTML files. Paid tiers add full source
  downloads. Useful when the ask is "a site that looks like an agency built it"
  in hours: take a template, then edit the exported component instead of
  starting from a blank page.
- Counterparts worth checking: Framer Gallery and Awwwards collections for
  reference stills, Spline for browser-native 3D scenes, three.js examples for
  shader sources.

## What actually makes it look premium (not the library)

1. **One 3D element per viewport, never two.** A single rotating object over a
   dark gradient + noise grain beats five floating shapes.
2. **Scarcity of color:** near-black ground, one emissive accent (the 3D
   material's own light), type in white/silver.
3. **Scroll is the timeline, not clicks.** Map scrollY to 0-1 and drive one
   property (rotation, camera dolly, opacity). Never animate two unrelated
   things at once.
4. **Depth cues:** vignette + subtle grain overlay + a background gradient that
   shifts temperature as you scroll. These three sell "3D" more than geometry
   does.
5. **Type over 3D needs a scrim** (same rule as the slide skill): the headline
   sits where the render is at least 60% dark.
6. **Performance is part of the look:** cap DPR at 2, lazy-init the scene,
   preload the model, and give a static image fallback under 768 px.
7. **Do not use a full-screen WebGL background behind text that must be read.**
   Constrain the canvas to the hero, rest of the page is flat color + type.

## Build path in this workspace

- Prototype as a single self-contained HTML file (`claude-design` skill owns the
  artifact conventions), then extract to React if the user needs a repo.
- three.js via CDN for prototypes; `npm i three` only when there is a build
  step. GSAP ScrollTrigger or plain `scroll` events are enough for one-property
  scroll animation.
- Export source from a template library, then rewrite the copy, swap the accent
  and delete half the sections. Templates ship too much; premium is subtraction.
