# Mermaid validation

## Local delivery evidence — 2026-11-30

All 138 Mermaid sources rendered successfully with Mermaid 12.4.0, CLI 12.2.0
and Chromium 158.0.8127.88 on Windows. Seven edition tests and five repository
tests passed. The 72 gallery filter combinations, empty-search state, 390-pixel
mobile width, 138 SVG text-bound checks and five native grammar probes passed.
Six contact sheets covering every language/theme variant and representative
larger previews were visually reviewed. Source labels were also compared with
exported SVG text, including every flow-node detail and relationship label.

All 276 previews passed hash, format, theme and dimension checks. The standalone
archive reproduced byte-for-byte and its internal documentation/image links
resolved without relying on files outside the archive. The existing Draw.io
edition was not modified. CI definitions were updated; no remote CI result is
claimed by this local-only delivery.

## Automated checks

The Python suite validates deterministic source/navigation generation, complete
language/theme coverage, graph references, localized labels, high-contrast text,
source/image hashes, fixed preview themes, PNG 3× dimensions and reproducible
standalone packaging. It checks specific architecture contracts: persisted
webhook acceptance, application-authorized tools, failed quality quarantine,
paired burn-rate windows, publisher confirmation and ER/class cardinalities.

The browser suite exercises all 72 combinations of group selection (including
all groups), language and theme; the empty-search state; mobile page width;
text bounds in every exported SVG; and representative parsing/rendering of all
five native grammars through the official CLI. It uses the local gallery and
local files, not a signed-in editor session.

Run from this edition's directory:

```text
npm run validate
npm test
npm run test:browser
```

After changing scenarios or themes, build, export and package before testing.
The complete CLI export parses all 138 sources. It verifies source hashes,
rejects empty/nonportable SVG and stages all selected images before replacement.
[render-report.json](../render-report.json) records source, SVG and PNG hashes,
dimensions, text counts and the renderer/browser versions.

## Reproducibility boundary

Source generation is deterministic. Packaging uses fixed timestamps, stable
ordering, fixed compression settings and canonical LF text; two archives from
the same source assets must match. Image hashes bind the shipped images to their
recorded export. Browser/font/operating-system changes can alter rendering;
cross-platform pixel equality is not asserted.

## Manual review and remaining acceptance

Inspect all language/theme contact sheets and selected full-size images for
label fit, arrow direction, readable contrast and native notation markers.
Automated bounds checks do not prove that every pair of labels avoids overlap.

Public Mermaid editors, GitHub's native Mermaid fences, extensions and Draw.io
imports are separate acceptance targets. Confirm each host's version, paste
complete sources, edit a label and relationship, and save/reopen before claiming
support. This local delivery does not close those host-specific checks or the
Draw.io edition's existing acceptance gates.
