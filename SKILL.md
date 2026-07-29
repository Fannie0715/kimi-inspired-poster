---
name: kimi-inspired-poster
description: "Create original Kimi-inspired visual assets through two confirmed branches: (1) posters, covers, launch visuals, social graphics, calendars, and image-generation prompts; or (2) infographics, PPT/slide visuals, flowcharts, framework maps, timelines, comparisons, data cards, and text-heavy article illustrations rendered as exact SVG and PNG. Use for requests mentioning Kimi aesthetics, K3视觉, 海报, 封面, 头图, 宣传图, 发布图, 信息图, PPT, 幻灯片配图, 流程图, 矢量图, 框架图, 知识图谱, 图文卡片, or 多文字图片."
---

# Kimi Visual System

Route every request into one of two independent branches. Both branches share a quiet computational Kimi-inspired visual kernel, but they use different production methods and must not be blended by default.

## Mandatory Branch Confirmation

Confirm the branch before generating or rendering.

If the request is clear, state the intended branch and output contract in one short sentence, then wait:

- poster example: `我会走“海报 / 封面”分支，默认生成一张成图并附最终 Prompt，可以吗？`
- infographic example: `我会走“信息图 / PPT 配图”分支，默认输出可编辑 SVG、PNG 和排版 spec，可以吗？`

If the request is ambiguous, ask exactly one question:

`这次想做 ① 海报 / 封面，还是 ② 信息图 / PPT 配图？`

Proceed without waiting only when the user explicitly says `直接做`, `不用确认`, or gives an equivalent instruction.

For a request that only says `PPT`, include one extra distinction in the same confirmation: whether the user wants a single 16:9 visual, a set of slide illustrations, or a complete editable deck.

## Branch Router

| User intent or trigger | Branch | Default output |
|---|---|---|
| 海报、封面、头图、宣传图、发布图、招募图、日历、社交视觉、生图 Prompt | `poster-cover` | generated raster image + final prompt + family/recipe |
| 信息图、PPT 配图、流程图、框架图、时间线、对比图、数据卡、知识图谱、多文字图片 | `infographic-ppt` | exact JSON spec + editable SVG + matching PNG |

When triggers conflict, prefer the content requirement over the noun. A “产品海报” containing several exact paragraphs, metrics, and relationships should be confirmed as `infographic-ppt`; an “信息图封面” with one short phrase and an atmospheric visual may be confirmed as `poster-cover`.

## Shared Visual Kernel

Keep:

`one quiet field + one bounded information system + technical hierarchy + one restrained anomaly`

Across both branches:

- use original compositions rather than copied Kimi campaign frames;
- keep black, silver-white, cool gray, cobalt, and violet controlled by the selected family;
- establish hierarchy through scale, spacing, and isolation rather than indiscriminate bold text;
- preserve a large quiet region and concentrate detail in one bounded zone;
- never place Kimi or Moonshot logos or imply official authorship.

Shared DNA does not mean identical layouts. Poster compositions may be atmospheric and generative; infographic compositions must be semantically exact and readable.

## Branch A — Poster / Cover

After confirmation:

1. Read `references/poster-workflow.md` completely.
2. Read:
   - `references/style-families.md`
   - `references/style-dna.md`
   - `references/recipe-library.md`
   - `references/quality-gate.md`
3. Reduce the brief to one imageable proposition.
4. Select exactly one poster family and one compatible recipe.
5. Generate the image by default unless the user requests prompt-only.
6. Return the image, final prompt, family, recipe, and one-sentence interpretation.

Do not place paragraphs, exact metric tables, or formal process relationships inside image-model text.

## Branch B — Infographic / PPT

After confirmation:

1. Read `references/infographic-workflow.md` completely.
2. Read only the needed supporting files:
   - `references/infographic-layout-families.md`
   - `references/infographic-content-schema.md`
   - `references/infographic-design-dna.json`
   - `references/infographic-qa-checklist.md`
3. Preserve exact copy, numbers, units, sequence, relationships, and sources.
4. Choose one cognitive anchor, one semantic layout, and one infographic family.
5. Build the JSON spec and run:

```bash
python3 scripts/render_infographic.py input.json --out output/name --format both --strict
```

6. Inspect at full size and thumbnail size.
7. Return the cognitive anchor, layout, family, JSON spec, SVG, PNG, and any factual caveat.

Default PPT visual size is `1600 × 900`. For a complete editable deck, use the presentation workflow for assembly while keeping this branch responsible for its visual plates and diagrams.

Never ask an image model to spell long Chinese copy, metrics, dates, labels, arrows, or formal relationships.

## Separation Rules

- One request uses one branch unless the user explicitly asks for a coordinated set.
- Do not turn infographic cards into atmospheric image-generation prompts.
- Do not turn poster art into a dashboard full of small text.
- Do not average both systems into a generic blue-gradient technology template.
- If the user changes the amount of copy or required editability after confirmation, pause and reconfirm the branch.

## Delivery Summary

Always state which branch was used.

- `poster-cover`: image + prompt + family + recipe.
- `infographic-ppt`: spec + SVG + PNG + layout + family.
