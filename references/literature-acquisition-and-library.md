# Literature Acquisition and Library Processing

Use this guide when an academic writing task includes literature discovery, lawful full-text retrieval, reading, local-library organization, citation selection, file naming, placeholders, or retirement of an older library.

## Freeze scope and authority

- Record the topic, date range, languages, document types, inclusion criteria, exclusion criteria, and whether supplementary information is in scope.
- Treat explicit user preferences as task configuration. If the user says not to download supplementary information, skip it and record `OUT_OF_SCOPE`; do not report it as a failed retrieval.
- Prefer recent, directly relevant work, but retain older seminal or method-defining sources when they are necessary. Recency alone is not evidence quality.
- Do not maximize citation count. Select the smallest defensible set that covers background, current methods, direct comparators, limitations, and the proposed gap.

## Search, metadata, and lawful retrieval

1. Search authoritative indexes and primary publisher, repository, standard, or institutional sources. Use review papers to discover literature, not as a substitute for checking decisive primary work.
2. Resolve duplicates by DOI or another persistent identifier, then by normalized title, author, and year.
3. Verify title, author order, year, venue, volume, issue, pages or article number, DOI, version, and correction or retraction status against authoritative metadata.
4. Retrieve full text only through lawful open access, publisher access, institutional access already available to the user, author repositories, or files supplied by the user. Do not bypass paywalls, access controls, CAPTCHA, or license restrictions.
5. When an interactive institutional login or CAPTCHA is required, stop at the login boundary and ask the user to complete it. Do not expose credentials, tokens, cookies, library endpoints, or personal account data in logs or deliverables.
6. Never claim that a paper was read in full when only metadata, an abstract, snippets, or a partial preview was available.

Track each item with one status:

- `FULL_TEXT_READ`: complete relevant full text inspected;
- `FULL_TEXT_AVAILABLE`: file acquired but not yet read completely;
- `PARTIAL_TEXT`: only a declared portion is available;
- `METADATA_ONLY`: bibliographic identity verified without full text;
- `PLACEHOLDER`: no lawful file acquired; manual retrieval is needed;
- `OUT_OF_SCOPE`: intentionally excluded by the user or protocol.

## Full-text reading record

Before a paper supports a substantive claim, record at least:

- bibliographic identity and persistent link;
- research question and studied object;
- data, sample, simulation, or corpus;
- method and important assumptions;
- main results with direction and conditions, not isolated numbers;
- limitations, failure conditions, and author-stated scope;
- the exact claim in the target document that the paper can support;
- relevant page, section, table, or figure locators when available.

Read the methods, results, figures and captions, and limitations relevant to the intended citation. Abstract-only evidence cannot support a core technical claim. If full text is unavailable, narrow the claim, replace the source, or mark the evidence gap.

## Relevance and citation selection

- Test claim-to-source fit sentence by sentence. A topically similar paper is not necessarily evidence for the stated method, direction, comparison, or conclusion.
- Separate sources used for background, method definition, direct comparison, empirical evidence, and limitations. Do not use one broad citation to support unrelated assertions.
- Prefer the newest strong evidence among equivalent sources. Keep classic sources for origin, formal definitions, or comparability rather than citing them merely by habit.
- Check cited figures and tables against the full text. Record source, figure or table number, caption, page, and reuse basis before insertion.

## Local library naming and order

Use the user's naming convention when supplied. A portable sequential convention is:

- `N.Short-title.ext`, where `N` is the final first-appearance reference number;
- use a concise target-language title only when the translation is unambiguous; otherwise preserve a shortened original title;
- keep one canonical full-text file per reference and record alternate versions in the manifest rather than duplicating them silently.

Do not finalize sequence numbers while the body citation order is still changing. After the text stabilizes:

1. compute first appearance in the body;
2. renumber bibliography entries and live cross-references;
3. rename or copy the selected local-library files using the same sequence;
4. verify that every cited number maps to exactly one canonical item and every selected item has a body context;
5. regenerate the manifest and hashes.

## Placeholders and inaccessible items

If a lawful full-text file cannot be acquired, create a Markdown placeholder only when the user wants a complete local-library index. Name it with the same sequence and short title. Include:

- full verified citation;
- DOI or authoritative URL;
- retrieval status and date;
- why the file was not acquired;
- the precise manual action needed;
- whether the item is currently cited and which claim it is intended to support.

A placeholder is not full text and cannot be counted as read. Do not create a fake PDF, empty PDF, renamed HTML page, or fabricated bibliographic record.

## Replacing or retiring a library

- Build and validate the new selected library before retiring the old one.
- Preserve a mapping from old filename and number to new canonical item, replacement, exclusion reason, or unresolved status.
- Check for user files and unrelated untracked material. Retirement or deletion requires explicit scope; prefer a recoverable archive when practical.
- Confirm that the new library, bibliography, citation fields, reading records, figure sources, and manifest agree before removing the old library from the active location.

## Completion receipt

Report search date, databases or source classes used, selection criteria, counts by retrieval and reading status, metadata verification, duplicates, corrections or retractions, first-appearance order, naming convention, placeholders, supplementary-information scope, retired-library disposition, unresolved access items, and excluded actions. Use relative paths or stable public links; never record personal absolute paths or credentials.
