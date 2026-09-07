# Reviewed DOCX Revision

Use this guide when an academic Word document contains author edits, reviewer comments, tracked changes, or a requested formal/review archive naming scheme.

## Establish the revision baseline

1. Identify the current author-edited DOCX, the last reproducible source or builder, the controlling template, and any prior review archives.
2. Hash the current DOCX before changing it. Extract comments, tracked changes, paragraph text, captions, tables, and document properties. Render only the pages needed for a read-only triage.
3. If a reproducible source exists, compare it against the author-edited DOCX. Classify differences as:
   - accepted author edits to preserve;
   - reviewer-comment anchors and requested changes;
   - builder drift or unintended formatting changes;
   - unresolved conflicts that require author judgment.
4. If the user asks only for analysis, report the classification and proposed handling without editing, renaming, stripping comments, or generating a new DOCX.

The author-edited current document outranks an older generated copy for intentional local changes. Integrate accepted changes back into the reproducible source before rebuilding. Do not restore deleted wording merely because it still exists in the builder.

If no source or builder exists, conservatively revise a copy of the latest approved file and record changes. Do not require a new build system merely to make a revision.

## Resolve comments without losing author edits

- Preserve the exact text or formatting the author changed unless a reviewer comment directly conflicts with it or the author authorizes replacement.
- Treat a substantive comment as a consistency requirement, not a one-sentence patch. Search headings, definitions, research questions, methods, equations, tables, figures, captions, conclusions, and appendices for dependent wording.
- Build a compact comment-to-change matrix containing the anchor, reviewer intent, proposed resolution, dependent locations, evidence needed, and final status.
- When a comment changes a technical relationship, verify it against the cited method and available full text before propagating it. Do not turn a project-specific correction into a universal disciplinary rule.
- Delete defensive or administrative meta-prose when it does not change interpretation. Retain limitations that materially affect validity, scope, reproducibility, safety, or decision authority, and state them once in the most relevant section.
- Prefer direct, shorter academic prose. A concision pass must not remove definitions, variables, evidence boundaries, source attribution, or necessary qualifications.

## Figures and tables

- When a reviewer requests the original published figure and reuse is authorized, use a high-resolution crop from the verified source. Do not recreate published quantitative data merely to obtain a cleaner-looking image.
- Use deterministic redrawing for conceptual diagrams only when it preserves meaning and does not imply nonexistent data. Never use a generative image as scientific evidence.
- Keep visible source attribution in the caption or an adjacent source note. A shorter caption must remain grammatical and self-contained.
- For black-and-white flowcharts, use white boxes, black outlines, and visible arrowheads. Route connector segments horizontally or vertically when requested; keep feedback loops outside nodes and do not hide connectors behind fills.
- Validate academic three-line tables structurally: top rule, header separator, bottom rule, no vertical rules, no shading unless the controlling template requires it, repeated headers when needed, and no row clipping.

## Version naming and archival

When the user adopts numbered formal versions with review archives, use a collision-safe scheme such as:

- `N.Title.docx`: the only current clean formal version;
- `N.TitleR1.docx`, `N.TitleR2.docx`: first and later review archives for content version `N`.

Do not append ad hoc suffixes such as “final-final” or “review comments revised” when the agreed scheme already carries status. Before renaming:

1. verify the exact source and destination paths;
2. fail if the archive name already exists;
3. build and validate the next clean formal version;
4. hash the commented source;
5. rename it to the next `Rk` archive;
6. confirm that exactly one file without `Rk` remains current.

The archive retains comments and previous content for traceability. For a clean copy, accept or reject revisions according to author decisions, then remove resolved comments. Never substitute deletion of revision XML or silently decide unresolved changes. If decisions are incomplete, deliver a draft with outstanding decisions identified, or retain review marks as requested.

## Final release gate

- Rebuild from a source synchronized with author edits, or revise a copy of the latest approved file directly. Refresh TOC, REF, SEQ, PAGEREF and other fields with available tools; update-on-open is not proof of actual refresh.
- Check comment and revision handling in the clean copy. For numeric citation styles, check first-appearance order and numeric ranges; validate equation/caption numbering, bookmarks, placeholders, privacy and package integrity under the actual citation style.
- Re-render every page after content or layout changes; see [review and delivery](review-and-release.md) for properties-only carry-forward conditions. Rendering intermediates follow environment and user constraints; when PDF is explicitly forbidden, use a permitted route. Disclose draft limitations when rendering or field refresh is unavailable.
- Inspect all pages, then inspect at full resolution the cover, changed figures, long tables, equations, section starts, and bibliography transitions.
- Bind the QA receipt to the final DOCX hash and page count. Record the archive name and hash separately.
