<p align="center"><img src="shared/assets/icon.svg" alt="Matios Architecture Kit" width="150"/></p>

# Matios Architecture Kit

One MATIOS Signature visual identity, with separate editions for diagramming tools.

| Edition | Status | Start here |
|---|---|---|
| Draw.io / diagrams.net | Eleven MATIOS panels, 1,583 entries and 930 editable examples | [Guide and gallery](drawio/README.md) |
| Mermaid | MATIOS Signature · 23 scenarios · 138 EN/ES/PT examples in light/dark | [Guide and gallery](mermaid/README.md) |

Draw.io documentation: [English](drawio/README.md) · [Español](drawio/README.es.md) · [Português](drawio/README.pt.md).

[![MATIOS Signature preview](drawio/samples/en/observability/burn-rate-alerts/dark/architecture.svg)](drawio/samples/en/observability/burn-rate-alerts/dark/architecture.drawio)

## Install the Draw.io edition

Use [MATIOS_All_Modules_Configuration.json](drawio/MATIOS_All_Modules_Configuration.json)
and follow the [installation guide](drawio/docs/installation.md). Existing profiles
may need their Preferences `libraries` selection updated. Loading all eleven panels
was confirmed by the owner on 2026-11-30.

Browse examples in [English](drawio/samples/en/README.md),
[Spanish](drawio/samples/es/README.md) or [Portuguese](drawio/samples/pt/README.md).
Each language retains its ten groups, light/dark themes, native Draw.io/XML files
and SVG/PNG previews. The [original Core/C4 installer](drawio/dist/MATIOS_Architecture_Kit_v1.0.zip)
retains its original contents.

## Repository layout

```text
drawio/          Libraries, configuration, samples, docs, generators, tests and distributions
mermaid/         Themes, Mermaid sources, SVG/PNG previews, docs, generators and tests
shared/          Brand assets and shared visual principles
scripts/         Repository-wide archive tooling
tests/           Repository layout and archive checks
.github/         Repository-wide workflows and templates
```

Draw.io files previously at the repository root now live under `drawio/`.
See the [migration notes](drawio/docs/repository-layout.md) for path changes,
command working directories and compatibility details.

## Development

Run from the repository root:

```text
python -m pip install -r drawio/requirements-dev.txt
python -X utf8 drawio/scripts/validate.py
python -X utf8 -m unittest discover -s drawio/tests
python -X utf8 -m unittest discover -s tests
```

Module build commands in the Draw.io guides run from the `drawio/` directory.
The Mermaid edition has its own pinned Node toolchain and Python checks; follow
its [development guide](mermaid/README.md#development). Browse the
[offline Mermaid gallery](mermaid/gallery.html) or jump to
[Spanish Mermaid examples](mermaid/samples/es/README.md).
The [standalone Mermaid preview](mermaid/dist/MATIOS_Mermaid_preview.zip) includes
its sources, images, documentation and tools, with a
[SHA-256 sidecar](mermaid/dist/MATIOS_Mermaid_preview.zip.sha256).
Repository archives still use `python scripts/package.py <new-output.zip>` from
the repository root. See [Contributing](CONTRIBUTING.md), [Roadmap](ROADMAP.md),
[Changelog](CHANGELOG.md) and [Releasing](RELEASING.md).

[Shared visual principles](shared/design/README.md) · [MIT license](LICENSE)
