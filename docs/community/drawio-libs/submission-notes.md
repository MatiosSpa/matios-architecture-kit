# Submission notes

The owner authorized the README push, public repository visibility (including
history), and submission to JGraph on 2026-11-30.

## Concrete contribution

One external-library entry in the Vector Libraries section of `jgraph/drawio-libs`.
The inspected default branch is `review`, at commit `ddeb033ab84b5b5408ab9e90858906638b5d72cc`.
`upstream-readme.patch` is a zero-context patch for that snapshot; apply using
`git apply --unidiff-zero`. It changes only README.md. No library files, images,
editor changes or server/index deployment are added upstream.

## Verification and evidence boundaries

All fourteen public XML libraries and the four PR preview image URLs were fetched
without authentication and matched against committed source. Counts: 3,819 entries
and 1,080 localized/theme example files. The last kit validation passed 131 tests.
The nine packet illustrations preserve existing SVG/PNG exports byte for byte.

The public URL checks establish accessibility, format and content integrity.
They do not claim full interactive acceptance of the all-library launch link.
The owner's original eleven-panel confirmation remains separate from acceptance
of Icons, Blocks and Network. The twelve optional modules remain previews.

## Licensing and maintenance

Original MATIOS content is MIT licensed. Icons and some Blocks retain third-party
MIT/ISC source notices and trademark ownership statements in their module guides.
The entry proposes project-hosted libraries, including optional SVG icons; it does
not request ingestion of these assets into the upstream icon-search index.
Maintainers decide acceptance and any requested scope adjustments.

[PR text](pull-request.md) · [Catalog entry](catalog-entry.md) ·
[Manifest](manifest.json) · [Upstream pull requests](https://github.com/jgraph/drawio-libs/pulls?q=is%3Apr+MATIOS)
