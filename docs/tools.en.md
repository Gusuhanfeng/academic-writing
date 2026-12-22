# Local tools

[中文](tools.md)

The metadata command uses Python 3.10+ with the standard library. Optional rendering dependencies are listed below.

```sh
python scripts/scrub_ooxml_metadata.py local-inputs/source.docx outputs/clean.docx
python scripts/scrub_ooxml_metadata.py local-inputs/source.pptx outputs/clean.pptx --title "Academic defense"
```

Create the output directory first. Extensions must match and the destination must not exist. The source is never overwritten. Success exits with 0; failures return a nonzero code.

The helper clears standard core title, subject, description, creator, last modifier, keywords, category, content status, identifier, revision and timestamps; an explicit replacement title is supported. It removes extended Company, Manager, HyperlinkBase and Template properties, removes custom properties and their package relationships/content-type declarations, and normalizes ZIP timestamps while clearing ZIP extra fields and comments. Other parts retain their uncompressed bytes.

**This is not complete anonymization.** Body text, comments, revisions, speaker notes, images, thumbnails, custom XML, embedded data and external links remain. Success is not approval to publish. Reports list changed part names without exposing cleared values. No network access or automatic retrieval occurs.

Supports ordinary unencrypted, unsigned `.docx`/`.pptx` ZIP packages up to 128 MiB both compressed and expanded, with at most 10,000 parts. Rejects duplicate names, unsafe paths, signed packages and missing required entry points. It does not support macro formats, encrypted files or certify full OOXML conformance. Unknown extension properties are not guaranteed to be cleared.

Compare layout, references and content in the source and copy. Scientific, privacy and visual conclusions still require actual inspection.

## From records to deliverables

Run at the skill root. Two independent synthetic studies illustrate claim binding and paired observations. The first three commands use Python 3.10+ standard library.

```sh
python scripts/research_check.py profile examples/research/pairs.csv --group condition --pair subject
python scripts/research_check.py verify examples/research/check.json
python scripts/figure_gallery.py examples/research/gallery.json paired poster dense
python scripts/paired_plot.py examples/research/pairs.csv new-plot --pair subject --group condition --value score --before A --after B --ylabel "Score (points)"
```

- Profile checks row counts, duplicates, numeric ranges, missing values (blank, NA, N/A, null, NaN) and pairing. Treat even aggregate summaries as potentially sensitive.
- Copy the [manifest](../examples/research/check.json). Keep inputs under its directory. Exact string filters must identify one row. Subtract optional baseline, apply times100 for percentages or percentage points, then round half up to places. Expect 2.4. Use one {} inside literal context, matching once within a paragraph. Parts include text (one Markdown, TXT or TeX line), body (Word main part), slide1 and notes1 (package XML numbering, verify display order). Check macros, images, stale numbers, contradictory and hidden text separately. Exit codes are 0 for listed checks passed, 1 for mismatch and 2 for invalid input.
- Supply design width, placed width and minimum type size, plus pixel width and target ppi for raster images. To measure width from a PNG header supply a relative png path and required_ppi. A conflicting pixels field fails. Without a file the check only evaluates supplied values.
- The [catalog](../examples/research/gallery.json) stores origin, rights and useful design elements. Filter by kind and rank by matched tags. Like adds one, reject excludes, select pins within task. Task overrides kind then global, neutral resets inheritance. Save preferences explicitly in a local catalog.
- Paired plotting requires Matplotlib 3.7+. One row per condition and subject is required. Shared endpoints show multiplicity. A new directory receives PDF, SVG, PNG and a JSON summary. Expect four pairs and a mean change of two points. See [other designs](../references/scientific-figures.md).

```sh
python scripts/ooxml_audit.py templates/opening-defense.pptx
python scripts/compare_ooxml.py before.docx after.docx
python scripts/set_word_equation_font.py source.docx new.docx
python scripts/render_equations.py equations.json new-equations
powershell -File scripts/render_office.ps1 -InputFile deck.pptx -OutputDirectory new-preview
```

First audit package structure, privacy indicators and content differences. Font changes require lxml. Equation rendering requires Matplotlib and installed fonts, with input such as `{"equations":[{"id":"eq1","tex":"x^2"}]}`. Preview trusted copies with desktop Office on Windows. Inspect every PNG for glyphs, wrapping, overlap and margins.

## Study records, revisions and rendering

Run from the skill root. Copy examples into a project before editing. Supply your own drafts and use fresh output paths.

```sh
python scripts/study_plan.py examples/research/study.json
python scripts/revision_check.py before.md after.md
python scripts/data_plot.py strip examples/research/pairs.csv groups --x condition --y score
python scripts/research_check.py verify groups/qa.json
python scripts/figure_gallery.py examples/research/gallery.json paired poster --html cards.html --bundle choices.json
```

### Research and edits

Start with the [synthetic ledger](../examples/research/study.json). Each run has a config and integer cost in common units. Completed runs bind output and sha256_lf (text SHA-256 after CRLF to LF conversion). Failed runs record reason. Running jobs reserve cost. Optional input and input_sha256_lf detect drift. Check live jobs, authority and deadlines separately before resuming in list order. Optional screening reconciles retrieved, duplicates, screened_out, unavailable, excluded by reason and included_reports. Record studies separately.

Bind each claim to runs, destinations, limit and an optional numerical check. Contradictions block section handoff. Exit 0 permits planned work and historical failures, 1 indicates conflicts and 2 invalid inputs. The example supports a bundle comparison with ablation pending.

revision_check compares plain text drafts (TXT, MD, TeX), two DOCX files or two PPTX files. It locates changes in numbers, common units, citations, direction, negation and qualifications. Exit 1 means review, 2 invalid input and 0 no flagged marker change. Check actors, causal interpretation, image text and citation support manually. Reports may expose sensitive numbers.

### Figures and reference selection

- Profiles flag mixed types and report medians. At four or more numeric observations, inclusive quartiles identify records outside 1.5 IQR fences without removal.
- data_plot needs Matplotlib 3.7+. Use scatter for numeric associations, line for a single series sorted by distinct x, strip for grouped points with median, ecdf with --x alone. Use paired_plot to preserve subject matches. Set --xlabel, --ylabel and an installed --font as applicable. Other designs require custom plotting.
- Both renderers check text bounds, adjacent ticks and missing glyphs. Edit width_mm, required_pt and required_ppi in the generated qa.json for actual placement before verification. Defaults are 85 mm, 8 pt and 300 ppi. F1 in check.json is separate illustrative geometry. Inspect overplotting and annotations at final size.
- Filter previews with --query and --limit. Optional image paths reference local PNG/JPEG thumbnails via Pillow. Without images the preview contains design notes. --bundle exports all selected metadata for this task and chart kind. On a project copy add --set task B select --save next.json to save beside the catalog. Scopes are task, kind and global. Use clear to remove a setting. Store durable feedback only by explicit request.
