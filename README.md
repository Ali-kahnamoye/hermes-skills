# Hermes Skills

**198 skills · 19 categories · 5,313 files · 85.6 MB** — a complete snapshot of a Hermes Agent profile's `skills/` directory, published as Markdown with every skill's references, scripts, templates and assets. This is what the agent loads at runtime, not a summary of it.

## Categories

Each category is also published as its own repository, so you can clone or install just the slice
you need:

| Category | Repository | Skills | Size |
|---|---|---:|---:|
| creative | [hermes-skills-creative](https://github.com/Ali-kahnamoye/hermes-skills-creative) | 47 | 55.3 MB |
| software-development | [hermes-skills-software-development](https://github.com/Ali-kahnamoye/hermes-skills-software-development) | 39 | 7.7 MB |
| productivity | [hermes-skills-productivity](https://github.com/Ali-kahnamoye/hermes-skills-productivity) | 26 | 11.5 MB |
| research | [hermes-skills-research](https://github.com/Ali-kahnamoye/hermes-skills-research) | 20 | 3.7 MB |
| mlops | [hermes-skills-mlops](https://github.com/Ali-kahnamoye/hermes-skills-mlops) | 12 | 1.1 MB |
| autonomous-ai-agents | [hermes-skills-autonomous-ai-agents](https://github.com/Ali-kahnamoye/hermes-skills-autonomous-ai-agents) | 11 | 2.3 MB |
| data-science | [hermes-skills-data-science](https://github.com/Ali-kahnamoye/hermes-skills-data-science) | 10 | 1.0 MB |
| security | [hermes-skills-security](https://github.com/Ali-kahnamoye/hermes-skills-security) | 10 | 271 KB |
| media | [hermes-skills-media](https://github.com/Ali-kahnamoye/hermes-skills-media) | 5 | 75 KB |
| apple | [hermes-skills-apple](https://github.com/Ali-kahnamoye/hermes-skills-apple) | 4 | 12 KB |
| cad | [hermes-skills-cad](https://github.com/Ali-kahnamoye/hermes-skills-cad) | 3 | 1.4 MB |
| devops | [hermes-skills-devops](https://github.com/Ali-kahnamoye/hermes-skills-devops) | 2 | 19 KB |
| email | [hermes-skills-email](https://github.com/Ali-kahnamoye/hermes-skills-email) | 2 | 22 KB |
| gaming | [hermes-skills-gaming](https://github.com/Ali-kahnamoye/hermes-skills-gaming) | 2 | 159 KB |
| docx | [hermes-skills-docx](https://github.com/Ali-kahnamoye/hermes-skills-docx) | 1 | 1.1 MB |
| finance | [hermes-skills-finance](https://github.com/Ali-kahnamoye/hermes-skills-finance) | 1 | 8 KB |
| note-taking | [hermes-skills-note-taking](https://github.com/Ali-kahnamoye/hermes-skills-note-taking) | 1 | 3 KB |
| social-media | [hermes-skills-social-media](https://github.com/Ali-kahnamoye/hermes-skills-social-media) | 1 | 16 KB |
| web | [hermes-skills-web](https://github.com/Ali-kahnamoye/hermes-skills-web) | 1 | 23 KB |

## Install

```bash
# Linux / macOS / Git Bash
./install.sh                       # all 180 skills
./install.sh github caveman        # a few, by name
```

```powershell
# Windows / PowerShell
pwsh -File ./install.ps1
pwsh -File ./install.ps1 -Name github,caveman
```

Skills are copied to the Hermes skills directory — `%LOCALAPPDATA%\hermes\skills` on Windows,
`~/.hermes/skills` elsewhere. Set `HERMES_SKILLS` to point at a different directory. A folder name
is the skill name and `SKILL.md` sits at its root, which is all Hermes needs to pick it up.

## Layout

```
skills/<category>/<skill-name>/
├── SKILL.md        # frontmatter (name / description / tags) + the instructions
├── references/     # long-form references the SKILL.md points to
├── scripts/        # executables the skill runs
├── templates/      # ready-made templates
└── assets/         # images, fonts, sample data
```

`index.json` is the machine-readable index: name, description, category, path, version, author,
licence, tags, file count and size for every skill. This README is generated from the same data:

```bash
./tools/sync.sh        # re-copy the live profile's skills, rebuild README + index.json
pwsh -File ./tools/sync.ps1
```

## All skills

### apple — 4 skills

_Apple / macOS skills — tools that interact with the Mac desktop (Finder, native apps) or system features (accessibility, screenshots)._

| Skill | What it covers | Size |
|---|---|---:|
| [`apple-notes`](skills/apple/apple-notes/) | Manage Apple Notes via memo CLI: create, search, edit. | 2 KB |
| [`apple-reminders`](skills/apple/apple-reminders/) | Apple Reminders via remindctl: add, list, complete. | 4 KB |
| [`findmy`](skills/apple/findmy/) | Track Apple devices/AirTags via FindMy.app on macOS. | 4 KB |
| [`imessage`](skills/apple/imessage/) | Send and receive iMessages/SMS via the imsg CLI on macOS. | 2 KB |

### autonomous-ai-agents — 11 skills

_Skills for spawning and orchestrating autonomous AI coding agents and multi-agent workflows — running independent agent processes, delegating tasks, and coordinating parallel workstreams._

| Skill | What it covers | Size |
|---|---|---:|
| [`antigravity`](skills/autonomous-ai-agents/antigravity/) | Drive Google Antigravity agents and produce video with it. | 44 KB |
| [`best-self-agent-clone`](skills/autonomous-ai-agents/best-self-agent-clone/) | Use only when user names it. Builds best-self agent team. | 11 KB |
| [`claude-code`](skills/autonomous-ai-agents/claude-code/) | Delegate coding to Claude Code CLI (features, PRs). | 40 KB |
| [`codex`](skills/autonomous-ai-agents/codex/) | Delegate coding to OpenAI Codex CLI (features, PRs). | 6 KB |
| [`computer-use`](skills/autonomous-ai-agents/computer-use/) | Drive the desktop background-first; escalate on signal. | 35 KB |
| [`hermes-agent`](skills/autonomous-ai-agents/hermes-agent/) | Use, configure, theme, extend, and orchestrate Hermes Agent. | 165 KB |
| [`opencode`](skills/autonomous-ai-agents/opencode/) | Delegate coding to OpenCode CLI (features, PR review). | 7 KB |
| [`openhands`](skills/autonomous-ai-agents/openhands/) | Delegate coding to OpenHands CLI (model-agnostic, LiteLLM). | 8 KB |
| [`openjarvis-stack`](skills/autonomous-ai-agents/openjarvis-stack/) | Use when installing, running, or fixing OpenJarvis locally. | 16 KB |
| [`ruflo`](skills/autonomous-ai-agents/ruflo/) | Use when a task needs Ruflo swarm/memory coordination. | 1.9 MB |
| [`skill-federation`](skills/autonomous-ai-agents/skill-federation/) | Use when skills are shared or merged across agents. | 7 KB |

### cad — 3 skills

| Skill | What it covers | Size |
|---|---|---:|
| [`autocad`](skills/cad/autocad/) | Use when working with AutoCAD drawings, DXF, or AutoLISP. | 1.3 MB |
| [`headless-3d-cad-tools`](skills/cad/headless-3d-cad-tools/) | Headless 3D CAD: FreeCAD, CadQuery, OpenSCAD, Blender CLI. | 8 KB |
| [`solidtorial-24-lessons`](skills/cad/solidtorial-24-lessons/) | Drill AutoCAD drafting standards from 24 Solidtorial lessons | 57 KB |

### creative — 47 skills

_Creative content generation — ASCII art, hand-drawn style diagrams, and visual design tools._

| Skill | What it covers | Size |
|---|---|---:|
| [`adobe-suite-automation`](skills/creative/adobe-suite-automation/) | Drive Photoshop/After Effects/Premiere via ExtendScript or MCP. | 16 KB |
| [`ai-presenter-video`](skills/creative/ai-presenter-video/) | Make a verified AI presenter video from script + image. | 43 KB |
| [`archify`](skills/creative/archify/) | Validated interactive HTML diagrams, upstream-maintained. | 2 KB |
| [`architecture-diagram`](skills/creative/architecture-diagram/) | Dark-themed SVG architecture/cloud/infra diagrams as HTML. | 18 KB |
| [`ascii-video`](skills/creative/ascii-video/) | ASCII video: convert video/audio to colored ASCII MP4/GIF. | 315 KB |
| [`baoyu-infographic`](skills/creative/baoyu-infographic/) | Infographics: 21 layouts x 21 styles (信息图, 可视化). | 70 KB |
| [`bfl-api`](skills/creative/bfl-api/) | BFL FLUX API integration guide covering endpoints, async polling patterns, rate limiting, error handling, webhooks, and regional endpoints with… | 80 KB |
| [`blender-video-editing`](skills/creative/blender-video-editing/) | Use when producing or editing video with Blender's VSE. | 47 KB |
| [`canvas-design`](skills/creative/canvas-design/) | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster,… | 5.3 MB |
| [`claude-design`](skills/creative/claude-design/) | Design one-off HTML artifacts (landing, deck, prototype). | 35 KB |
| [`comfyui`](skills/creative/comfyui/) | Generate images, video, and audio via diffusion workflows. | 278 KB |
| [`concept-diagrams`](skills/creative/concept-diagrams/) | Generate flat, minimal educational SVG visuals as HTML. | 173 KB |
| [`creative-director`](skills/creative/creative-director/) | AI creative director with recursive self-assessment: 20+ methodologies (SIT, TRIZ, Bisociation, SCAMPER, Synectics), 3-axis evaluation calibrated… | 3 KB |
| [`design-brief`](skills/creative/design-brief/) | Parse a structured design brief written in I-Lang protocol format into a concrete design spec. Eliminates ambiguity from vague requests like "make it… | 13 KB |
| [`design-taste-frontend`](skills/creative/design-taste-frontend/) | tasteskill 2.5.1, the anti-slop frontend skill. Builds professional company websites at the level of figma.com and x.ai: plain copy in a voice of its… | 35.0 MB |
| [`designing-persian-rtl-web-ui`](skills/creative/designing-persian-rtl-web-ui/) | Use when designing a Persian RTL web interface. | 7 KB |
| [`drawio-skill`](skills/creative/drawio-skill/) | Use when the user wants an editable .drawio diagram. | 1.1 MB |
| [`dream-loop`](skills/creative/dream-loop/) | Build stunning 3D scenes via a concept-art fidelity loop. | 15 KB |
| [`excalidraw`](skills/creative/excalidraw/) | Hand-drawn Excalidraw JSON diagrams (arch, flow, seq). | 29 KB |
| [`flux-image-best-practices`](skills/creative/flux-image-best-practices/) | Comprehensive guide for BFL FLUX image generation models. Covers prompting, T2I, I2I, structured JSON, hex colors, typography, multi-reference… | 123 KB |
| [`flux-image-prompting`](skills/creative/flux-image-prompting/) | FLUX image/video prompting, edits and BFL API jobs. | 304 KB |
| [`frontend-engineering-standards`](skills/creative/frontend-engineering-standards/) | Vercel-grade audit gates for UI code, React perf and deploy. | 1.5 MB |
| [`frontend-slides`](skills/creative/frontend-slides/) | Create stunning, animation-rich HTML presentations from scratch or by converting PowerPoint files. Use when the user wants to build a presentation,… | 1.7 MB |
| [`gaming-video-editing`](skills/creative/gaming-video-editing/) | Use when editing gameplay into YouTube videos or Shorts. | 91 KB |
| [`github-profile-showcase`](skills/creative/github-profile-showcase/) | Use when a GitHub profile or README must look premium. | 6 KB |
| [`heartmula`](skills/creative/heartmula/) | HeartMuLa: Suno-like song generation from lyrics + tags. | 6 KB |
| [`hermes-video-editing`](skills/creative/hermes-video-editing/) | Video/audio toolchain: silence cut, scenes, reframe, captions. | 153 KB |
| [`humanizer`](skills/creative/humanizer/) | Humanize text: strip AI-isms and add real voice. | 35 KB |
| [`hyperframes`](skills/creative/hyperframes/) | Render MP4/WebM videos from HTML compositions. | 68 KB |
| [`impeccable`](skills/creative/impeccable/) | Use when the user wants to design, redesign, shape, critique, audit, polish, simplify, harden, animate, or otherwise improve a frontend interface:… | 2.1 MB |
| [`kanban-video-orchestrator`](skills/creative/kanban-video-orchestrator/) | Plan and run multi-agent video production pipelines. | 108 KB |
| [`lol-clip-montage`](skills/creative/lol-clip-montage/) | Use when editing raw LoL recordings into clips. | 40 KB |
| [`manim-video`](skills/creative/manim-video/) | Manim CE animations: 3Blue1Brown math/algo videos. | 98 KB |
| [`obs-recording-setup`](skills/creative/obs-recording-setup/) | Use when configuring OBS to record games or the screen. | 28 KB |
| [`openmotion`](skills/creative/openmotion/) | Build and remix playable browser games with OpenGame, or create and edit videos with OpenMotion. Connect to the hosted Cloud Streamable HTTP MCP… | 8 KB |
| [`p5js`](skills/creative/p5js/) | p5.js sketches: gen art, shaders, interactive, 3D. | 167 KB |
| [`popular-web-designs`](skills/creative/popular-web-designs/) | 54 real design systems (Stripe, Linear, Vercel) as HTML/CSS. | 858 KB |
| [`premium-slide-design`](skills/creative/premium-slide-design/) | Premium decks: cinematic slides, timelines, morph motion | 362 KB |
| [`pro-video-director`](skills/creative/pro-video-director/) | Use when editing video: formal vs fun mode, then EDL. | 40 KB |
| [`reels-video-editing`](skills/creative/reels-video-editing/) | Use when building Reels/Shorts from stills and clips. | 22 KB |
| [`remotion`](skills/creative/remotion/) | Code-driven video and motion graphics with Remotion (React). | 892 KB |
| [`rtl-design`](skills/creative/rtl-design/) | Use when building or fixing Persian/Arabic RTL interfaces. | 61 KB |
| [`simple-english`](skills/creative/simple-english/) | Rewrite text to ASD-STE100 Simplified Technical English. | 27 KB |
| [`songwriting-and-ai-music`](skills/creative/songwriting-and-ai-music/) | Songwriting craft and Suno AI music prompts. | 11 KB |
| [`theme-factory`](skills/creative/theme-factory/) | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes… | 141 KB |
| [`ui-ux-pro-max`](skills/creative/ui-ux-pro-max/) | UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, or fixing interfaces,… | 3.7 MB |
| [`video-editing`](skills/creative/video-editing/) | Video and audio editing via natural language — cut, caption, silence removal, scene detection, stabilisation, colour grading, background removal,… | 155 KB |

### data-science — 10 skills

| Skill | What it covers | Size |
|---|---|---:|
| [`geopandas`](skills/data-science/geopandas/) | Guidance and local audit tools for Python workflows that directly use GeoPandas GeoSeries, GeoDataFrame, spatial operations, or vector-data I/O. | 148 KB |
| [`get-available-resources`](skills/data-science/get-available-resources/) | Detects host inventory and effective CPU, memory, disk, scheduler, container, and accelerator limits when a user asks for resource-aware planning or… | 141 KB |
| [`jupyter-notebook`](skills/data-science/jupyter-notebook/) | Iterative Python via live Jupyter kernel (hamelnb). | 6 KB |
| [`networkx`](skills/data-science/networkx/) | Creates, analyzes, and visualizes complex networks and graphs in Python with NetworkX. Use when working with network/graph data structures, computing… | 82 KB |
| [`pufferlib`](skills/data-science/pufferlib/) | Version-aware guidance for PufferLib reinforcement-learning environments, vectorization, policies, PuffeRL training, evaluation, and safe checkpoint… | 142 KB |
| [`pymc`](skills/data-science/pymc/) | Builds and checks Bayesian models with PyMC, including hierarchical models, NUTS MCMC, variational inference, mutable-data predictions, posterior… | 83 KB |
| [`scikit-learn`](skills/data-science/scikit-learn/) | Supports machine learning in Python with scikit-learn. Applies when working with supervised learning (classification, regression), unsupervised… | 136 KB |
| [`scvi-tools`](skills/data-science/scvi-tools/) | Fits probabilistic models for single-cell omics, including scVI batch integration, scANVI annotation, totalVI CITE-seq, MultiVI RNA/ATAC integration,… | 68 KB |
| [`timesfm-forecasting`](skills/data-science/timesfm-forecasting/) | Performs zero-shot time-series forecasting with Google's TimesFM, including regular-grid CSV preparation, quantile forecasts, XReg covariates, and… | 140 KB |
| [`torch-geometric`](skills/data-science/torch-geometric/) | Supports PyTorch Geometric (PyG) graph neural networks — node/link/graph classification, message passing (GCN, GAT, GraphSAGE, GIN), heterogeneous… | 84 KB |

### devops — 2 skills

| Skill | What it covers | Size |
|---|---|---:|
| [`docker-management`](skills/devops/docker-management/) | Manage Docker containers, images, volumes, and Compose. | 10 KB |
| [`sdlc-review`](skills/devops/sdlc-review/) | Review Kanban handoffs and route verified outcomes. | 9 KB |

### docx — 1 skill

| Skill | What it covers | Size |
|---|---|---:|
| [`docx`](skills/docx/) | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.dotx files). Triggers… | 1.1 MB |

### email — 2 skills

_Skills for sending, receiving, searching, and managing email from the terminal._

| Skill | What it covers | Size |
|---|---|---:|
| [`email-inbox-triage`](skills/email/email-inbox-triage/) | Triage an inbox: prioritize threads, draft replies safely. | 5 KB |
| [`himalaya`](skills/email/himalaya/) | Himalaya CLI: IMAP/SMTP email from terminal. | 17 KB |

### finance — 1 skill

| Skill | What it covers | Size |
|---|---|---:|
| [`pptx-author`](skills/finance/pptx-author/) | Build PowerPoint decks headless with python-pptx. | 8 KB |

### gaming — 2 skills

| Skill | What it covers | Size |
|---|---|---:|
| [`lol-companion-tools`](skills/gaming/lol-companion-tools/) | Use when building a LoL companion, stat or overlay app. | 15 KB |
| [`lol-knowledge`](skills/gaming/lol-knowledge/) | Use when watching or editing League of Legends footage. | 143 KB |

### media — 5 skills

_Skills for working with media content — YouTube transcripts and summaries._

| Skill | What it covers | Size |
|---|---|---:|
| [`ai-montage-editor`](skills/media/ai-montage-editor/) | Use when a recorded League of Legends stream or VOD must be turned into highlights or a montage: kill/multi-kill detection, streamer reactions,… | 22 KB |
| [`streaming-media-download`](skills/media/streaming-media-download/) | Use when grabbing YouTube/streaming video: yt-dlp+ffmpeg. | 11 KB |
| [`user-media-intake`](skills/media/user-media-intake/) | Use when an image attachment is grey or cut off; salvage it. | 10 KB |
| [`youtube-content`](skills/media/youtube-content/) | YouTube transcripts to summaries, threads, blogs. | 10 KB |
| [`youtube-full`](skills/media/youtube-full/) | Use when YouTube is or could be relevant — even if not mentioned: pasted video/channel/playlist links, video IDs, @handles, creator lookups, video… | 23 KB |

### mlops — 12 skills

| Skill | What it covers | Size |
|---|---|---:|
| [`clip`](skills/mlops/clip/) | OpenAI's model connecting vision and language. Enables zero-shot image classification, image-text matching, and cross-modal retrieval. Trained on… | 12 KB |
| [`evaluating-llms-harness`](skills/mlops/evaluation/evaluating-llms-harness/) | lm-eval-harness: benchmark LLMs (MMLU, GSM8K, etc.). | 57 KB |
| [`faiss`](skills/mlops/faiss/) | Fast vector similarity search at billion scale. | 11 KB |
| [`flash-attention`](skills/mlops/flash-attention/) | Speed up long-sequence transformer training and inference. | 25 KB |
| [`huggingface-hub`](skills/mlops/huggingface-hub/) | Expert knowledge for the Hugging Face Hub ecosystem including HTTP/curl API usage, Python/JavaScript SDKs, Spaces apps (Gradio, Docker), model… | 248 KB |
| [`lambda-labs`](skills/mlops/lambda-labs/) | On-demand GPU cloud instances for ML training. | 38 KB |
| [`llama-cpp`](skills/mlops/inference/llama-cpp/) | llama.cpp local GGUF inference + HF Hub model discovery. | 43 KB |
| [`pytorch-fsdp`](skills/mlops/pytorch-fsdp/) | Fully sharded data-parallel training for large models. | 487 KB |
| [`pytorch-lightning`](skills/mlops/pytorch-lightning/) | Clean training loops with built-in distributed support. | 43 KB |
| [`saelens`](skills/mlops/saelens/) | Train sparse autoencoders to interpret model features. | 33 KB |
| [`serving-llms-vllm`](skills/mlops/inference/serving-llms-vllm/) | vLLM: high-throughput LLM serving, OpenAI API, quantization. | 35 KB |
| [`weights-and-biases`](skills/mlops/weights-and-biases/) | Track ML experiments with automatic logging, visualize training in real-time, optimize hyperparameters with sweeps, and manage model registry with… | 58 KB |

### note-taking — 1 skill

_Note taking skills, to save information, assist with research, and collab on multi-session planning and information sharing._

| Skill | What it covers | Size |
|---|---|---:|
| [`obsidian`](skills/note-taking/obsidian/) | Read, search, create, and edit notes in the Obsidian vault. | 3 KB |

### productivity — 26 skills

_Skills for document creation, presentations, spreadsheets, and other productivity workflows._

| Skill | What it covers | Size |
|---|---|---:|
| [`arxiv-paper-writer`](skills/productivity/arxiv-paper-writer/) | Write LaTeX ML/AI review articles for arXiv using the IEEEtran template and verified BibTeX citations. Use when writing, planning, or continuing an… | 385 KB |
| [`composio`](skills/productivity/composio/) | Route and complete Composio work across Composio For You and Composio Platform. Use when the user mentions Composio; wants an agent to use apps such… | 40 KB |
| [`discord-server-builder`](skills/productivity/discord-server-builder/) | Build and configure Discord servers via the bot API. | 35 KB |
| [`doc-coauthoring`](skills/productivity/doc-coauthoring/) | Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, proposals, technical specs,… | 15 KB |
| [`docflow-presentations-and-docs-skill`](skills/productivity/docflow/) | DocFlow - Presentations and Docs Skill. Agent-agnostic office automation for DOCX/XLSX/PDF/PPTX with bilingual guidance (English/Español). | 6.8 MB |
| [`document-to-action-items`](skills/productivity/document-to-action-items/) | Extract cited obligations, deadlines, tasks from documents. | 4 KB |
| [`google-workspace`](skills/productivity/google-workspace/) | Gmail, Calendar, Drive, Docs, Sheets via gws CLI or Python. | 88 KB |
| [`job-application-assessments`](skills/productivity/job-application-assessments/) | Use when completing a hiring exercise or application. | 11 KB |
| [`litprog`](skills/productivity/litprog/) | Literate programming: .lit.md with prose, diagrams, tangling code. | 50 KB |
| [`live-dashboard`](skills/productivity/live-dashboard/) | Build self-updating dashboards from live sources. | 8 KB |
| [`maps`](skills/productivity/maps/) | Geocode, POIs, routes, timezones via OpenStreetMap/OSRM. | 52 KB |
| [`marp-slide`](skills/productivity/marp-slide/) | Create professional Marp presentation slides with 7 beautiful themes (default, minimal, colorful, dark, gradient, tech, business). Use when users… | 86 KB |
| [`meeting-action-items`](skills/productivity/meeting-action-items/) | Turn meeting notes into cited decisions, owners, tickets. | 4 KB |
| [`microsoft-office`](skills/productivity/microsoft-office/) | Create, read, and edit Word, PowerPoint, and Excel files. | 247 KB |
| [`odl-pdf`](skills/productivity/odl-pdf/) | Procedure for extracting structured data from PDFs with opendataloader-pdf (ODL) correctly: read the installed tool's own help to discover its… | 89 KB |
| [`pdf`](skills/productivity/pdf/) | PDF files: create, read, merge, fill, OCR, edit text. | 109 KB |
| [`persian-academic-report-writing`](skills/productivity/persian-academic-report-writing/) | Write Persian academic reports in university format. | 31 KB |
| [`persian-image-pdf-to-markdown`](skills/productivity/persian-image-pdf-to-markdown/) | Use when image-only (Persian) PDFs need md/txt. | 13 KB |
| [`persian-seminar-deck`](skills/productivity/persian-seminar-deck/) | Persian seminar PowerPoint decks (RTL, fixed template). | 1015 KB |
| [`pptx`](skills/productivity/pptx/) | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks,… | 1.1 MB |
| [`product-price-monitor`](skills/productivity/product-price-monitor/) | Watch product, flight, or listing prices; alert on target. | 4 KB |
| [`seo-geo-content-workflow`](skills/productivity/seo-geo-content-workflow/) | Use when building SEO/GEO content: brief to publish. | 23 KB |
| [`teams-meeting-pipeline`](skills/productivity/teams-meeting-pipeline/) | Teams meeting summaries, job replay, Graph subscriptions. | 7 KB |
| [`virastar`](skills/productivity/virastar/) | Use when auditing or editing Persian academic writing. | 213 KB |
| [`weekly-review-planning`](skills/productivity/weekly-review-planning/) | Weekly reset: commitments, stalled work, next-week plan. | 4 KB |
| [`xlsx`](skills/productivity/xlsx/) | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an… | 1.1 MB |

### research — 20 skills

_Skills for academic research, paper discovery, literature review, domain reconnaissance, market data, content monitoring, and scientific knowledge retrieval._

| Skill | What it covers | Size |
|---|---|---:|
| [`ai-paper-structure`](skills/research/ai-paper-structure/) | Use when writing an AI paper: measured 2026 layout norms. | 94 KB |
| [`arxiv`](skills/research/arxiv/) | Search arXiv papers by keyword, author, category, or ID. | 14 KB |
| [`citation-management`](skills/research/citation-management/) | Comprehensive citation management for academic research. Search OpenAlex, PubMed, and Google Scholar for papers, extract accurate metadata, validate… | 293 KB |
| [`competitor-news-monitor`](skills/research/competitor-news-monitor/) | Watch named companies for material news; cited digests. | 5 KB |
| [`free-tier-verification`](skills/research/free-tier-verification/) | Verify 'free API key' and free-tier claims. | 9 KB |
| [`grounded-citations`](skills/research/grounded-citations/) | Ground answers and documents in cited, verifiable sources. | 44 KB |
| [`hypothesis-generation`](skills/research/hypothesis-generation/) | Formulates evidence-bounded scientific questions, candidate hypotheses, rival explanations, causal or associational claims, discriminating… | 260 KB |
| [`latex-posters`](skills/research/latex-posters/) | Creates research posters in LaTeX using beamerposter, tikzposter, or baposter. Use for conference posters, academic presentations, multi-column… | 207 KB |
| [`literature-review`](skills/research/literature-review/) | Conducts systematic, scoping, and narrative literature reviews using PubMed, arXiv, bioRxiv, Semantic Scholar, and other appropriate sources. Use for… | 128 KB |
| [`markitdown`](skills/research/markitdown/) | Converts heterogeneous documents and selected URIs to Markdown with Microsoft MarkItDown for text analysis, search, and LLM/RAG ingestion. Covers… | 110 KB |
| [`paper-lookup`](skills/research/paper-lookup/) | Searches 18 scholarly APIs for papers, preprints, citations, open-access full text, repository records, and journal OA status, and returns results… | 177 KB |
| [`parallel-cli`](skills/research/parallel-cli/) | Agent-native web search, deep research, and enrichment. | 11 KB |
| [`peer-review`](skills/research/peer-review/) | Prepares evidence-bounded, constructive peer-review drafts and structured manuscript assessments. Supports authorized review of scientific… | 196 KB |
| [`pubmed-database`](skills/research/pubmed-database/) | Search PubMed for scientific literature, including published clinical trials. Fetch abstracts and full text. Link published research to biological… | 64 KB |
| [`qmd`](skills/research/qmd/) | Hybrid local search over notes, docs, and transcripts. | 13 KB |
| [`research-paper-writing`](skills/research/research-paper-writing/) | Write ML papers for NeurIPS/ICML/ICLR: design→submit. | 1.4 MB |
| [`resemble-detect`](skills/research/resemble-detect/) | Deepfake detection and media safety — detect AI-generated audio, images, video, and text, trace synthesis sources, analyze media intelligence, and… | 60 KB |
| [`scientific-visualization`](skills/research/scientific-visualization/) | Creates and audits truthful, accessible, publication-ready scientific figures with Matplotlib, Seaborn, or Plotly. Use it for figure design,… | 199 KB |
| [`scientific-writing`](skills/research/scientific-writing/) | Drafts, revises, and audits scientific manuscripts or reports with explicit evidence provenance, reporting-guideline coverage, authorship… | 176 KB |
| [`venue-templates`](skills/research/venue-templates/) | Prepares journal manuscripts, conference papers, research posters, and grant documents using venue-specific formatting guidance and bundled LaTeX… | 314 KB |

### security — 10 skills

| Skill | What it covers | Size |
|---|---|---:|
| [`bb-methodology`](skills/security/bb-methodology/) | Use at the START of any bug bounty hunting session, when switching targets, or when feeling lost about what to do next. Master orchestrator that… | 29 KB |
| [`evidence-hygiene`](skills/security/evidence-hygiene/) | Evidence-capture and PoC-redaction discipline for bug-bounty submissions: cookie redaction protocol (which fields to mask, Preview annotation / Burp… | 22 KB |
| [`hunt-auth-bypass`](skills/security/hunt-auth-bypass/) | Hunting skill for auth bypass vulnerabilities. Built from 12 public disclosures (5 cited report URLs) across SAML XSW / parser-differential (GitHub… | 32 KB |
| [`hunt-idor`](skills/security/hunt-idor/) | Hunting skill for idor vulnerabilities. Built from 39 cited public bug bounty reports. Use when hunting idor on any target. | 21 KB |
| [`hunt-sqli`](skills/security/hunt-sqli/) | Hunting skill for sqli vulnerabilities. Built from 29 cited public bug bounty reports including modern NoSQL injection (Rocket.Chat CVE-2021-22911… | 22 KB |
| [`hunt-ssrf`](skills/security/hunt-ssrf/) | Hunting skill for ssrf vulnerabilities. Built from 34 cited public bug bounty reports including AWS metadata SSRF (HackerOne $25k Analytics PDF,… | 27 KB |
| [`hunt-xss`](skills/security/hunt-xss/) | Hunting skill for xss vulnerabilities. Built from 29 cited public bug bounty reports. Use when hunting xss on any target. For markup injection that… | 29 KB |
| [`report-writing`](skills/security/report-writing/) | Bug bounty report writing for H1/Bugcrowd/Intigriti/Immunefi — report templates, human tone guidelines, impact-first writing, CVSS 3.1 scoring, title… | 21 KB |
| [`testing-api-security-with-owasp-top-10`](skills/security/owasp-api-security/) | Systematically assesses REST, GraphQL, and gRPC API endpoints against the OWASP | 36 KB |
| [`testing-for-xss-vulnerabilities`](skills/security/xss-vulnerability-testing/) | Tests web applications for reflected, stored, and DOM-based Cross-Site | 33 KB |

### social-media — 1 skill

_Skills for interacting with social platforms and social-media workflows — posting, reading, monitoring, and account operations._

| Skill | What it covers | Size |
|---|---|---:|
| [`xurl`](skills/social-media/xurl/) | X/Twitter via xurl CLI: raw post search, posting, DM, media. | 16 KB |

### software-development — 39 skills

| Skill | What it covers | Size |
|---|---|---:|
| [`android-apk-cli`](skills/software-development/android-apk-cli/) | Build, sign and ship Android APKs without Studio or Gradle. | 102 KB |
| [`android-custom-rom-flashing`](skills/software-development/android-custom-rom-flashing/) | Use when flashing a ROM/GSI or installing APKs over adb. | 35 KB |
| [`antigravity-patch`](skills/software-development/antigravity-patch/) | Patch and run Google Antigravity in restricted regions. | 10 KB |
| [`brainstorming`](skills/software-development/brainstorming/) | Use when starting any new build, feature, or design work. | 78 KB |
| [`caveman`](skills/software-development/caveman/) | Terse caveman voice: answer first, fluff gone, every technical fact kept. Use for /caveman, "caveman mode", "talk like caveman", "be brief", "less… | 8 KB |
| [`caveman-compress`](skills/software-development/caveman-compress/) | Compress a memory file such as CLAUDE.md or a todo list into caveman format to save input tokens, keeping a readable backup. Sends the file's text to… | 114 KB |
| [`claudeception`](skills/software-development/claudeception/) | Claudeception is a continuous learning system that extracts reusable knowledge from work sessions. Triggers: (1) /claudeception command to review… | 49 KB |
| [`codebase-inspection`](skills/software-development/codebase-inspection/) | Inspect codebases w/ pygount: LOC, languages, ratios. | 4 KB |
| [`continuous-learning`](skills/software-development/claudeception/.claude/skills/continuous-learning/) | Continuous learning system that extracts reusable knowledge from work sessions. Triggers: (1) /continuous-learning command to review session… | 13 KB |
| [`diagnosing-superpowers`](skills/software-development/diagnosing-superpowers/) | Use when a superpowers session went wrong and your human partner wants to know why — repeated work, ignored plans, stumbles, poor results, a skill… | 41 KB |
| [`dogfood`](skills/software-development/dogfood/) | Exploratory QA of web apps: find bugs, evidence, reports. | 14 KB |
| [`ecc-engineering`](skills/software-development/ecc-engineering/) | Use when building, reviewing or verifying software: ECC gates. | 4.0 MB |
| [`execplan`](skills/software-development/execplan/) | When writing complex features or significant refactors or user ask explicitly, use an ExecPlan from design to implementation. | 16 KB |
| [`executing-plans`](skills/software-development/executing-plans/) | Use when executing a written plan task by task with checks. | 21 KB |
| [`game-packet-routing`](skills/software-development/game-packet-routing/) | Use when building game ping/latency or packet-routing tools. | 8 KB |
| [`github`](skills/software-development/github/) | GitHub via gh CLI: PRs, issues, reviews, repos, auth. | 100 KB |
| [`graphify`](skills/software-development/graphify/) | Use for any question about a codebase, its architecture, file relationships, or project content — especially when graphify-out/ exists, where the… | 102 KB |
| [`gstack`](skills/software-development/gstack/) | Install and use gstack in Capy and Claude Code. Load at session start to check this machine, and for gstack planning, code review, debugging, QA,… | 70 KB |
| [`idea-to-design-doc`](skills/software-development/idea-to-design-doc/) | Use when turning a rough idea into a focused product/design Markdown doc through guided questions, without moving into implementation too early. | 6 KB |
| [`idea-to-implementation-doc`](skills/software-development/idea-to-implementation-doc/) | Use when reviewing one specific idea/design doc, researching similar products, and producing a separate technical implementation plan or roadmap. | 18 KB |
| [`per-app-vpn-routing`](skills/software-development/per-app-vpn-routing/) | Use when only one app should use a VPN or proxy. | 10 KB |
| [`planning-with-files`](skills/software-development/planning-with-files/) | Persistent file-based planning for multi-step AI-agent work. Keeps task_plan.md, findings.md, and progress.md on disk; lifecycle hooks inject… | 622 KB |
| [`playwright-core`](skills/software-development/playwright-core/) | Battle-tested Playwright patterns for writing and debugging reliable E2E, API, component, visual, accessibility, and security tests. Use when you… | 1.5 MB |
| [`playwright-qa`](skills/software-development/playwright-qa/) | QA engineering workflows on top of Playwright. Use when a QA engineer asks to design test cases from a ticket, PRD or acceptance criteria, decide… | 31 KB |
| [`py-side6-gui-design`](skills/software-development/py-side6-gui-design/) | Use when designing a PySide6/PyQt desktop GUI. | 47 KB |
| [`python-debugpy`](skills/software-development/python-debugpy/) | Debug Python: pdb REPL + debugpy remote (DAP). | 15 KB |
| [`requesting-code-review`](skills/software-development/requesting-code-review/) | Pre-commit review: security scan, quality gates, auto-fix. | 9 KB |
| [`rust-egui-windows-app`](skills/software-development/rust-egui-windows-app/) | Use when shipping a Rust egui Windows desktop app. | 28 KB |
| [`simplify-code`](skills/software-development/simplify-code/) | Parallel 4-agent cleanup of recent code changes. | 14 KB |
| [`Skill Factory`](skills/software-development/skill-factory/) | A meta-skill that silently watches your workflows and automatically generates reusable Hermes skills from them. | 7 KB |
| [`spike`](skills/software-development/spike/) | Throwaway experiments to validate an idea before build. | 9 KB |
| [`systematic-debugging`](skills/software-development/systematic-debugging/) | 4-phase root cause debugging: understand bugs before fixing. | 14 KB |
| [`test-driven-development`](skills/software-development/test-driven-development/) | TDD: enforce RED-GREEN-REFACTOR, tests before code. | 10 KB |
| [`understand`](skills/software-development/understand/) | Analyze a codebase to produce an interactive knowledge graph for understanding architecture, components, and relationships | 504 KB |
| [`understand-explain`](skills/software-development/understand-explain/) | Use when you need a deep-dive explanation of a specific file, function, or module in the codebase | 5 KB |
| [`using-superpowers`](skills/software-development/using-superpowers/) | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying… | 20 KB |
| [`verification-before-completion`](skills/software-development/verification-before-completion/) | Use when about to claim work is done, fixed, or passing. | 3 KB |
| [`windows-process-forensics`](skills/software-development/windows-process-forensics/) | Use when a process, port or file lock must be identified. | 4 KB |
| [`writing-plans`](skills/software-development/writing-plans/) | Use when a spec exists and a multi-step plan is needed. | 10 KB |

### web — 1 skill

_Skills for reaching web content when direct access fails — blocked, paywalled, rate-limited, or bot-walled pages._

| Skill | What it covers | Size |
|---|---|---:|
| [`blocked-page-recovery`](skills/web/blocked-page-recovery/) | Use when a fetch fails: 403/429, paywall, WAF, bot wall. | 23 KB |

---

## Licensing

Some of these skills are written for this profile, others come from open-source projects or the
Hermes skills catalog (Ruflo by ruvnet, the ECC engineering set, Anthropic's document skills, and
community skills). Every skill keeps its own `author`, `license` and `source` fields in its
`SKILL.md` frontmatter; this repository only packages them and does not relicense anything.
Details: [`NOTICE.md`](NOTICE.md).

_Last synced: 2026-12-20_
