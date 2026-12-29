<p align="center">
  <img src="docs/assets/cover.zh.svg" width="100%" alt="学术写作 · 从实验记录到论文与答辩" />
</p>

<p align="center">
  <strong>中文</strong> · <a href="README.en.md">English</a>　 /　 <a href="#quick-start">安装</a>　 <a href="#templates">模板</a>　 <a href="docs/tools.md">工具</a>　 <a href="https://github.com/Gusuhanfeng/academic-writing/releases">版本下载</a>
</p>

**Academic Writing** 支持在 Codex 和 Claude Code 中撰写中英文论文。你可以用它核对实验数字、绘制科研图表、按批注改稿，或把论文整理成答辩 PPT。

<a name="use-cases"></a>

## 准确率提高了 2.4% 吗？

[示例数据](examples/research/results.csv)里，方案 A 的验证集准确率为 72.1%，方案 B 为 74.5%。相对增幅约为 **3.3%**。写进论文时，可以直接报告两者的差值。

> 与方案 A 相比，方案 B 的验证集准确率提高了 2.4 个百分点。

用同一份模拟数据核对[英文论文](examples/research/results.tex)和[中文讲稿](examples/research/talk.md)中的差值。

<details>
<summary>运行示例（仓库根目录，Python 3.10+）</summary>

```sh
python scripts/research_check.py verify examples/research/check.json
```

</details>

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

首次安装选一条命令。已有同名目录时，先备份本地修改。新开对话，附上材料，试试这样写。

```text
使用 academic-writing，对照实验表检查论文和答辩 PPT。
逐处列出数字不一致的位置，区分百分比和百分点，保留我的手工修改。
```

<a name="templates"></a>

## 可编辑模板

[开题报告](templates/opening-report.docx)　·　[中期报告](templates/midterm-report.docx)　·　[硕士论文](templates/master-thesis.docx)　·　[研讨与答辩 PPT](templates/opening-defense.pptx)

新建时复制模板，修订时沿用当前稿。提交前按院系要求替换示例数据、校标和声明页。

<a name="workflow"></a>
<a name="handbook"></a>

## 按任务查阅

[研究设计](references/zh/research-workflow.md) · [文献与引文](references/zh/literature-acquisition-and-library.md) · [科研绘图](references/zh/scientific-figures.md) · [批注修订](references/zh/reviewed-docx-revision.md) · [双语校对](references/zh/bilingual-equivalence.md) · [答辩演示](references/zh/academic-presentation-workflow.md) · [完整手册](SKILL.md)

---

[参与贡献](CONTRIBUTING.md) · [反馈问题](https://github.com/Gusuhanfeng/academic-writing/issues) · [检查状态](https://github.com/Gusuhanfeng/academic-writing/actions/workflows/validate.yml) · [MIT](LICENSE) · [许可说明](NOTICE.md)
