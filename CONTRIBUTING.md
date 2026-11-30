# Contributing

Use an issue to explain the proposed change; open a focused branch and PR. Keep the MATIOS visual grammar and native editable geometry. Do not add external images or trademarks without permission. Preserve existing entry order/IDs when possible. Include EN/ES/PT labels, native samples, and update docs. Review examples in Draw.io Desktop and diagrams.net, including dark/light themes and text fit. Do not claim visual tests passed without evidence. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

Keep Draw.io implementation under `drawio/`, shared brand material under
`shared/` and repository-wide tools at the root. Mermaid sources, exports and
its separate toolchain live under `mermaid/`. From the repository root, run:

```text
python -m pip install -r drawio/requirements-dev.txt
python -X utf8 drawio/scripts/validate.py
python -X utf8 -m unittest discover -s drawio/tests
python -X utf8 -m unittest discover -s tests
```

Module build commands in the edition guides run from `drawio/`. Update both
LICENSE copies together when the repository license changes; the edition copy
is included in standalone distributions.

For Mermaid, follow its [build and validation sequence](mermaid/README.md#development).
Keep the Mermaid distribution license aligned with the root license as well.
Review all languages and both themes. Do not equate Mermaid topic groups with
the complete Draw.io notation inventory or claim untested editor compatibility.
Dependency and staging directories are excluded from repository link checks.
