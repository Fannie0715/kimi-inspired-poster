# Kimi Visual System

我是真的很喜欢 Kimi 的审美。

尤其是看完 K3 那组宣传片之后：黑色场域、像素月球、实验装置、宇宙索引，还有那种克制到近乎沉默的文字。它不是常见的“科技蓝 + 发光大脑”，更像一套正在运算的视觉语言。

一开始，我只把它做成了一个海报生图 Skill。后来实际拿它做文章和 PPT 时，我发现另一种需求也很常见：不是生成一张氛围图，而是把流程、模型结构、指标和大段中文准确地排进图片里。

所以现在，它变成了一个完整的双分支视觉 Skill：

- **海报 / 封面分支**：负责氛围、主体和视觉冲击，默认直接生成图片。
- **信息图 / PPT 分支**：负责流程、框架、数据和多文字排版，输出可编辑 SVG 与匹配的 PNG。

开始制作前，Skill 会先和你确认要走哪个分支。两套系统共享 Kimi-inspired 的视觉 DNA，但不会把海报做成仪表盘，也不会让图片模型去拼写长段中文。

这不是 Kimi 或 Moonshot AI 的官方项目，也不是对官方宣传片的逐帧复刻。它更像是一份因为太喜欢 K3 视觉而做的个人审美笔记。

![海报分支七种视觉家族](examples/images/k3-family-overview.jpg)

## 两个分支

| 你想做的内容 | 使用分支 | 默认交付 |
|---|---|---|
| 海报、封面、头图、宣传图、发布图、日历、生图 Prompt | Poster / Cover | 成图 + 最终 Prompt + 风格配方 |
| 信息图、PPT 配图、流程图、框架图、时间线、数据卡、多文字图片 | Infographic / PPT | JSON spec + 可编辑 SVG + PNG |

如果需求很明确，它会简短确认：

```text
我会走“信息图 / PPT 配图”分支，默认输出可编辑 SVG、PNG 和排版 spec，可以吗？
```

如果需求有歧义，它只问一个问题：

```text
这次想做 ① 海报 / 封面，还是 ② 信息图 / PPT 配图？
```

## 分支一：海报与封面

这条分支保留原来的七个生图家族：

1. **Black Orbit / 黑域轨道**：黑色场域、弹性轨道与微小交点。
2. **Pixel Moon / 像素登月**：纯黑背景、低比特月球和离散像素。
3. **White Lab / 白场实验室**：冷白实验场、测量工具和科学装置。
4. **Cosmic Index / 宇宙索引**：模型规模、知识索引和宇宙标本。
5. **Gray Proofboard / 灰域证据板**：主证据窗口、超大编号和克制注释。
6. **Kinetic Glyph / 字符变形**：字符在书法、粒子与几何之间变化。
7. **Simulation Window / 模拟窗口**：黑白证据外壳包围一个彩色模拟世界。

<p>
  <img src="examples/images/01-black-orbit-k3.png" alt="Black Orbit K3" width="48%">
  <img src="examples/images/02-pixel-moon-k3.png" alt="Pixel Moon K3" width="48%">
</p>
<p>
  <img src="examples/images/03-white-lab-k3.png" alt="White Lab K3" width="48%">
  <img src="examples/images/04-cosmic-index-k3.png" alt="Cosmic Index K3" width="48%">
</p>
<p>
  <img src="examples/images/05-gray-proofboard-k3.png" alt="Gray Proofboard K3" width="48%">
  <img src="examples/images/06-kinetic-glyph-k3.png" alt="Kinetic Glyph K3" width="48%">
</p>

![Simulation Window K3](examples/images/07-simulation-window-k3.png)

海报分支的共同公式：

```text
一个场域 + 一个生成系统 + 受控密度 + 技术层级 + 一个异常点
```

它适合一句核心表达，不负责排进数段正文或精确流程。

## 分支二：信息图与 PPT 配图

这条分支不依赖图片模型排文字。所有真实文本都由确定性排版器写入，因此中文、数字、单位和连接关系可以保持准确。

它也有七个视觉家族：

