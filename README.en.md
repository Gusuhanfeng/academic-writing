<p align="center">
  <img src="docs/assets/editorial-ivory.en.svg" width="100%" alt="Academic Writing" />
</p>

<p align="center">
  <a href="README.md">中文</a> · <strong>English</strong>　 /　 <a href="#workflow">Gallery</a>　 <a href="#quick-start">Install</a>　 <a href="#templates">Templates</a>　 <a href="docs/tools.en.md">Tools</a>　 <a href="https://github.com/Gusuhanfeng/academic-writing/releases">Releases</a>
</p>

**Academic Writing** is a bilingual research skill for Codex and Claude Code. Start with a question, a spreadsheet or a supervisor’s comments, or pick up an existing manuscript and slide deck where you left off.

[![Editing an observational claim in Chinese and English](docs/assets/manuscript-review.en.svg)](references/editorial-review.md)
<a name="use-cases"></a>

## What are you working on?

| Your material | What the skill helps you do |
| :--- | :--- |
| **A question and a reading list** | Group disagreements by research question, look for counterexamples and design a controlled comparison. |
| **Experimental records** | Check samples, units and denominators. Choose a plot that shows group differences or individual changes and review it at publication size. |
| **A Word or LaTeX draft** | Trace citations to source passages, reconcile notation and flag conclusions that need more evidence. |
| **Comments and peer reviews** | Revise the latest draft, preserve manual edits and connect each response to a change in the manuscript. |
| **Chinese and English abstracts** | Check terminology, negation, causal language and the strength of each claim across languages. |
| **Slides and speaker notes** | Select evidence for the audience and time available, explain figures in context and prepare for questions. |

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

Choose the command for your client. Back up any existing local edits first. Start a new chat, attach your files and invoke `$academic-writing` in Codex or `/academic-writing` in Claude Code.

<a name="workflow"></a>

## Examples and previews

**Revise an annotated manuscript**

> Work from the Word file I just uploaded. Preserve my rewritten discussion and address each supervisor comment. Keep the original, save a clean copy and list the decisions that still need my input.

**Make a paper figure**

> The same samples were measured under different conditions. I want to see which samples changed most. Compare plot designs that keep the observations paired. Check the legend and axes at column width and include the plotting script.

[![Strip, paired and cumulative distribution plots](docs/assets/figure-studies.en.svg)](references/scientific-figures.md)
**Prepare a defense**

> My audience is new to the topic. Use a real case from the paper to explain where the previous method failed, what we changed and how we tested it. Use my slide template and put the script in speaker notes.

<details>
<summary><strong>How do I keep figures, text and slides in sync after a new experiment?</strong></summary>

Provide the updated records, plotting script and current drafts. Identify the authoritative file. Trace affected claims through figures, captions, abstracts and slides. Compare the revision with the earlier draft to separate changed findings from questions that still need testing.

The [local checker](docs/tools.en.md) can recalculate configured metrics and check selected passages. The [Word revision guide](references/reviewed-docx-revision.md) covers manual edits and annotated originals.

</details>

[![Editable slides showing retrieval and term weighting](docs/assets/seminar-preview.png)](templates/opening-defense.pptx)
<a name="templates"></a>

## University templates and presentation starter

The [Harbin Institute of Technology profile](references/hit-template-profile.md) covers proposal, progress and thesis formats. The editable slides use generic placeholders for institutional branding.

[![Thesis template showing cover, contents and methods](docs/assets/thesis-preview.png)](templates/master-thesis.docx)
| Template | Starting point |
| :--- | :--- |
| [Proposal · Word](templates/opening-report.docx) | Frame the research question, gaps in earlier studies and the proposed method. |
| [Progress report · Word](templates/midterm-report.docx) | Compare completed experiments, obstacles and next steps with the proposal. |
| [Master’s thesis · Word](templates/master-thesis.docx) | Reuse bilingual abstracts, heading levels, captions and table styles. |
| [Seminar and defense · PowerPoint](templates/opening-defense.pptx) | Choose layouts for methods, cases and validation. Replace illustrative content with your own findings. |

Copy a template for a new project or preserve the layout of your existing draft. Use your institution’s required format when provided. See [template notices](NOTICE.md) for logos and declarations.

<a name="handbook"></a>

## Guides and tools

- **Research and writing** · [Study design](references/research-workflow.md) · [Literature](references/literature-acquisition-and-library.md) · [Editing and review](references/editorial-review.md) · [Translation](references/bilingual-equivalence.md)
- **Visuals and talks** · [Figures](references/scientific-figures.md) · [Citations and equations](references/citations-equations-figures.md) · [Presentations](references/academic-presentation-workflow.md)
- **Local tools** · [Dependencies and examples](docs/tools.en.md) · [Delivery checks](references/review-and-release.md) · [Full skill guide](SKILL.en.md)

---

[Contribute](CONTRIBUTING.md) · [Issues](https://github.com/Gusuhanfeng/academic-writing/issues) · [CI](https://github.com/Gusuhanfeng/academic-writing/actions/workflows/validate.yml) · [MIT](LICENSE) · [Notices](NOTICE.md)
