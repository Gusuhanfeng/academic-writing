<p align="center">
  <img src="docs/assets/cover.en.svg" width="100%" alt="Academic Writing — Evidence first. Clarity throughout." />
</p>

<p align="center">
  <strong>A Chinese-first AI skill for proposals, theses and defense presentations.</strong><br />
  Connect research questions, source evidence, author edits and the final document.
</p>

<p align="center">
  <a href="https://github.com/Gusuhanfeng/academic-writing/actions/workflows/validate.yml"><img src="https://github.com/Gusuhanfeng/academic-writing/actions/workflows/validate.yml/badge.svg" alt="Automated validation status" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-313A35?style=flat-square" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/language-Chinese_first-A34F3D?style=flat-square" alt="Chinese-first, with English and bilingual support" />
</p>

<p align="center">
  <a href="README.md">中文</a> · <strong>English</strong><br />
  <a href="#quick-start">Quick start</a> · <a href="#use-cases">Use cases</a> · <a href="#workflow">Workflow</a> · <a href="#handbook">Handbook</a> · <a href="https://github.com/Gusuhanfeng/academic-writing/releases">Releases</a>
</p>

---

## Clear writing. A traceable argument.

Strong academic writing needs more than fluent sentences. It needs a precise question, locatable sources, proportionate claims and respect for the author's actual revisions.

**Academic Writing** turns these requirements into a skill for Codex and Claude Code: organize the argument before polishing prose, verify sources before building citations, and state what was checked and what evidence is still missing.

This is an open set of writing instructions and local helpers, not an automated ghostwriting service. No model subscription, cloud API or document renderer is included.

<a name="use-cases"></a>

## 3.1 · From runs to papers and talks

Follow a claim through [research and revision](references/research-workflow.md), [figure design](references/scientific-figures.md) and [genre editing](references/editorial-review.md). Try the [offline checks and example](docs/tools.en.md). The [seven design references](docs/design.md) are optional reading.

## 01 / What are you working on?

| Proposals & theses | Comments & revisions | Defenses & presentations |
| :--- | :--- | :--- |
| Build chapters around the research question; connect methods, evidence and conclusions. | Start from the latest author-approved draft, preserve edits and trace reviewer feedback. | Organize slides for the talk; inspect visuals, sources and projection readability. |
| **Research question → Argument** | **Review comments → Consistent revision** | **Research evidence → Presentation narrative** |

Citations, equations and bilingual meaning run through all three: verify references and their support for claims, inspect symbols and units, and prevent “possibly associated” from becoming “causes” in translation.

<a name="quick-start"></a>

## 02 / Start with a real source document

### Install the skill

Choose your client and clone into its personal skill directory. These commands work in PowerShell or Bash. If a same-name directory exists, back it up and compare before updating.

<details open>
<summary><strong>Codex</strong></summary>

```sh
git clone https://github.com/Gusuhanfeng/academic-writing.git "$HOME/.agents/skills/academic-writing"
```

Use `$academic-writing` in a new task, or name the skill in your request.

</details>

<details>
<summary><strong>Claude Code</strong></summary>

```sh
git clone https://github.com/Gusuhanfeng/academic-writing.git "$HOME/.claude/skills/academic-writing"
```

Use `/academic-writing`, or name the skill in your request.

</details>

