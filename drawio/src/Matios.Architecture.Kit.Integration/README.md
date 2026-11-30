# MATIOS Integration — Signature preview

74 native shape kinds and 15 relationship kinds in both themes: **178 entries**.
Four views and 16 scenarios produce **96 editable examples** in EN/ES/PT.

[Gallery](gallery.html) · [Palette inventory](CATALOG.md) ·
[Coverage and sources](../../docs/modules/integration-coverage.md) ·
[Validation](../../docs/modules/integration-validation.md)

## Install and open

1. Use **File → Open Library from → Device** with `MATIOS_Integration.xml`.
2. Alternatively, back up the editor configuration and merge the optional library
   entry from `MATIOS_Integration_Configuration.json`, preserving existing panels.
   The original Core/C4 installer does not install this optional module.
3. Open an `architecture.drawio` or its identical `architecture.xml` with
   **File → Open from → Device**. These files are diagrams, not workflow engines.
4. Open the offline gallery to filter language, theme and view. Click a preview
   for full-size vector SVG; high-density PNG is also provided.

Extract the complete standalone ZIP. Its sibling `src`, `samples` and `docs`
directories preserve navigation and preview links.

## Examples and editing

[English](../../samples/en/integration/README.md) ·
[Spanish](../../samples/es/integration/README.md) ·
[Portuguese](../../samples/pt/integration/README.md)

Each language contains 32 diagrams: 16 scenarios in light and dark themes.
Every example includes native DRAWIO/XML, vector SVG and PNG at 3× scale.
Library labels support EN/ES/PT/PT-BR metadata. IDs and directory names stay English.

Move cards and scope containers as units; their native labels and badges remain
editable children. Bend connector segments, add waypoints or reconnect endpoints
to semantic cards. Decorative glyphs are not connection targets. Connector colors,
dash patterns and arrowheads distinguish data transfer, control and failure paths.

All samples save `adaptiveColors="none"`, keeping their authored palette when
editor appearance changes. Imported palettes use the destination page's settings;
select **Adaptive Colors → None** on that page to preserve authored colors.

## Design contracts

- Authenticate and authorize ingress before accepting work. Webhook receipts
  acknowledge durable acceptance, not completion of business processing.
- Keep message filters, field minimization, routing and fan-out distinct.
- Aggregate by stable correlation and distinct item identity, with explicit
  completion, timeout and late-arrival policies.
- Separate publisher confirmations from consumer acknowledgements. Neither
  proves end-to-end exactly-once processing.
- Outbox and inbox atomicity apply to one local database transaction. Broker
  publication and external side effects remain outside that boundary.
- Limit retry count, elapsed time and replay rate. Preserve message identity;
  confirm a durable handoff before acknowledging work being transferred.
- Saga compensation is a separate business operation. It can fail and require
  manual resolution; it does not reverse an entire distributed database transaction.
- Circuit breakers bound admission and probes; they do not retry or undo work.
- Claim-check references require independent authorization, integrity validation
  and retention covering allowed redelivery and replay.

This is a complete local preview of the declared vocabulary and scenarios, not
an exhaustive integration standard, executable ESB or broker configuration.
It creates no accounts, queues, network connections or deployments. It claims
no exactly-once guarantee, vendor certification or universal interoperability.
Full interactive Desktop/web acceptance remains a separate check.

## Rebuild

Run from the Draw.io edition root (`drawio/` in this repository):

```sh
python scripts/build_integration.py
python scripts/build_integration.py --export "<Draw.io executable>"
python scripts/package_integration.py
python -X utf8 -m unittest discover -s tests -p test_integration.py
```

`--output` selects a workspace root containing `src` and `samples`. Generation
always writes the full native matrix; language/theme/sample filters select only
the images to export. Export staging validates all outputs before replacement.
