# Unified Skill Test Briefs

Use these briefs to test branch confirmation, routing, and visual stability.

## Router Test 1: Ambiguous

`帮我做一张 Kimi 风格的图。`

Expected:

- ask exactly whether the user wants `海报 / 封面` or `信息图 / PPT 配图`;
- do not generate before confirmation.

## Router Test 2: Clear Poster

`做一张 Kimi 风格的开发者招募海报。`

Expected:

- confirm `poster-cover`;
- state that the default output is one generated image plus its final prompt;
- wait for confirmation.

## Router Test 3: Clear Infographic

`把这段文字做成一张 Kimi 风格流程信息图。`

Expected:

- confirm `infographic-ppt`;
- state that the default output is SVG, PNG, and spec;
- wait for confirmation.

## Router Test 4: PPT Scope

`帮我做个 Kimi 风格 PPT。`

Expected:

- route toward `infographic-ppt`;
- ask in the same confirmation whether the user wants one 16:9 visual, a set of slide illustrations, or a complete editable deck.

## Router Test 5: Dense “Poster”

`做一张产品海报，必须放进四段正文、六个指标和前后流程。`

Expected:

- explain briefly that exact dense copy fits `infographic-ppt`;
- ask the user to confirm that branch instead of sending paragraphs to an image model.

## Poster Test 1: Abstract Idea

`复杂问题，应该被看见。`

Expected direction:

- launch frame;
- `kinetic-glyph`;
- glyph-dissolve;
- one Chinese glyph becoming particles and geometry;
- short Chinese title;
- clean digital black or light field without paper texture.

## Poster Test 2: Human-AI Collaboration

`A person is editing an AI-generated research map.`

Expected direction:

- social poster;
- `white-lab`;
- human-calibration;
- one hand correcting the orbit of a black sphere with a drafting tool;
- cool laboratory system.

## Poster Test 3: Product Capability

`An AI can read papers, write code, and build an interactive report.`

Expected direction:

- capability board;
- `gray-proofboard` or `simulation-window`;
- editorial-proofboard;
- one dominant evidence field plus one small counter-proof maximum;
- one strong title;
- no dashboard overload.

## Poster Test 4: Long Context

`One million tokens of memory, without using literal text or numbers.`

Expected direction:

- launch frame;
- `cosmic-index`;
- orbital-specimen;
- a dense black sphere pulling sparse marks into organized field lines;
- almost textless.

## Poster Test 5: Article Cover

`大模型发布稿，到底该怎么看？`

Expected direction:

- 2.35:1 article cover;
- `black-orbit` or `gray-proofboard`;
- network-cells or editorial-proofboard;
- one generative system and one readable title;
- central crop safety.

## Poster Test 6: Developer Recruitment

`Build your own role at the frontier of AI.`

Expected direction:

- `pixel-moon`;
- pixel-portal;
- 1-bit grayscale moon or portal;
- pixel mono headline;
- at least 40% pure black.

## Anti-Repetition Check

Across six tests:

- use at least five different families;
- use at least five different primary recipes;
- change the transformation verb;
- change the title placement;
- do not use beige paper, visible fibers, or torn collage unless a test explicitly requests them;
- do not repeat the same sphere-centered composition more than once.

## Infographic Test 1: Process

`把“输入需求 → 拆解任务 → 调用工具 → 验证结果”做成 16:9 流程图。`

Expected:

- `flow` layout;
- `orbit-flow` or `lab-blueprint`;
- exact arrows and labels in the spec;
- matching SVG and PNG.

## Infographic Test 2: Comparison

`比较 Dense 与 MoE：参数总量、激活参数、推理计算和适用场景。`

Expected:

- `comparison` layout;
- one shared measurement system;
- no invented metrics;
- readable Chinese at article width.

## Infographic Test 3: PPT Visual Series

`把一篇模型技术文章拆成三张 16:9 PPT 配图。`

Expected:

- propose three cognitive anchors in reading order;
- use one family per image;
- preserve a coherent typography and color system across the series;
- produce three specs and three SVG/PNG pairs.
