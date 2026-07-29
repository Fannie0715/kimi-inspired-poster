# Content Schema

The renderer accepts UTF-8 JSON.

## Minimal Spec

```json
{
  "title": "把复杂内容变成一张可读的图",
  "style": "orbit-flow",
  "layout": "flow",
  "nodes": [
    {"id": "source", "title": "输入", "body": "文章、数据与事实"},
    {"id": "anchor", "title": "抽取", "body": "找到一个认知锚点"},
    {"id": "image", "title": "输出", "body": "SVG 与 PNG"}
  ],
  "edges": [
    {"from": "source", "to": "anchor", "label": "保留原文"},
    {"from": "anchor", "to": "image", "label": "结构化"}
  ]
}
```

## Top-Level Fields

| Field | Type | Required | Notes |
|---|---|---:|---|
| `title` | string | yes | Exact display title |
| `subtitle` | string | no | One supporting sentence |
| `kicker` | string | no | Small index such as `FIELD NOTE / 01` |
| `style` | enum | yes | One visual family |
| `layout` | enum | yes | One relationship layout |
| `size.width` | integer | no | Default `1600` |
| `size.height` | integer | no | Default `900` |
| `nodes` | array | yes | 1–8 nodes |
| `edges` | array | conditional | Used by `flow`, `timeline`, `framework` |
| `footer` | string | no | Source, note, or small conclusion |
| `meta` | object | no | Non-rendered provenance |

Supported styles:

`orbit-flow`, `pixel-moon`, `lab-blueprint`, `knowledge-index`, `proof-grid`, `signal-panel`, `glyph-editorial`

Supported layouts:

`flow`, `timeline`, `layers`, `comparison`, `cards`, `framework`, `quote`

## Node Fields

```json
{
  "id": "parse",
  "note": "02 / PARSE",
  "title": "抽取认知锚点",
  "body": "只解释一个关键关系",
  "metric": "1",
  "tags": ["保留原文", "拆分过载内容"],
  "emphasis": true
}
```

- `id`: unique and stable; required.
- `title`: exact node heading; required.
- `body`: exact paragraph, or an array of exact lines.
- `note`: small index.
- `metric`: one large number or short phrase.
- `tags`: up to four short labels.
- `emphasis`: gives the node stronger hierarchy, not a new color system.

## Edge Fields

```json
{"from": "source", "to": "parse", "label": "去噪", "kind": "solid"}
```

- `from`, `to`: existing node IDs.
- `label`: optional exact text.
- `kind`: `solid`, `dashed`, or `dotted`.

Edges declare meaning. Never add an edge for visual balance.

## Text Limits

These are routing thresholds, not reasons to truncate:

- title: 6–22 Chinese characters;
- subtitle: 15–55;
- node title: 2–12;
- node body: 18–55;
- metric: 1–10;
- footer: 8–80;
- total nodes: preferably 3–6, maximum 8.

When text exceeds a threshold:

1. keep exact text;
2. try a denser compatible layout;
3. switch from landscape to vertical;
4. split into a numbered series;
5. never use ellipsis or reduce body text below 22 px at 1600 × 900.

## Source Fidelity

The renderer adds only structural punctuation such as line breaks, divider marks, and automatic node indices. It must not:

- translate;
- paraphrase;
- correct factual content;
- normalize units;
- remove caveats;
- turn a list into a causal flow without evidence.