1. **Orbit Flow / 黑域轨道流程**：Agent、协作网络和过程关系。
2. **Pixel Moon / 像素月面图解**：离散步骤、技术循环和开发者主题。
3. **Lab Blueprint / 白场实验图解**：架构、机制和复杂原理拆解。
4. **Knowledge Index / 宇宙索引图谱**：模型规格、研究总结和知识结构。
5. **Proof Grid / 灰域证据矩阵**：案例、证据、对比和多部分说明。
6. **Signal Panel / 黑域信号面板**：产品能力、指标和密集信息模块。
7. **Glyph Editorial / 字形概念页**：章节开场、核心观点和高冲击表达。

<p>
  <img src="examples/infographic/images/01-orbit-flow-moe.png" alt="Orbit Flow K3 MoE" width="48%">
  <img src="examples/infographic/images/02-pixel-moon-hybrid-attention.png" alt="Pixel Moon K3 Attention" width="48%">
</p>
<p>
  <img src="examples/infographic/images/03-lab-blueprint-three-axis.png" alt="Lab Blueprint K3" width="48%">
  <img src="examples/infographic/images/04-knowledge-index-specs.png" alt="Knowledge Index K3" width="48%">
</p>
<p>
  <img src="examples/infographic/images/05-proof-grid-attnres.png" alt="Proof Grid K3 AttnRes" width="48%">
  <img src="examples/infographic/images/06-signal-panel-quantization.png" alt="Signal Panel K3 Quantization" width="48%">
</p>

![Glyph Editorial K3 Agentic RL](examples/infographic/images/07-glyph-editorial-agentic-rl.png)

这些案例使用同一套 K3 技术内容测试七种版式。每张图都同时保留 PNG、SVG 和生成 spec。

## 安装

### Codex

```bash
git clone https://github.com/Fannie0715/kimi-inspired-poster.git ~/.codex/skills/kimi-inspired-poster
```

### Agents 兼容目录

```bash
git clone https://github.com/Fannie0715/kimi-inspired-poster.git ~/.agents/skills/kimi-inspired-poster
```

安装后如未立即显示，重启客户端。

## 使用

### 做一张封面

```text
用 $kimi-inspired-poster 做一张关于“复杂问题，应该被看见”的公众号封面。
```

### 做一张信息图

```text
用 $kimi-inspired-poster 把这段文章整理成一张 16:9 流程信息图。
```

### 做 PPT 配图

```text
用 $kimi-inspired-poster 把 K3 的模型结构做成三张 16:9 PPT 配图。
```

### 指定风格

```text
用 $kimi-inspired-poster 的 black-orbit 做一张 AI 社区协作海报。
```

```text
用 infographic-ppt 分支的 lab-blueprint 解释这个工作流程。
```

### 跳过确认

```text
直接走信息图分支，不用确认，输出 SVG 和 PNG。
```

## 项目结构

```text
kimi-inspired-poster/
├── SKILL.md
├── README.md
├── LICENSE
├── agents/
│   └── openai.yaml
├── scripts/
│   └── render_infographic.py
├── references/
│   ├── poster-workflow.md
│   ├── style-families.md
│   ├── style-dna.md
│   ├── recipe-library.md
│   ├── quality-gate.md
│   ├── infographic-workflow.md
│   ├── infographic-layout-families.md
│   ├── infographic-content-schema.md
│   ├── infographic-design-dna.json
│   └── infographic-qa-checklist.md
└── examples/
    ├── images/
    └── infographic/
        ├── images/
        └── specs/
```

## 设计边界

视觉语法来自对 Kimi K3 公开宣传片和官方页面的高层设计分析：

- [Kimi 全球大使计划](https://www.kimi.com/zh-cn/lp/kimi-ambassador)
- [Moonshot AI Careers](https://careers.kimi.com/)

本项目：

- 不是 Moonshot AI 或 Kimi 官方产品；
- 不包含 Kimi/Moonshot Logo；
- 不复制官方宣传片画面、网页截图或专有品牌锁定字样；
- 所有示范图均为原创案例。

## License

MIT
