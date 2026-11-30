# MATIOS DevOps — Signature preview

61 native shape kinds and 13 connector kinds, in both themes: **148 entries**.
Four views and 16 scenarios produce **96 editable examples** in EN/ES/PT.

[Gallery](gallery.html) · [Palette inventory](CATALOG.md) ·
[Coverage and sources](../../docs/modules/devops-coverage.md) ·
[Validation](../../docs/modules/devops-validation.md)

## Install and open

1. Use **File → Open Library from → Device** with `MATIOS_DevOps.xml`.
2. Alternatively, back up the editor configuration and merge the optional library
   entry from `MATIOS_DevOps_Configuration.json`. Preserve other panels/settings.
   The original Core/C4 installer does not install DevOps.
3. Use **File → Open from → Device** for an example `architecture.drawio` or its
   identical `architecture.xml`. These are diagrams, not executable workflows.
4. Open the offline gallery and filter by language, theme or view. Click an image
   for full-size vector SVG; high-density PNG is also available.

The independent ZIP keeps sibling `src`, `samples` and `docs` directories.
Extract the entire archive to keep navigation links intact.

## Examples and editing

[English](../../samples/en/devops/README.md) ·
[Spanish](../../samples/es/devops/README.md) ·
[Portuguese](../../samples/pt/devops/README.md)

Each language contains 32 diagrams: 16 scenarios in light and dark themes.
Every diagram includes native DRAWIO/XML, vector SVG and PNG at 3× scale.
The palette supports EN/ES/PT/PT-BR metadata; example text uses the selected
language. Stable IDs and directory names remain English.

Move semantic cards and scope containers to keep their labels and badges together.
Edit native text independently. Drag connector segments or add waypoints; attach
endpoints to the semantic card, not its decorative glyph. Arrow kinds distinguish
traffic, evidence, artifact transfer, control, credentials and recovery. Preserve
that meaning when changing a route. Nodes are vocabulary, not vendor logos.

Every example sets `adaptiveColors="none"`: the folder's theme stays unchanged
when the editor appearance changes. Imported palettes inherit the destination
page's settings; choose **Adaptive Colors → None** there to preserve these colors.

## Design contracts

- Untrusted CI has no production credentials or privileged deployment route.
- Artifact promotion preserves content identity; changing a tag is insufficient.
- Provenance verification binds artifact digest, signer, builder and policy.
- OIDC trust validation, artifact verification and deployment approval are distinct.
- GitOps pulls desired state and continually compares it with observed state.
- Canary uses explicit traffic weights, analysis criteria and pause/abort outcomes.
- Blue-green retains the old revision during switching; rollback also depends on
  compatibility of shared data, configuration and retained capacity.
- Infrastructure approval binds a saved plan. Locking depends on backend support.
- Schema contraction occurs after migration validation and retirement of old readers.
- Feature disabling and rollback cannot automatically undo data side effects.

This is a complete local preview for its declared vocabulary and examples, not
an exhaustive DevOps standard or executable CI/CD engine. It creates no accounts,
pipelines, releases or deployments and claims no SLSA certification or availability
guarantee. Full interactive Desktop/web acceptance remains a separate check.

## Rebuild

Run from the Draw.io edition root (`drawio/` in this repository):

```sh
python scripts/build_devops.py
python scripts/build_devops.py --export "<Draw.io executable>"
python scripts/package_devops.py
python -m unittest discover -s tests -p test_devops.py
```

`--output` selects a workspace root containing `src` and `samples`. Generation
always writes the full native matrix; language/theme/sample filters only select
which images to export. Export staging validates results before replacement.