Alternatively, download source from [Releases](https://github.com/Gusuhanfeng/academic-writing/releases), extract the complete folder, name it `academic-writing` and place it in the appropriate skill directory. For project-level installation and discovery, see the official [Codex](https://learn.chatgpt.com/docs/build-skills) / [Claude Code](https://code.claude.com/docs/en/skills) guides. Validate in a new task: installation does not replace instructions already loaded into the current one.

### Begin with a read-only review

Attach your document and send:

```text
Use academic-writing to review this proposal without editing files.
Check the research argument, evidence gaps, citations and equations.
Give specific locations and recommendations, and list anything you cannot verify.
```

<details>
<summary><strong>More examples: reviewed Word · defense slides · bilingual abstracts</strong></summary>

**Revise a commented Word document**

```text
Use academic-writing to revise this commented Word document.
Start from the latest author-edited draft and preserve the reviewed original.
Apply confirmed reviewer decisions to a new clean copy with a concise change report.
Keep unresolved author decisions visible as outstanding items.
```

**Organize a defense presentation**

```text
Use academic-writing to turn verified research material into a 12-minute Chinese defense deck.
Keep missing results as plans, never invented data, and preserve existing speaker notes.
Identify evidence sources and report the content and visual checks actually performed.
```

**Compare bilingual abstracts**

```text
Use academic-writing to compare the Chinese and English abstracts for semantic equivalence.
Focus on causation, numbers, terminology, negation and claim strength.
Follow the author's designated authoritative language; do not strengthen claims for fluency.
```

</details>

<a name="workflow"></a>

## 03 / Keep the reasoning visible

| Step | Key question | What can be checked |
| :--- | :--- | :--- |
| **Define the task** | Draft, revise, translate or review only? | Approved draft, target language, template and edit scope |
| **Organize evidence** | What supports each claim? | Source, locator, evidence status and unresolved gaps |
| **Shape the document** | Are prose, citations, visuals and conclusions consistent? | Change records, citation mapping and terminology checks |
| **Verify delivery** | What was actually inspected? | File hash, reviewed page count, renderer and remaining limits |

> **Respect author edits. Keep evidence boundaries explicit.** Do not overwrite a current draft with a stale builder, call metadata lookup a full-text reading, or mark unperformed rendering or review as passed.

Use focused checks for local edits and a broader workflow for substantive rewriting. Conversation defaults to Chinese, while the artifact language and authoritative source remain determined by the user and task.

<a name="handbook"></a>

## 04 / A handbook that opens as needed

A concise entry point routes to **14 paired Chinese–English references**. The agent reads only the guides relevant to the task.

| Writing & expression | Scholarly elements | Documents & delivery |
| :--- | :--- | :--- |
| [Editing](references/editorial-review.md) | [Figures](references/scientific-figures.md) | [Research](references/research-workflow.md) |
| [Deliverable modes](references/deliverable-modes.md) | [Citations, equations & figures](references/citations-equations-figures.md) | [Conservative Word revision](references/reviewed-docx-revision.md) |
| [Argument & writing quality](references/quality-contract.md) | [Literature acquisition & libraries](references/literature-acquisition-and-library.md) | [Organization & naming](references/artifact-organization-and-naming.md) |
| [Defense presentation workflow](references/academic-presentation-workflow.md) | [Research, ethics & statistics](references/research-paradigms-ethics-statistics.md) | [Review & delivery](references/review-and-release.md) |
| [Bilingual equivalence](references/bilingual-equivalence.md) | — | [HIT template profile · optional](references/hit-template-profile.md) |

Entry points: [Chinese SKILL.md](SKILL.md) · [English guide](SKILL.en.md)

## 05 / Tools, validation & boundaries

### Document property cleaning

The included helper creates properties-cleaned DOCX / PPTX copies: **no source overwrites, no removal of normal charts or existing notes**.

```sh
python scripts/scrub_ooxml_metadata.py source.docx clean.docx
```

Metadata cleanup uses the Python 3.10+ standard library. See the tool guide for optional dependencies. Output must be a new file. Body identities, comments, revisions, images and embedded data remain: **this is not a complete anonymizer**. See the [tool guide](docs/tools.en.md).

<details>
<summary><strong>Developer checks & behavioral evaluation</strong></summary>

```sh
python scripts/validate_skill.py .
python -m unittest discover -s tests -v
```

Automated checks cover package structure, local file links, reference-language pairing, suspicious publication content and helper success/failure behavior. GitHub CI runs on Windows / Linux with Python 3.10 / 3.12.

These checks do not establish scientific correctness or replace every-page Word / PowerPoint visual review. [Behavioral scenarios](docs/evaluation.md) are evaluation specifications, not claims of completed independent-agent assessment.

</details>

For new Word documents, copy the [proposal](templates/opening-report.docx), [midterm report](templates/midterm-report.docx) or [professional master’s thesis](templates/master-thesis.docx) template. For research discussions and defenses, copy the [12-slide editable presentation](templates/opening-defense.pptx). It moves from a research decision and overall method to model internals, case provenance and the author’s actions, results, and validation. Select relevant layouts, replace illustrative structures and synthetic readings with your own material, and insert an approved institution mark. For revisions, start with the author’s current draft. An explicitly requested template takes precedence. Check current departmental requirements before submission. See the [presentation workflow](references/academic-presentation-workflow.md) and [publication notice](NOTICE.md).

---

<p align="center">
  <strong>Evidence first. Clarity throughout.</strong><br />
  <sub>以证据为起点，以清晰为交付。</sub>
</p>

<p align="center">
  <a href="CONTRIBUTING.md">Contribute</a> · <a href="https://github.com/Gusuhanfeng/academic-writing/issues">Report an issue</a> · <a href="docs/release-notes.md">Release notes</a> · <a href="LICENSE">MIT License</a> · <a href="NOTICE.md">Third-party boundaries</a>
</p>
