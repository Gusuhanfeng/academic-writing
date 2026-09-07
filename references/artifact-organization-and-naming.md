# Artifact Organization and Naming

Use this guide when an academic writing task includes folder design, file naming, review archives, reference libraries, figures, QA records, or reproducible generation files.

## Design principles

- Preserve a mature project structure unless the user requests reorganization or the existing structure prevents a clear current/archive distinction.
- Use relative paths in tracked instructions, manifests, and QA. Personal absolute paths may be used transiently to access user-authorized files but must not be copied into portable skill resources or formal records.
- Give each folder one responsibility and each current deliverable one canonical file. Avoid silent duplicates in several output folders.
- Prefer stable numeric ordering, short descriptive names, and the document language selected by the user. Do not force English folder names into a Chinese project or vice versa.
- Keep original source files, editable assets, generated deliverables, review archives, and QA evidence distinct.
- Reorganization does not authorize deletion. Inspect untracked and user-created files, preserve mappings, and prefer recoverable retirement.

## Portable academic project layout

Adapt rather than copy this example. Omit folders the task does not need:

```text
academic-deliverable/
|-- 01_current/             one current clean deliverable per type
|-- 02_review_archive/      commented or superseded review copies
|-- 03_source/              manuscript source and reproducible inputs
|-- 04_figures/             editable figure sources and rendered assets
|-- 05_references/
|   |-- 01_active/          selected canonical literature
|   `-- 02_retired/         recoverable replaced or excluded items
|-- 06_qa/                  validation receipts, manifests, and review records
|-- 07_tools/               deterministic builders and validators
`-- 08_exports/             explicitly requested derivative formats
```

Do not create an export folder or derivative format merely because it appears in the example. If PDF is not authorized, do not create a PDF export.

## Naming roles

Choose one convention for the task and document it in a manifest. Useful role patterns include:

- current formal document: `N.Title.ext`;
- review archive: `N.TitleRk.ext`;
- current defense deck: `N.Title.pptx`;
- retained presentation template: `N.Template-role.pptx`;
- source manuscript: `title-source.ext` or a stable user-approved name;
- canonical literature: `N.Short-title.ext`, aligned only after citation order stabilizes;
- figure asset: `figure-N-short-name-vK.ext`;
- table data: `table-N-short-name-vK.ext`;
- QA receipt: `document-short-name_qa_vK.md`;
- registry or manifest: `document-short-name_registry_vK.json`.

Here `N` is an ordered document or citation number, `Rk` is a review round, and `vK` is the version of a reproducible support artifact. Do not mix these meanings.

Avoid names such as `final-final`, `new`, `latest2`, `use-this`, or bare dates as the only identity. Do not place status only inside a file where it cannot be seen from the directory listing. Keep names short enough for common filesystem and Office limits, and avoid reserved names, control characters, trailing spaces, and ambiguous punctuation.

## Current, archive, and source-of-truth rules

- A current-version folder should contain only the file or files that users are expected to open now, plus explicitly requested review archives when the user wants them together.
- When review archives share the current folder, only one deliverable of each type may omit the review marker.
- Preserve review comments in the archive; handle revisions and resolved comments in the clean copy according to author decisions. Deleting revision XML is not accepting or rejecting changes.
- The latest author-approved file controls content. Synchronize accepted manual edits before regenerating from a source or builder; when no builder exists, directly revising a copy of the approved file is valid.
- Record hashes and source-to-output relationships so a polished DOCX cannot drift from its source unnoticed.

## Figures, references, and support files

- Store editable figure sources beside rendered figure assets or in clear subfolders; use the same figure number and short name across formats.
- Keep active literature separate from retired literature and placeholders. A placeholder uses the selected citation number but must remain visibly Markdown, never disguised as a full-text file.
- Keep QA render images temporary unless the user asks to retain them. Do not clutter the current-version folder with page PNGs, temporary Office files, lock files, or conversion intermediates.
- Builders and validators should accept configured input and output paths rather than embedding one user's machine paths.
- Keep a presentation's source images, figure-source register, editable diagram assets, builder, and final PPTX traceable without copying temporary renders into the current folder.

## Bilingual maintenance

- Keep English and Chinese skill references semantically equivalent, not mechanically word-for-word.
- Preserve filenames, symbols, version markers, hashes, and status codes exactly across language versions.
- Translate descriptive folder labels only when the project language requires it. Do not translate proper names, identifiers, DOI values, or required official filenames.
- When one language version changes a required invariant, update and validate the other in the same change.

## Reorganization checklist

Before moving or renaming files:

1. inventory only the in-scope folders and identify user or untracked material;
2. determine the canonical current file, review archives, reproducible source, and active literature;
3. propose or apply a collision-safe mapping;
4. update internal links, builders, manifests, citations, and figure references;
5. validate outputs before retiring old locations;
6. record what moved, what remained, and how retired material can be recovered;
7. confirm that current folders contain no ambiguous duplicate formal versions.
