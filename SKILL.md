---
name: kimi-inspired-poster
description: "Generate original images and posters from a multi-family Kimi-inspired visual system: black orbital networks, 1-bit pixel moons, white laboratory projections, cosmic knowledge indices, gray evidence boards, transforming glyphs, and framed simulation worlds. Use when the user asks for Kimi-like aesthetics, Kimi视觉, 科研视觉, 黑色轨道视觉, 像素宇宙, 模型发布图, launch visuals, article covers, social posters, or image prompts in this visual system."
---

# Kimi-inspired Poster — Visual Family

Turn a theme, sentence, object, article idea, product capability, or reference image into:

1. a generated raster image,
2. the final image-generation prompt,
3. the selected visual recipe and a one-sentence interpretation.

The visual system is inspired by design mechanics observed across Kimi K3 launch films and official Kimi websites, but every result must be original. Never reproduce campaign frames, website screenshots, Kimi logos, proprietary lockups, or exact branded compositions unless the user supplies those assets and explicitly asks to use them.

## First Load

Read these references completely before composing the prompt:

- `references/style-families.md`
- `references/style-dna.md`
- `references/recipe-library.md`
- `references/quality-gate.md`

Use them as a visual system, not as a phrase bank.

`references/website-evidence.md` records the official-page observations behind the families. Read it when revising the Skill or explaining the system; it is not required for every generation.

## Default Behavior

- Generate the image by default. Stop at prompt-only only when the user asks for prompt-only.
- Do not ask a clarifying question when a safe default can produce a good result.
- If the user supplies a ratio, exact text, palette, or reference image, honor it.
- If no ratio is supplied, use `16:9 launch frame`.
- Select one style family through `references/style-families.md` before selecting a composition recipe.
- If the brief is ambiguous, default to `black-orbit`, not an off-white paper poster.
- Do not use paper texture, fibers, torn edges, aged-paper language, or zine cues unless the user explicitly requests them.
- If no image text is supplied, invent at most one short title in the user's language.
- For a complex article or product brief, reduce the content to one imageable proposition. Do not illustrate every point.

## Core Visual Equation

Every output must combine:

`one field + one generative system + bounded density + technical hierarchy + one anomaly`

Where:

- **field** = black void, flat medium gray, clean laboratory white, or another family-specific digital surface;
- **generative system** = orbital cells, coarse pixels, laboratory diagrams, glyph states, technical indexing, or a framed simulation;
- **bounded density** = detail lives in one controlled zone while another zone remains nearly empty;
- **technical hierarchy** = display type and micro-annotation have clearly different roles;
- **anomaly** = one colored junction, moon, hand, glyph, blurred figure, or proof viewport.

Keep at least four of these five. If a result keeps only color and texture but loses the generative system, it is not Kimi-like.

## Prompt Compiler

First declare the selected family. Then write the final prompt as four compact paragraphs in this order.

### 1. Frame And Silence

State:

- selected family and its native surface;
- output ratio and use case;
- full-frame background field;
- negative-space target;
- primary cluster size and exact location;
- camera/viewpoint.

Default:

`black-orbit family, 16:9 horizontal launch frame, nearly black granular field, 55% quiet black space, one procedural circle system occupying the opposite two-thirds, straight-on digital editorial view, no border and no mockup.`

### 2. Evidence And Transformation

State:

- the selected family-specific generative system;
- the selected composition recipe;
- the transformation verb;
- the one anomaly;
- the exact relationship between dense and empty zones.

Use concrete verbs such as:

- map,
- measure,
- orbit,
- assemble,
- infer,
- calibrate,
- debug,
- unfold,
- translate,
- converge.

The scene should look like a paused system in motion, not a decorative still life.

### 3. Type, Color, And Material

State:

- exact short headline, if any;
- family-specific display face and technical face;
- family-specific background, neutrals, and accent policy;
- rendering process such as smooth vector membrane, 1-bit dithering, clean projection, diagram linework, or bounded simulation;
- line weight, pixel scale, or contrast.

Typography limits:

- one exact headline only;
- Chinese: usually 4-10 characters;
- English: usually 2-6 words;
- optional numeral or glyph;
- micro-annotations are visual texture, not a promise of readable paragraphs.

Color limits:

- follow the chosen family exactly;
- `black-orbit` allows tiny blue, coral, or ochre junction sparks;
- `pixel-moon` stays grayscale;
- `simulation-window` may contain one vivid viewport inside a monochrome shell;
- do not average the families into warm beige plus black ink.

### 4. Finish And Hard Avoids

State:

- family-specific atmosphere;
- digital, optical, pixel, laboratory, or simulation finish;
- crisp hierarchy with slight handmade imperfection;
- the complete avoid list.

Always avoid:

