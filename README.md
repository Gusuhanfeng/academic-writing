<p align="center">
  <img src="docs/assets/cover.zh.svg" width="100%" alt="学术写作 · Academic Writing — 以证据为起点，让研究清晰抵达读者。" />
</p>

<p align="center">
  <strong>面向开题报告、学位论文与答辩演示的中文优先 AI 技能。</strong><br />
  从论证到文档，把研究问题、来源证据、作者修改与最终表达连在一起。
</p>

<p align="center">
  <a href="https://github.com/Gusuhanfeng/academic-writing/actions/workflows/validate.yml"><img src="https://github.com/Gusuhanfeng/academic-writing/actions/workflows/validate.yml/badge.svg" alt="自动检查状态" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-313A35?style=flat-square" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/language-中文优先-A34F3D?style=flat-square" alt="中文优先，支持英文与双语交付" />
</p>

<p align="center">
  <strong>中文</strong> · <a href="README.en.md">English</a><br />
  <a href="#quick-start">快速开始</a> · <a href="#use-cases">适用场景</a> · <a href="#workflow">工作方式</a> · <a href="#handbook">参考手册</a> · <a href="https://github.com/Gusuhanfeng/academic-writing/releases">版本下载</a>
</p>

---

## 写得清楚，也经得起追问

好的学术表达，不止是把句子润色得更流畅。它需要明确的问题、可定位的来源、恰当的结论强度，以及对作者真实修改的尊重。

**Academic Writing** 将这些要求整理为可供 Codex 与 Claude Code 使用的写作技能：先梳理论证，再处理表达；先确认来源，再组织引用；每次交付都说明做过哪些检查、还缺哪些证据。

这是一套开放的写作规范与本地辅助工具，不是自动代写服务，也不附带模型订阅、云端接口或文档渲染器。

<a name="use-cases"></a>

## 3.1 · 从实验记录到论文和答辩

[研究流程](references/zh/research-workflow.md)用同一条主张连接检索、对照实验和返修。[图表设计](references/zh/scientific-figures.md)按问题选图、筛选参考布局并核对最终尺寸。[编辑与评审](references/zh/editorial-review.md)分别处理论文、投影和讲稿。按需使用[本地工具与可运行示例](docs/tools.md)，无需另装七个项目。见[设计来源](docs/design.md)。

## 01 / 你正在写什么？

| 开题与论文 | 批注与修订 | 答辩与汇报 |
| :--- | :--- | :--- |
| 从研究问题组织章节，检查方法、证据与结论是否衔接。 | 以作者最新稿为基线，保留人工修改，追踪批注影响。 | 从讲述目标组织页面，检查图表、来源与投影可读性。 |
| **研究主线 → 章节论证** | **审核意见 → 一致性修订** | **研究证据 → 演示叙事** |

引文、公式与双语含义贯穿这些场景：核对题录与引用支撑，检查符号和单位，避免翻译把“可能相关”写成“导致”。

<a name="quick-start"></a>

## 02 / 从一份真实材料开始

<a name="templates"></a>

### 模板下载与默认用法

| 新建材料 | 下载与使用 |
| --- | --- |
| 开题报告 · Word | [开题报告模板（4 页）](templates/opening-report.docx)。在封面和正文填写课题内容，按示例插入图表、公式和引文，完成后更新目录。 |
| 中期报告 · Word | [中期报告模板（3 页）](templates/midterm-report.docx)。对照开题计划填写实际进展、已完成工作与结果、存在的问题及后续安排。 |
| 最终硕士论文 · Word | [专业学位论文模板（14 页）](templates/master-thesis.docx)。从中英文封面和摘要开始填写，按需扩展章节，更新目录。提交前按院系要求补齐正式声明及签署页。 |
| 学术研讨、开题、中期、最终答辩 · PPT | [可编辑研讨与答辩底稿（12 页）](templates/opening-defense.pptx)。按研究决定、整体方法、模型内部计算、案例来源与实际操作、结果、验证组织。按用途增删页面，并换入本次汇报的证据。 |

默认复制对应模板后编辑，保留原字体、字号和版式。Word 沿用段落、题注和三线表样式。PPT 按需复制页面，在预留位置换入获准使用的院校标识，按[演示工作流](references/zh/academic-presentation-workflow.md)更换示意结构和合成读数。修订已有稿件时从用户当前稿继续，采用用户明确指定的模板。

### 安装技能

选择你使用的客户端，将仓库克隆到个人技能目录。下面的命令可用于 PowerShell 或 Bash；已有同名目录时，先备份、比较，再决定如何更新。

<details open>
<summary><strong>Codex</strong></summary>

```sh
git clone https://github.com/Gusuhanfeng/academic-writing.git "$HOME/.agents/skills/academic-writing"
```

在新任务中使用 `$academic-writing`，或在请求中直接指定技能名称。

</details>

<details>
<summary><strong>Claude Code</strong></summary>

```sh
git clone https://github.com/Gusuhanfeng/academic-writing.git "$HOME/.claude/skills/academic-writing"
```

使用 `/academic-writing`，或在请求中直接指定技能名称。

</details>

