# Academic Writing · 学术写作

[中文](README.md) | **English**

A Chinese-first AI skill for academic proposals, theses and defense presentations. It connects the research argument, verified evidence, author edits and document layout, with English and bilingual delivery support.

This repository contains portable instructions and local helpers, not a hosted paper-writing service, model subscription or cloud API.

## Capabilities

- Draft and restructure from research questions and evidence before polishing prose.
- Revise reviewed Word files while preserving author edits and tracing dependent corrections.
- Organize defense slides for oral presentation and inspect editable visuals, citations and readability.
- Distinguish metadata verification from full-text reading; check citation support, equations, units and numbering.
- Compare bilingual terminology, numbers, negation, causation and claim strength.
- Report actual validation coverage and label drafts when rendering or review is incomplete.

## Installation

Clone into a new directory:

```sh
git clone https://github.com/Gusuhanfeng/academic-writing.git
```

Place the repository folder, named `academic-writing`, in your client's skill directory. Keep at least `SKILL.md`, `SKILL.en.md`, `references/`, `scripts/`, `docs/` and `agents/`. Back up and compare an existing same-name installation before updating; do not mix old resources into it.

| Client | Common personal location | Common project location |
| --- | --- | --- |
| Codex | `~/.agents/skills/academic-writing/` | `.agents/skills/academic-writing/` |
| Claude Code | `~/.claude/skills/academic-writing/` | `.claude/skills/academic-writing/` |

Follow your client's current discovery rules: see the official [Codex skill guide](https://learn.chatgpt.com/docs/build-skills) and [Claude Code skill guide](https://code.claude.com/docs/en/skills). If automatic discovery is unavailable, instruct the agent to read this repository's entire `SKILL.md` and follow its relative reference links. Validate in a new task; installation does not replace skill instructions already loaded into a conversation.

## Examples

```text
Use $academic-writing to review this proposal without editing files. Check argument coherence, evidence gaps, citations and equations.
```

```text
Use $academic-writing to revise this commented Word document from the latest author edits. Preserve the reviewed original and produce a new clean copy with a concise change report.
```

```text
Use $academic-writing to turn verified material into a 12-minute Chinese defense deck. Keep missing results as plans, never invented data, and preserve existing speaker notes.
```

```text
Use $academic-writing to compare the Chinese and English abstracts for semantic equivalence, especially causation, numbers, terms and claim strength.
```

In Claude Code, invoke `/academic-writing` or name the skill in your request. Instructions require no Python packages. The helper and tests need Python 3.10+; document creation and rendering depend on the host environment. No renderer is bundled.

## Structure and validation

- [SKILL.md](SKILL.md): Chinese-first entry and routing table.
- [SKILL.en.md](SKILL.en.md): English guide.
- `references/zh/` and `references/`: 11 paired topic guides.
- [Tools](docs/tools.en.md): create properties-cleaned copies, not fully anonymized documents.
- [Evaluation scenarios](docs/evaluation.md): six cases for human or independent-agent evaluation.
- [Contributing](CONTRIBUTING.md): bilingual maintenance, tests and privacy.

```sh
python scripts/validate_skill.py .
python -m unittest discover -s tests -v
```

Checks cover structure, local file links, reference-language pairing, suspicious publication content and helper success/failure behavior. They do not establish scientific correctness or replace visual inspection of every document page or slide.

## Templates and publication scope

Users supply institutional templates. The optional HIT profile is neither institutional endorsement nor a statement of current official requirements. This public package excludes source Word/PPT files, logos, full papers, private materials, internal runtimes and legacy converters tied to fixed paragraph indices or a specific private slide deck.

Chinese is the default conversation language; the requested artifact language and authoritative source still control the output. See [release notes](docs/release-notes.md) for the publication scope and changes from the local version.

Released under the [MIT License](LICENSE); see [NOTICE.md](NOTICE.md) for third-party asset boundaries.