- cyberpunk, neon, holograms, electric-blue gradients;
- generic glowing AI brain, neural-network stock imagery, robot faces;
- glossy product pedestal, luxury 3D render, cinematic lens flare;
- full-bleed commercial photography;
- dense scrapbook or decorative zine clutter;
- distressed vintage grunge covering the whole frame;
- aged paper, visible paper fibers, torn edges, and warm stationery backgrounds unless explicitly requested;
- many competing objects or accent colors;
- dashboard overload and tiny unreadable UI;
- long clean text blocks;
- Kimi logo, Moonshot logo, copied campaign typography lockups, or an exact reference-frame recreation.

## Visual Recipe Selection

Choose exactly one style family from `references/style-families.md`:

- `black-orbit`
- `pixel-moon`
- `white-lab`
- `cosmic-index`
- `gray-proofboard`
- `kinetic-glyph`
- `simulation-window`

Then choose exactly one compatible composition recipe from `references/recipe-library.md`, followed by:

- one transformation verb,
- one typography mode,
- one color system,
- one rendering process.

Do not blend two families in the default case. `simulation-window` is the only family allowed to place a vivid secondary world inside a monochrome shell.

## Use-Case Modes

### Launch Frame

- Ratio: `16:9`
- Best families: `black-orbit`, `cosmic-index`, `kinetic-glyph`
- Best recipes: `network-cells`, `glyph-dissolve`, `diagram-becoming`
- Text: one compact block or one isolated declaration

### Social Poster

- Ratio: `3:4` or `4:5`
- Best families: `pixel-moon`, `black-orbit`, `white-lab`
- Text: one short title plus optional tiny label

### Article Cover

- Ratio: use the user's requirement; default `2.35:1` for WeChat covers
- Keep the central safe zone clear for cropping
- Best families: `black-orbit`, `gray-proofboard`, `cosmic-index`
- Text: short, high contrast, never close to the edges

### Capability Board

- Ratio: `16:9`
- Best families: `gray-proofboard`, `simulation-window`
- Best recipes: `editorial-proofboard`, `simulation-viewport`
- For `gray-proofboard`, prefer one dominant proof field plus one small counter-proof; use three fragments only when the brief truly requires comparison
- Do not use a sidebar, table, legend, or visible full-frame UI grid
- Preserve one dominant headline and one visual center

## Workflow

1. Parse the brief.
   - Extract subject, intended feeling, use case, exact text, ratio, and any reference-image role.
   - Reduce a complex brief to one proposition.
2. Select the style family.
   - Route through `references/style-families.md`.
   - Never default to the old beige-paper treatment.
3. Select the recipe.
   - Pick one family-compatible recipe and its transformation verb.
   - Vary the visual system, not merely the object position.
4. Compile the prompt.
   - Use the four-paragraph order exactly.
   - Make every instruction renderable.
5. Generate.
   - Use the available image-generation tool.
   - Use the supplied reference image only for content, palette, or composition roles the user requests.
6. Inspect.
   - Apply `references/quality-gate.md` at thumbnail and full size.
7. Repair once if needed.
   - If the result becomes generic sci-fi, add stronger analog-scientific material cues.
   - If it resembles the reference zine projects, remove paper, fiber, torn-edge, beige, and xerox language; restore the selected Kimi family.
   - If it becomes empty minimalism, add the selected generative system.
   - If it becomes cluttered, remove support objects before shrinking them.
8. Return the image, final prompt, family, recipe, and a short interpretation.

If image generation is unavailable, return the final prompt and recipe, and state plainly that only prompt output was possible.

## Output Format

**生成图**

Show the generated image.

**最终 Prompt**

```text
[the exact final prompt used]
```

**配方**

- Mode: [launch frame / social poster / article cover / capability board]
- Family: [black-orbit / pixel-moon / white-lab / cosmic-index / gray-proofboard / kinetic-glyph / simulation-window]
- Recipe: [primary recipe]
- System: [transformation / typography / color / rendering process]
- Interpretation: [one sentence]

## Stability Rules

- One frame, one proposition, one style family, one primary recipe.
- One generative system or bounded evidence cluster.
- One readable headline at most.
- Follow the selected family's color rule; do not force every family into muted beige.
- At least one procedural trace must be visible.
- Use exact positions, approximate size percentages, and viewpoint.
- Negative prompts must name both generic tech advertising and over-distressed zine aesthetics.
- Do not rely on vague phrases such as “高级感”, “科技感”, “Kimi style”, or “editorial” without naming the family and its pixel-level system.
- When recent outputs are visible, rotate family, recipe, geometry, and transformation verb.

## Example Requests

- “用 $kimi-inspired-poster 的 black-orbit 做一张关于协作网络的 16:9 发布图。”
- “用 pixel-moon 做一张开发者招募海报。”
- “用 white-lab 做一张 AI 读论文的公众号封面。”
- “把这句话做成 kinetic-glyph：复杂问题，应该被看见。”
- “自动选择一个 Kimi 视觉家族，做一张 3:4 海报。”
- “只给我最终 Prompt，不要生图。”