也可以从[版本页](https://github.com/Gusuhanfeng/academic-writing/releases)下载源码，解压后将完整文件夹命名为 `academic-writing`，放入对应技能目录。项目级安装与发现规则参见 [Codex](https://learn.chatgpt.com/docs/build-skills) / [Claude Code](https://code.claude.com/docs/en/skills) 官方说明。安装不会替换当前任务已经加载的旧指令，建议在新任务中验证。

### 先做一次只读审查

附上报告，再发送：

```text
使用 academic-writing，只读审查这份开题报告。
检查研究主线、证据缺口、引文与公式，给出具体位置和修改建议。
先不要修改文件；无法核实的内容请单独列出。
```

<details>
<summary><strong>更多用法：批注修订 · 答辩 PPT · 双语摘要</strong></summary>

**修订带批注 Word**

```text
使用 academic-writing，修订这份带批注 Word。
以作者最新修改稿为准，保留带批注原稿。
根据已确认的审核意见生成新的清洁版本，并附简短修改说明。
未解决的作者决策请保留为待确认项。
```

**组织答辩演示**

```text
使用 academic-writing，把已核实的研究材料组织成 12 分钟中文答辩 PPT。
缺失结果保留为计划，不补造数据；保留现有讲稿备注。
说明证据来源，以及实际完成了哪些内容和视觉检查。
```

**核对双语摘要**

```text
使用 academic-writing，核对中英文摘要是否语义等价。
重点检查因果关系、数字、术语、否定和结论强度。
以作者指定的权威语言为准，不为了流畅而增强结论。
```

</details>

<a name="workflow"></a>

## 03 / 从来源到交付，保留判断依据

| 环节 | 关键问题 | 可核对的依据 |
| :--- | :--- | :--- |
| **界定任务** | 是起草、修订、翻译，还是只读审查？ | 作者确认稿、目标语言、模板与修改范围 |
| **组织证据** | 每条论断由什么支撑？ | 来源、定位、证据状态与未解决缺口 |
| **完成表达** | 文字、引文、图表与结论是否一致？ | 修改记录、引用对应、术语与跨章节检查 |
| **核验交付** | 实际检查到了哪里？ | 文件哈希、已审页数、渲染方式与剩余限制 |

> **作者修改优先，证据边界清楚。** 不用旧构建器覆盖新稿；不把题录检索写成全文通读；不把未完成的渲染或审查标记为通过。

局部修改使用聚焦检查，实质重写再展开完整流程。默认中文沟通，但交付语言与原稿的权威语言始终由用户和任务决定。

<a name="handbook"></a>

## 04 / 按需展开的参考手册

入口保持简洁，细节放入 **14 组中英文对应参考**。智能体只读取当前任务需要的部分。

| 写作与表达 | 学术要素 | 文档与交付 |
| :--- | :--- | :--- |
| [编辑与评审](references/zh/editorial-review.md) | [科研图表](references/zh/scientific-figures.md) | [研究流程](references/zh/research-workflow.md) |
| [交付模式](references/zh/deliverable-modes.md) | [引文、公式与图表](references/zh/citations-equations-figures.md) | [保守修订 Word](references/zh/reviewed-docx-revision.md) |
| [论证与表达质量](references/zh/quality-contract.md) | [文献获取与文献库](references/zh/literature-acquisition-and-library.md) | [文件组织与命名](references/zh/artifact-organization-and-naming.md) |
| [答辩演示工作流](references/zh/academic-presentation-workflow.md) | [研究范式、伦理与统计](references/zh/research-paradigms-ethics-statistics.md) | [审查与交付](references/zh/review-and-release.md) |
| [双语语义等价](references/zh/bilingual-equivalence.md) | — | [HIT 模板适配 · 按需](references/zh/hit-template-profile.md) |

技能入口：[中文 SKILL.md](SKILL.md) · [English guide](SKILL.en.md)

## 05 / 工具、验证与边界

### 文档属性清理

附带工具可为 DOCX / PPTX 生成属性清理副本：**不覆盖原稿，不删除正常图表和已有备注**。

```sh
python scripts/scrub_ooxml_metadata.py source.docx clean.docx
```

属性清理需 Python 3.10+ 标准库。绘图、缩略图、公式和 Office 预览依赖见工具说明。输出必须是新文件。它不清理正文身份、批注、修订、图片或嵌入数据，**不是完整脱敏器**。详见[工具说明](docs/tools.md)。

<details>
<summary><strong>开发者检查与行为评估</strong></summary>

```sh
python scripts/validate_skill.py .
python -m unittest discover -s tests -v
```

自动检查覆盖包结构、内部文件链接、双语参考配对、可疑发布内容，以及辅助工具的正常与失败场景；GitHub CI 在 Windows / Linux、Python 3.10 / 3.12 上运行。

这些检查不验证论文的科学正确性，也不等同于 Word / PPT 全页视觉验收。[行为评估场景](docs/evaluation.md)是待执行的评估规范，不冒充已通过的独立智能体审查。

</details>

四份模板供写作与排版参考。正式提交请以所在院系当前要求为准。来源与校标许可范围见[发布说明](NOTICE.md)。

---

<p align="center">
  <strong>以证据为起点，以清晰为交付。</strong><br />
  <sub>Evidence first. Clarity throughout.</sub>
</p>

<p align="center">
  <a href="CONTRIBUTING.md">参与贡献</a> · <a href="https://github.com/Gusuhanfeng/academic-writing/issues">反馈问题</a> · <a href="docs/release-notes.md">发布说明</a> · <a href="LICENSE">MIT License</a> · <a href="NOTICE.md">第三方资产边界</a>
</p>
