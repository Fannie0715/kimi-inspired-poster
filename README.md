# Kimi-inspired Poster

我是真的很喜欢 Kimi 的审美。

尤其是看完 K3 那组宣传片之后：黑色场域、像素月球、测量装置、宇宙索引，还有那种克制到近乎沉默的文字。它不是常见的“科技蓝 + 发光大脑”，更像一套正在运算的视觉语言。

所以我把自己喜欢的部分一点点拆开，做成了这个生图 Skill。你不需要会写很长的 Prompt，只要给它一个主题，它会从七种视觉风格里自动挑选，也可以按你指定的风格生成海报。

这不是 Kimi 或 Moonshot AI 的官方项目，也不是复刻官方宣传片。它更像是一份个人审美笔记：把我从 K3 和 Kimi 公开视觉里理解到的高层设计机制，整理成一套所有人都可以使用的生图规则。

![七种视觉家族的 K3 海报总览](examples/images/k3-family-overview.jpg)

## 为什么做这个

一开始我只是想生成几张“像 Kimi 那样安静、冷静、又有一点宇宙感”的图，但模型很容易把科技感理解成蓝色渐变、霓虹 UI、发光大脑，或者直接回到旧纸张拼贴。

后来我发现，真正值得拆的不是某一张图，而是它背后的视觉秩序。于是这个 Skill 会先选择视觉家族，再固定背景、生成系统、密度、字体层级和异常点。即使换成日历、文章封面或产品海报，成品仍然像来自同一个世界。

共同视觉公式：

```text
一个场域 + 一个生成系统 + 受控密度 + 技术层级 + 一个异常点
```

默认直接生成图片；只有明确要求“只要 Prompt”时才输出提示词。

## 七种视觉家族

### 1. Black Orbit / 黑域轨道

黑色颗粒场、巨大弹性圆膜、极细白色轮廓与微小彩色交点。适合协作网络、社区、Agent 系统、生态与关系主题。

![Black Orbit K3](examples/images/01-black-orbit-k3.png)

### 2. Pixel Moon / 像素登月

纯黑背景、1-bit 或 low-bit 灰阶抖动、像素月球、传送门和点阵字体。适合开发者文化、招募、黑客、探索与 moonshot 主题。

![Pixel Moon K3](examples/images/02-pixel-moon-k3.png)

### 3. White Lab / 白场实验室

冷白或灰绿色实验场、手、卡尺、探针、黑色球体和测量图。适合研究、推理、模型架构、工具与人机协作。

![White Lab K3](examples/images/03-white-lab-k3.png)

### 4. Cosmic Index / 宇宙索引

干净骨白数字场、宇宙标本、ASCII、科学版画、轨道索引与衬线声明。适合模型发布、知识、记忆、规模与前沿研究。

![Cosmic Index K3](examples/images/04-cosmic-index-k3.png)

### 5. Gray Proofboard / 灰域证据板

中灰数字场、一个主证据窗口、模糊人物或对象、超大编号与克制注释。适合产品能力、案例、报告和发布总结。

![Gray Proofboard K3](examples/images/05-gray-proofboard-k3.png)

### 6. Kinetic Glyph / 字符变形

一个字符在书法、ASCII、粒子和几何轮廓之间变形。适合一句口号、版本揭示、语言、多模态与身份预热。

![Kinetic Glyph K3](examples/images/06-kinetic-glyph-k3.png)

### 7. Simulation Window / 模拟窗口

黑白证据外壳包围一个彩色模拟世界。适合游戏、空间计算、3D、交互原型和生成式产品演示。

![Simulation Window K3](examples/images/07-simulation-window-k3.png)

## 同一内容，不同家族

除了发布海报，同一个实用任务也可以由不同家族解释。下面两张都是 2026 年 8 月日历：

<p>
  <img src="examples/images/08-black-orbit-august-2026-calendar.png" alt="Black Orbit August 2026 Calendar" width="48%">
  <img src="examples/images/09-cosmic-index-august-2026-calendar.png" alt="Cosmic Index August 2026 Calendar" width="48%">
</p>

- 黑域轨道：把日历放进黑色空间与弹性圆膜系统。
- 宇宙索引：把日历做成一张干净的天体知识索引。

这些案例均由 Skill 的提示词规则生成，用于展示家族区分度，不是 Kimi 或 Moonshot AI 官方物料。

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

自动选择视觉家族：

```text
用 $kimi-inspired-poster 做一张关于“复杂问题，应该被看见”的 16:9 发布图。
```

指定视觉家族：

```text
用 $kimi-inspired-poster 的 black-orbit 做一张 AI 社区协作海报。
```

```text
用 pixel-moon 做一张标题为 BUILD THE UNKNOWN 的开发者招募海报。
```

```text
用 cosmic-index 做一张 2026 年 8 月日历，3:4。
```

只输出提示词：

```text
用 white-lab 把“人类正在校准 AI”做成海报，只给我最终 Prompt。
```

## 默认工作流

1. 从七个视觉家族中选择一个。
2. 选择一个兼容的空间构图配方。
3. 编译画幅、主体、文字、颜色、材质和禁止项。
4. 生成图片。
5. 按缩略图和全尺寸质量门槛检查，必要时修复一次。

更完整的规则见：

- [`SKILL.md`](SKILL.md)
- [`style-families.md`](references/style-families.md)
- [`style-dna.md`](references/style-dna.md)
- [`recipe-library.md`](references/recipe-library.md)
- [`quality-gate.md`](references/quality-gate.md)

## 项目结构

```text
kimi-inspired-poster/
├── SKILL.md
├── README.md
├── LICENSE
├── agents/
│   └── openai.yaml
├── examples/
│   ├── images/
│   └── test-briefs.md
└── references/
    ├── style-families.md
    ├── style-dna.md
    ├── recipe-library.md
    ├── quality-gate.md
    └── website-evidence.md
```

## 设计来源与边界

视觉语法来自对 Kimi K3 公开宣传片和官方页面的高层设计分析：

- [Kimi 全球大使计划](https://www.kimi.com/zh-cn/lp/kimi-ambassador)
- [Moonshot AI Careers](https://careers.kimi.com/)

Skill 的组织方式参考了以下公开项目的 Prompt compiler、variation engine 和 quality gate 思路，但没有继承它们的纸张或 zine 美学：

- [moonlin1213/muted-zine-poster-v01](https://github.com/moonlin1213/muted-zine-poster-v01)
- [LiamGvchi/gc-minimal-zine-poster](https://github.com/LiamGvchi/gc-minimal-zine-poster)

本项目：

- 不是 Moonshot AI 或 Kimi 官方产品；
- 不包含 Kimi/Moonshot Logo；
- 不复制官方宣传片画面、网页截图或专有品牌锁定字样；
- 所有示范图均为原创 AI 生成案例。

## License

MIT
