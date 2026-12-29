<p align="center">
  <img src="docs/assets/cover.en.svg" width="100%" alt="Academic Writing · From lab notes to a thesis defense" />
</p>

<p align="center">
  <a href="README.md">中文</a> · <strong>English</strong>　 /　 <a href="#quick-start">Install</a>　 <a href="#templates">Templates</a>　 <a href="docs/tools.en.md">Tools</a>　 <a href="https://github.com/Gusuhanfeng/academic-writing/releases">Releases</a>
</p>

**Academic Writing** helps Codex and Claude Code check results, plot data, revise annotated drafts and prepare defense slides in Chinese or English.

<a name="use-cases"></a>

## Did accuracy improve by 2.4%?

In the [sample data](examples/research/results.csv), validation accuracy rose from 72.1% to 74.5%. That’s a relative increase of **3.3%**. The manuscript reports the absolute difference.

> Validation accuracy rose by 2.4 percentage points from A to B.

Check the difference in both the [English manuscript](examples/research/results.tex) and [Chinese talk](examples/research/talk.md) against the same synthetic data.

<details>
<summary>Run this example from the repository root with Python 3.10+</summary>

```sh
python scripts/research_check.py verify examples/research/check.json
```

</details>

<a name="quick-start"></a>

## Quick start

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

Choose one command for a fresh install. Back up local edits before updating. Attach your files in a new chat and try this prompt.

```text
Use academic-writing to check my paper and slides against the results table.
Locate each discrepancy, distinguish percentages from percentage points, and preserve my edits.
```

<a name="templates"></a>

## Editable templates

[Proposal](templates/opening-report.docx) · [Progress report](templates/midterm-report.docx) · [Master’s thesis](templates/master-thesis.docx) · [Seminar and defense slides](templates/opening-defense.pptx)

Start with a template copy or revise your current draft. Replace sample data, logos and declarations to meet your institution’s requirements.

<a name="workflow"></a>
<a name="handbook"></a>

## Guides

[Research design](references/research-workflow.md) · [Literature](references/literature-acquisition-and-library.md) · [Figures](references/scientific-figures.md) · [Word revisions](references/reviewed-docx-revision.md) · [Translation](references/bilingual-equivalence.md) · [Slides](references/academic-presentation-workflow.md) · [Full guide](SKILL.en.md)

---

[Contribute](CONTRIBUTING.md) · [Issues](https://github.com/Gusuhanfeng/academic-writing/issues) · [CI](https://github.com/Gusuhanfeng/academic-writing/actions/workflows/validate.yml) · [MIT](LICENSE) · [Notices](NOTICE.md)
