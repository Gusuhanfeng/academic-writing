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
- Supply design width, placed width and minimum type size, plus pixel width and target ppi for raster images. Geometry uses supplied values.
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
