# Source Clips (G:\learn this)

Provenance for this skill. Each entry: file, duration, what was actually on
screen (from extracted frames), and the verbatim narration where there was
any. Transcripts were produced locally with faster-whisper (`medium`, CPU
int8) on a 16 kHz mono WAV decoded by ffmpeg.

## VID_20261211_144136_493.mp4 — 64 s — THE tutorial (only narrated clip)

Screen: PowerPoint on an iMac, recorded, with the overlay "Here's an Easy
PowerPoint Tutorial". Build: gradient-masked rectangle over a historical
painting, circle node dots on a curved arc, active year enlarged with a white
halo, then per-year duplicate slides + Morph.

Verbatim:

> Here's an easy PowerPoint tutorial. Open PowerPoint. Insert a background
> image. Add a rectangle shape. Right-click and format the shape. Set the fill
> to a black gradient. Remove the outline. Add a circle shape. Set no fill.
> White outline, two point width. Add another circle. Set the fill to white.
> Remove the outline. Hold Control and drag to duplicate. Add your content.
> Duplicate the slide. Change the background image. Update the years in the
> timeline. Change the content. Duplicate and repeat for each stage. Select all
> slides and apply morph transition. Save this for future reference and follow
> for more PowerPoint tips.

Frames confirmed: Format Shape pane with Gradient fill / Linear / 90 degrees /
stops black at 0% and transparent at 100% (frame 8); finished slide with the
arc, years 1772-1778 and 1776 enlarged in a glow (frame 24).
-> Produced **R1** and **R2**.

## VID_20261211_144131_914.mp4 — 15 s — pitch-deck showcase (music only)

Screen: warm-lit room, laptop with an off-white deck: "Any Questions?" closing
slide, a section slide with a giant light "01"/"02" numeral beside a 2x2 grid
of rounded cards, then a cover reading "Modern Pitch Deck / Pro Presentation /
Name Company". Overlay: "You need better PowerPoint."
-> Produced **R3**.

## VID_20261211_144139_812.mp4 — 15 s — academic showcase (music only)

Screen: two shots — a big auditorium screen showing a title slide (University
of Toronto crest, deep navy ground, lighter-blue curved accent, thin rounded
frame on the right, 3-line thin caps title), and a desk shot of a "PROBLEM"
slide with 01/02/03 blocks, a right sidebar agenda with the active tab
highlighted in amber, and a presenter strip bottom-right. Overlay: "Built
Different. Presented Different."
-> Produced **R4**.

## VID_20261211_151548_008.mp4 — 26 s — "PowerPoint 2027" cinematic deck

No speech (music only). Screen: PowerPoint editing view, then slideshow of an
18-slide dark deck titled "Stone, Storm and Story" about castles:
1/18 title over a castle silhouette, 2/18 "Why castles grew here" text-left /
landscape-right, 3/18 "Nine centuries in one arc" (curved timeline), 4/18
"Timber, earth and blood" (line graph, castle icon at the peak), 5/18 "The rock
that would not fall" (three hero stats: 26 / 1214 / 857), 6-7/18 full-bleed
panoramas. Overlay: "All of this was made by AI".
-> Produced **R5** (the narrative skeleton) and rule 10 (numbering n/N).

## VID_20261211_144502_220.mp4 — 35 s — horizonx.so ad (not slide design)

Verbatim: "How to create 3D animated premium websites in minutes. Head over to
HorizonX, a creative library packed with tons of resources, from website
templates and UI components to 3D elements, shaders, textures, and much more.
You can pick any website design you like, explore its preview, and even
download the complete source code to use in your own projects. But here's where
it gets interesting. The Tools section offers tons of customizable components
that you can edit according to your needs and download as complete HTML files.
So if you want to build better looking websites without starting from scratch,
start using HorizonX for free at horizonx.so."
-> Not a slide technique; the reusable lesson (templates + downloadable source,
not from-scratch) is filed in `popular-web-designs`.

## IMG_20261211_15160{8,10,12,14,16}.jpg — CodeHype.ai carousel: "AI skills"

Five white slides, orange accent, 2x4 grid of rounded cards with folder icons,
each a Claude Code / agent "skill":

- **Vibe Coding:** Superpowers.skill (plans, tests, debugs like a senior dev),
  WebappTesting (Playwright UI tests), MCPbuilder.skill (connects Claude to any
  API/tool), SkillCreator.skill (builds custom skills), GetShitDone.skill
  (spec-driven coding), Playwright.skill, ExpoSkills.skill (React Native),
  iOSimulator.skill (build + test iOS apps).
- **Security:** StaticAnalysis.skill (CodeQL + Semgrep), DifferentialReview,
  VariantAnalysis, SupplyChainRiskAuditor.skill (risky npm/PyPI),
  SharpEdges.skill (dangerous APIs/configs), ffufWebFuzzing (hidden
  endpoints), FPCheck.skill (is the bug real), InsecureDefaults.
- **UI Design:** FrontendDesign, CanvasDesign.skill (posters as PNG/PDF),
  UI/UXProMax.skill (styles/palettes/fonts), WebAssetGenerator (favicons, OG
  images), shadcn/ui.skill, UIAnimation.skill, WebArtifactBuilder (React +
  Tailwind mini apps), FrontendSlides.skill (animated HTML decks).
- **Marketing:** Copywriting.skill, ContentStrategy, SEOAudit.skill,
  MarketingPsychology, AISEO.skill (get cited by ChatGPT), PricingStrategy,
  ProgrammaticSEO, A/BTesting.skill.
- **Video Editing:** Remotion.skill (video as React code), FFmpeg.skill
  (trim/cut/export for Reels), RemotionCaptions, SlackGIFCreator,
  HyperFrames.skill (motion graphics), RemotionMaps.skill (animated routes),
  video-use.skill (edit by editing the transcript), VideoEdit.skill.

Not slide design either: this is a catalog of what an agent-skill library looks
like. The transferable knowledge is the *card grid* layout (title in accent,
2x4 rounded cards, one repeated icon, footer logo + "Swipe ->") and the fact
that these capabilities are file-based skills - see `claude-code` for the
mapping of these names to what to actually do.

---

## Conventions extracted across clips

- Overlay hook at the top, 2 lines, white pill with black text (reels only).
- Slide numbers always "n/N" bottom-left, 10 pt, 60% white.
- Every showcase deck: 6-8 distinct layouts, then a polite closing slide.
- Photography is always one subject family, never stock-photo salad.
