# Infographic / PPT Visual Branch

Precondition: the top-level router has already confirmed `infographic-ppt`. Do not repeat the branch question.

Create article-ready diagrams whose structure is deterministic and whose visual language is Kimi-inspired. Typeset every real word with the vector renderer; never ask an image model to spell long Chinese copy.

## Core Contract

The result must satisfy all four conditions:

1. **Exact text** — preserve user copy verbatim. Line wrapping is allowed; silent rewriting, omission, fake text, and ellipsis are forbidden.
2. **One cognitive anchor** — one image explains one main relationship. Split overloaded material into a numbered series.
3. **Kimi kernel** — one quiet field + one bounded information system + technical hierarchy + one restrained anomaly.
4. **Useful files** — deliver editable SVG and matching PNG from the same specification.

## Typography and Color Gate

Before rendering, assign every text element to one of four roles:

- **display** — light modern Chinese sans / geometric Latin sans, large scale, tight tracking, weight 430–520;
- **metric** — the only medium-weight tier, used for short numerals or one technical term;
- **body** — cool mid-gray, regular weight, generous line height;
- **metadata** — smaller and dimmer than body copy, with tracked mono reserved for indices and coordinates.

Do not simulate authority by making every heading bold. The system should feel precise because of scale, spacing, and isolation.

Color follows the same restraint:

- use absolute black or silver-white as the dominant field;
- use cool gray rather than beige, green-gray, or warm paper neutrals;
- concentrate cobalt and violet into one optical event occupying less than five percent of solid colored area;
- one diffused background-scale cobalt/violet haze is allowed, but multiple glows, rainbow gradients, and glass panels are forbidden.

Read these references only when needed:

- style selection: `references/infographic-layout-families.md`
- JSON fields and content limits: `references/infographic-content-schema.md`
- final inspection: `references/infographic-qa-checklist.md`
- exact visual tokens: `references/infographic-design-dna.json`

## Workflow

### 1. Preserve the Source

Copy all user-provided text into a working spec before editing. Separate:

- required exact text;
- optional labels that may be written by the agent;
- relationships or order;
- numbers, units, caveats, and sources.

Never invent product claims, metrics, causal relationships, or source attributions.

### 2. Extract the Cognitive Anchor

Write one private planning sentence:

`This image helps the reader see that [A] becomes/affects/differs from [B] through [C].`

If the sentence requires more than one conjunction, create multiple images. For an article, propose a shot list with one anchor per image before rendering.

### 3. Choose One Layout

Route by relationship:

| Relationship | Layout |
|---|---|
| ordered steps, pipeline, cause to effect | `flow` |
| change over time, milestones | `timeline` |
| hierarchy, stack, progressive depth | `layers` |
| before/after, A/B, alternatives | `comparison` |
| parallel facts, features, evidence | `cards` |
| one center with related parts | `framework` |
| one thesis, quote, or concept | `quote` |

Do not force an unordered list into a fake flowchart.

### 4. Choose One Visual Family

Use `references/infographic-layout-families.md`. Default routing:

| Intent | Family |
|---|---|
| network, agents, collaboration, process | `orbit-flow` |
| developer culture, layer cycles, terminal logic | `pixel-moon` |
| mechanism, architecture, reasoning | `lab-blueprint` |
| knowledge, research, timeline, method | `knowledge-index` |
| evidence, cases, multi-part explanation | `proof-grid` |
| product features, metrics, dense modules | `signal-panel` |
| thesis, abstract concept, editorial opener | `glyph-editorial` |

Use exactly one family per image. A multi-image series may alternate families only when it helps the article hierarchy.

### 5. Build the JSON Spec

Create a spec matching `references/infographic-content-schema.md`. Recommended defaults:

- article landscape: `1600 × 900`;
- vertical article card: `1200 × 1600`;
- social square: `1200 × 1200`;
- 3–6 nodes per image;
- node body: 18–55 Chinese characters;
- title: 6–22 Chinese characters.

If exact text does not fit at the minimum readable size, split the image. Never solve overflow by shrinking everything into illegibility.

### 6. Render SVG and PNG

Run:

```bash
python3 scripts/render_infographic.py input.json --out output/name --format both --strict
```

The command writes `output/name.svg` and `output/name.png`. `--strict` fails on overflow, missing edge endpoints, duplicate node IDs, or unsupported values.

For quick iteration, use `--format png`. For delivery, always use `both`.

### 7. Inspect at Two Sizes

Check the PNG at full size and thumbnail size. Then run the checklist in `references/infographic-qa-checklist.md`.

Revise the spec instead of manually editing only one output format. SVG and PNG must remain siblings generated from the same source.

## Optional Image Layer

Use an image model only when a concept truly needs a photo, specimen, texture, or illustrative object. Generate that object without any words, place it in one bounded image band, then typeset all real copy with the renderer.

Never use generated imagery for:

- node labels;
- product metrics;
- dates or units;
- paragraphs;
- arrows or formal relationships.

## Output

Return:

- the cognitive anchor in one sentence;
- selected `layout` and `style`;
- the saved JSON spec;
- matching SVG and PNG paths;
- any overflow, factual, or source caveat.

When producing an article series, also return a short shot list in reading order.

## Forbidden

- generic blue-gradient “AI technology” dashboards;
- beige paper or torn-zine styling by default;
- neon glow, glassmorphism, cyberpunk circuitry, or stock 3D icons;
- evenly filling every part of the canvas;
- decorative arrows that imply a relationship not present in the source;
- more than two accent colors;
- paragraphs generated as pixels by an image model;
- fake microcopy pretending to be data;
- silently truncating, paraphrasing, or correcting the user’s text;
- placing a logo or claiming official Kimi authorship.
