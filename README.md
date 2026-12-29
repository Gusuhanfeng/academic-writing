<p align="center">
  <img src="docs/assets/editorial-ivory.zh.svg" width="100%" alt="学术写作 · Academic Writing" />
</p>

<p align="center">
  <strong>中文</strong> · <a href="README.en.md">English</a>　 /　 <a href="#workflow">效果预览</a>　 <a href="#quick-start">安装</a>　 <a href="#templates">模板</a>　 <a href="docs/tools.md">工具</a>　 <a href="https://github.com/Gusuhanfeng/academic-writing/releases">版本下载</a>
</p>

**Academic Writing** 是一套面向 Codex 和 Claude Code 的中英文学术写作技能。可以从一份开题提纲、一张实验表或导师批注过的 Word 开始，也可以直接接手正在修改的论文和答辩稿。

[![双语改稿示例：保留观察到的关联，删去因果推断](docs/assets/manuscript-review.zh.svg)](references/zh/editorial-review.md)
<a name="use-cases"></a>

## 你现在写到哪一步了？

| 手头的材料 | 可以交给它的工作 |
| :--- | :--- |
| **研究想法与文献** | 按研究问题归纳文献分歧，找出反例，把待验证的假设写成有对照的实验计划。 |
| **实验记录与图表** | 核对样本、单位和统计口径，选择能看清组间差异或个体变化的图形，检查缩放后的可读性。 |
| **Word 或 LaTeX 稿件** | 对照原文核查引文，整理公式和符号，找出方法、结果与结论之间缺失的论据。 |
| **导师批注与审稿意见** | 从最新稿逐条修订，保留手工修改，标出正文改动的位置，起草审稿回复。 |
| **中英文摘要** | 逐句比对术语、否定、因果关系和结论强度，避免译文改变原意。 |
| **答辩 PPT 与讲稿** | 按听众和时长取舍内容，把方法和结果放在对应图旁，为关键结论准备追问与回答。 |

<a name="quick-start"></a>

## 安装与使用

**Codex**

```sh
git clone https://github.com/Gusuhanfeng/academic-writing.git "$HOME/.agents/skills/academic-writing"
```

<details>
<summary><strong>Claude Code</strong></summary>

```sh
git clone https://github.com/Gusuhanfeng/academic-writing.git "$HOME/.claude/skills/academic-writing"
```

</details>

首次安装时按客户端选择一条命令。已有同名目录时，先备份本地修改。新开对话，附上材料，用 `$academic-writing`（Codex）或 `/academic-writing`（Claude Code）指定技能。

<a name="workflow"></a>

## 使用示例与成品预览

**按批注修改论文**

> 使用 academic-writing，以我刚上传的 Word 为准。保留我重写的讨论部分，逐条处理导师批注。原稿留档，另存清稿，把需要我判断的意见单独列出来。

**把实验结果画成论文图**

> 这张表记录了同一批样本在不同条件下的表现。我想看哪些样本变化最大。请比较几种画法，保留样本之间的配对关系，按论文栏宽检查图例和坐标轴，附上绘图脚本。

[![组内分布、配对变化与累积分布示意](docs/assets/figure-studies.zh.svg)](references/zh/scientific-figures.md)
**准备答辩**

> 听众第一次接触这个课题。请从论文里选一个真实案例，讲清原方法在哪里出错、我们改了什么、如何验证改动有效。沿用我的答辩模板，讲稿写进备注。

<details>
<summary><strong>实验结果更新后，怎样同步论文、图表和讲稿？</strong></summary>

把新实验表、绘图脚本和当前稿放在一起，指出哪份记录为准。先定位受影响的结论，再更新图表、题注、摘要和演示文稿。最后对照旧稿，检查哪些内容随结果改变，哪些仍需补做实验。

[跨稿核对工具](docs/tools.md)可以按配置复算指标并检查指定文本。[修订指南](references/zh/reviewed-docx-revision.md)说明如何保留作者修改和批注原件。

</details>

[![答辩底稿实页：检索流程与词项权重](docs/assets/seminar-preview.png)](templates/opening-defense.pptx)
<a name="templates"></a>

## 高校模板与通用演示底稿

仓库收录的 **[哈尔滨工业大学（HIT）模板](references/zh/hit-template-profile.md)** 可用作开题、中期和硕士论文的排版参考。答辩底稿采用通用院校占位符，可换用其他学校的标识和版式。

[![硕士论文模板实页：封面、目录和方法章节](docs/assets/thesis-preview.png)](templates/master-thesis.docx)
| 模板 | 适合从哪里开始 |
| :--- | :--- |
| [开题报告 · Word](templates/opening-report.docx) | 整理研究问题、已有工作的局限和拟采用的方法。 |
| [中期报告 · Word](templates/midterm-report.docx) | 对照开题计划，说明已完成的实验、遇到的问题与后续安排。 |
| [硕士论文 · Word](templates/master-thesis.docx) | 沿用双语摘要、标题层级、题注和三线表样式。 |
| [研讨与答辩 · PowerPoint](templates/opening-defense.pptx) | 挑选适合讲解方法、案例和验证结果的页面，替换示意图与示例内容。 |

新建文档时复制模板，已有稿件沿用原版式。学校有指定模板时，优先使用学校版本。校标和声明页的使用范围见[模板说明](NOTICE.md)。

<a name="handbook"></a>

## 参考手册与工具

- **研究与写作**　[研究设计](references/zh/research-workflow.md) · [文献整理](references/zh/literature-acquisition-and-library.md) · [编辑与评审](references/zh/editorial-review.md) · [双语校对](references/zh/bilingual-equivalence.md)
- **图表与演示**　[科研绘图](references/zh/scientific-figures.md) · [引文与公式](references/zh/citations-equations-figures.md) · [演示设计](references/zh/academic-presentation-workflow.md)
- **本地工具**　[安装依赖与运行示例](docs/tools.md) · [交付检查](references/zh/review-and-release.md) · [完整技能入口](SKILL.md)

---

[参与贡献](CONTRIBUTING.md) · [反馈问题](https://github.com/Gusuhanfeng/academic-writing/issues) · [检查状态](https://github.com/Gusuhanfeng/academic-writing/actions/workflows/validate.yml) · [MIT](LICENSE) · [许可说明](NOTICE.md)
