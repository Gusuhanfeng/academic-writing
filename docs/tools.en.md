# Local tools

[中文](tools.md)

Requires Python 3.10+ and only the standard library. No network, account or Office installation is required; rendering is not provided.

```sh
python scripts/scrub_ooxml_metadata.py local-inputs/source.docx outputs/clean.docx
python scripts/scrub_ooxml_metadata.py local-inputs/source.pptx outputs/clean.pptx --title "Academic defense"
```

Create the output directory first. Extensions must match and the destination must not exist. The source is never overwritten. Success exits with 0; failures return a nonzero code.

The helper clears standard core title, subject, description, creator, last modifier, keywords, category, content status, identifier, revision and timestamps; an explicit replacement title is supported. It removes extended Company, Manager, HyperlinkBase and Template properties, removes custom properties and their package relationships/content-type declarations, and normalizes ZIP timestamps while clearing ZIP extra fields and comments. Other parts retain their uncompressed bytes.

**This is not complete anonymization.** Body text, comments, revisions, speaker notes, images, thumbnails, custom XML, embedded data and external links remain. Success is not approval to publish. Reports list changed part names without exposing cleared values. No network access or automatic retrieval occurs.

Supports ordinary unencrypted, unsigned `.docx`/`.pptx` ZIP packages up to 128 MiB both compressed and expanded, with at most 10,000 parts. Rejects duplicate names, unsafe paths, signed packages and missing required entry points. It does not support macro formats, encrypted files or certify full OOXML conformance. Unknown extension properties are not guaranteed to be cleared.

Compare layout, references and content in the source and copy. Scientific, privacy and visual conclusions still require actual inspection.
