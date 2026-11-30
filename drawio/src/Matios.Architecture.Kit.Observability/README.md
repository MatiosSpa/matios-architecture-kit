# MATIOS Observability — Signature preview

68 native shape kinds and 13 relationship kinds in both themes: **162 entries**.
Four views and 16 scenarios produce **96 editable examples** in EN/ES/PT.

[Gallery](gallery.html) · [Palette inventory](CATALOG.md) ·
[Coverage and sources](../../docs/modules/observability-coverage.md) ·
[Validation](../../docs/modules/observability-validation.md)

## Install and open

1. Use **File → Open Library from → Device** with `MATIOS_Observability.xml`.
2. Alternatively, back up the editor configuration and merge the optional entry
   from `MATIOS_Observability_Configuration.json`, preserving existing panels.
   The original Core/C4 installer does not install this optional module.
3. Open an `architecture.drawio` or identical `architecture.xml` using
   **File → Open from → Device**. These are diagrams, not monitoring agents.
4. Open the offline gallery to filter language, theme and view. Select an image
   for full-size vector SVG; high-density PNG is also provided.

Extract the complete standalone ZIP. Its sibling `src`, `samples` and `docs`
directories preserve navigation and preview links.

## Examples and editing

[English](../../samples/en/observability/README.md) ·
[Spanish](../../samples/es/observability/README.md) ·
[Portuguese](../../samples/pt/observability/README.md)

Each language has 32 diagrams: 16 scenarios in light and dark themes. Each example
includes native DRAWIO/XML, vector SVG and PNG at 3× scale. Library labels support
EN/ES/PT/PT-BR metadata. IDs and directory names remain English.

Move cards and scopes as units; labels and badges remain editable children.
Bend connector segments, add waypoints or reconnect to semantic cards. Decorative
glyphs are not connection targets. Connector styles distinguish signal transfer,
policy, notification, failure and recovery.

Samples save `adaptiveColors="none"`. Imported palettes use the destination
page's settings; select **Adaptive Colors → None** there to preserve the palette.

## Design contracts

- Trace correlation is separate from authorization and sensitive baggage.
- Bound metric cardinality and aggregate compatible histogram observations;
  never average instance percentiles to obtain a fleet percentile.
- Minimize before durable queues. Authenticate tenant routing and authorize
  queries separately.
- Tail sampling has affinity, time and capacity limits. Biased sampled traces
  do not define an availability SLI denominator.
- Persistent queues and retries reduce loss without guaranteeing delivery or
  eliminating duplicates. Expose queue age and exhausted retries.
- Define good/eligible populations and windows. Missing evidence and zero
  traffic do not become healthy observations.
- Burn-rate pairs use AND within each pair and OR between pairs. Thresholds
  belong to the declared objective, not every service.
- Separate alert state, notification, acknowledgement and resolution.
  An alert does not authorize production changes.
- Verify recovery with independent evidence. RTO/RPO targets differ from
  measurements; successful backups alone do not establish recoverability.
- Retention, holds, query access and physical deletion need separate evidence.

This completes the declared vocabulary and 16 scenarios, not every observability
standard or executable OpenTelemetry/Prometheus configuration. It deploys no
collectors, scrapes no endpoints and executes no production actions. Full
interactive Desktop/web acceptance remains separate from local validation.

## Rebuild

Run from the Draw.io edition root (`drawio/` in this repository):

```sh
python scripts/build_observability.py
python scripts/build_observability.py --export "<Draw.io executable>"
python scripts/package_observability.py
python -X utf8 -m unittest discover -s tests -p test_observability.py
```

`--output` selects a workspace root. Generation writes the full native matrix;
language/theme/sample filters select only images to export. Export staging
validates outputs before replacing delivered images.
